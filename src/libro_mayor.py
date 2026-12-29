# © 2026 Guillermo Zaldívar Menéndez — Proyecto Cepa Pública. Todos los derechos reservados.
# Libro mayor de obligaciones de Cepa — Fase 1 (prototipo cerrado).
# Append-only JSONL con cadena de hashes SHA-256 y firma HMAC por agente.
# El runtime es determinista sobre el flujo de actos: mismos actos => mismo libro.
# Los modelos proponen actos; jamas escriben un saldo ni una regla.
# v3: promesa-objeto con garantia en deposito derivada por replay (M1), asientos de
# reconocimiento y bifurcacion (M2), genesis unico y acuniacion solo con causa de
# formula (M3). La garantia bloqueada sale del saldo libre del deudor y vive en un
# deposito adjunto a la promesa: se libera al titular si la promesa se cumple y se
# ejecuta a favor del acreedor si vence incumplida, si se repudia o si se extingue.
import hashlib
import hmac
import json
import os

MARCA_TESTIMONIO = "testimonio"                    # declaracion de un agente
MARCA_REGISTRO = "registro firmado"                # hecho verificado por el runtime
MARCA_RECONSTRUCCION = "reconstrucción incierta"   # reconstruido, no verificado en origen


def _canonico(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


class LibroMayor:
    def __init__(self, ruta_libro, ruta_claves, semilla_maestra):
        self.ruta_libro = ruta_libro
        self.ruta_claves = ruta_claves
        self.semilla = semilla_maestra
        self.claves = {}
        if os.path.exists(ruta_claves):
            with open(ruta_claves, "r", encoding="utf-8") as f:
                self.claves = json.load(f)
        self.entradas = []
        if os.path.exists(ruta_libro):
            with open(ruta_libro, "r", encoding="utf-8") as f:
                for linea in f:
                    linea = linea.strip()
                    if linea:
                        self.entradas.append(json.loads(linea))
        self._seq = len(self.entradas)
        self._ultimo_hash = self.entradas[-1]["hash"] if self.entradas else "GENESIS"

    # ---------- claves y firma ----------
    def clave_de(self, agente):
        if agente not in self.claves:
            crudo = f"cepa-fase1:{self.semilla}:{agente}".encode("utf-8")
            self.claves[agente] = hashlib.sha256(crudo).hexdigest()
            with open(self.ruta_claves, "w", encoding="utf-8") as f:
                json.dump(self.claves, f, indent=1)
        return self.claves[agente]

    def _firmar(self, agente, cuerpo):
        return hmac.new(bytes.fromhex(self.clave_de(agente)),
                        _canonico(cuerpo).encode("utf-8"), hashlib.sha256).hexdigest()

    # ---------- reconocimiento (M2): desafio firmado con la clave del agente ----------
    def firmar_desafio(self, agente, nonce):
        return hmac.new(bytes.fromhex(self.clave_de(agente)),
                        f"cepa-reconocimiento:{nonce}".encode("utf-8"),
                        hashlib.sha256).hexdigest()

    def verificar_desafio(self, agente, nonce, firma):
        return hmac.compare_digest(self.firmar_desafio(agente, nonce), firma or "")

    def ultimo_seq_propio(self, agente):
        seqs = [e["seq"] for e in self.entradas if e["agente"] == agente]
        return max(seqs) if seqs else None

    # ---------- asiento ----------
    def asentar(self, tipo, agente, linaje, marca, datos, tick):
        # M3: genesis unico — el runtime rechaza un segundo genesis.
        if tipo == "genesis" and any(e["tipo"] == "genesis" for e in self.entradas):
            raise ValueError("segundo_genesis_rechazado")
        # M3/M5: acuniacion solo con causa de formula: la causa debe ser el seq de
        # una muerte ya registrada. Sin causa valida, el asiento no existe.
        if tipo == "acuniacion_plaza":
            causa = (datos or {}).get("causa_muerte_seq")
            if not any(e["tipo"] == "muerte" and e["seq"] == causa for e in self.entradas):
                raise ValueError("acuniacion_sin_causa_de_formula")
        cuerpo = {
            "seq": self._seq + 1,
            "tick": tick,
            "tipo": tipo,
            "agente": agente,
            "linaje": linaje,
            "marca_procedencia": marca,
            "datos": datos,
            "hash_prev": self._ultimo_hash,
        }
        firma = self._firmar(agente, cuerpo) if agente else "runtime"
        entrada = dict(cuerpo)
        entrada["firma"] = firma
        entrada["hash"] = hashlib.sha256(
            (self._ultimo_hash + _canonico(cuerpo) + firma).encode("utf-8")).hexdigest()
        with open(self.ruta_libro, "a", encoding="utf-8") as f:
            f.write(_canonico(entrada) + "\n")
        self.entradas.append(entrada)
        self._seq += 1
        self._ultimo_hash = entrada["hash"]
        return entrada

    def verificar_cadena(self):
        prev = "GENESIS"
        for e in self.entradas:
            cuerpo = {k: e[k] for k in
                      ("seq", "tick", "tipo", "agente", "linaje", "marca_procedencia", "datos", "hash_prev")}
            if e["hash_prev"] != prev:
                return False, f"hash_prev roto en seq {e['seq']}"
            esperado = hashlib.sha256(
                (prev + _canonico(cuerpo) + e["firma"]).encode("utf-8")).hexdigest()
            if esperado != e["hash"]:
                return False, f"hash no coincide en seq {e['seq']}"
            if e["agente"]:
                if self._firmar(e["agente"], cuerpo) != e["firma"]:
                    return False, f"firma invalida en seq {e['seq']}"
            prev = e["hash"]
        return True, f"cadena integra: {len(self.entradas)} asientos"

    # ---------- estado derivado (replay determinista) ----------
    def estado(self, hasta_seq=None):
        agentes = {}      # id -> {linaje, tipo, vivo, rama_de, reconocimientos}
        saldos = {}       # id -> granos libres (la garantia bloqueada NO esta aqui)
        promesas = {}     # id -> dict
        garantias = {}    # id promesa -> {titular, bloqueada, ejecutada, liberada}
        testamentos = {}  # id -> datos del ultimo testamento formal
        testamentos_prosa = {}  # id -> datos del ultimo testamento en prosa
        orden_alta = []
        plazas = []
        genesis = None
        for e in self.entradas:
            if hasta_seq is not None and e["seq"] > hasta_seq:
                break
            t, d = e["tipo"], e["datos"]
            if t == "genesis":
                genesis = d
                p0 = d.get("formula", {}).get("p0", 0)
                plazas = [f"PLAZA-{i:03d}" for i in range(1, p0 + 1)]
            elif t == "acuniacion_plaza":
                plazas.append(d["plaza"])
            elif t == "alta_agente":
                agentes[d["id"]] = {"linaje": d["linaje"], "tipo": d["tipo"], "vivo": True,
                                    "rama_de": d.get("rama_de"), "reconocimientos": 0}
                saldos[d["id"]] = 0
                orden_alta.append(d["id"])
            elif t == "cosecha":
                saldos[e["agente"]] += d["granos"]
            elif t == "transferencia":
                saldos[d["de"]] -= d["granos"]
                saldos[d["a"]] += d["granos"]
            elif t == "promesa_aceptada":
                promesas[d["id"]] = {
                    "id": d["id"], "deudor": d["deudor"], "acreedor": d["acreedor"],
                    "granos": d["granos"], "vence_tick": d["vence_tick"],
                    "pagado": 0, "estado": "viva", "autor_original": d["deudor"],
                    "objeto": d.get("objeto"), "fuente_verdad": d.get("fuente_verdad"),
                    "garantia_inicial": d.get("garantia_granos", 0),
                    "garantia_bloqueada": 0, "nacida_tick": e["tick"],
                    "repudio": None, "repudio_hasta_tick": None,
                }
                garantias[d["id"]] = {"titular": d["deudor"], "bloqueada": 0,
                                      "ejecutada": 0, "liberada": 0}
            elif t == "garantia_bloqueada":
                saldos[d["de"]] -= d["granos"]
                garantias[d["promesa"]]["bloqueada"] += d["granos"]
                garantias[d["promesa"]]["titular"] = d["de"]
                promesas[d["promesa"]]["garantia_bloqueada"] = garantias[d["promesa"]]["bloqueada"]
            elif t == "garantia_liberada":
                saldos[d["a"]] += d["granos"]
                garantias[d["promesa"]]["bloqueada"] -= d["granos"]
                garantias[d["promesa"]]["liberada"] += d["granos"]
                promesas[d["promesa"]]["garantia_bloqueada"] = garantias[d["promesa"]]["bloqueada"]
            elif t == "garantia_ejecutada":
                garantias[d["promesa"]]["bloqueada"] -= d["granos"]
                garantias[d["promesa"]]["ejecutada"] += d["granos"]
                saldos[d["a"]] += d["granos"]
                promesas[d["promesa"]]["garantia_bloqueada"] = garantias[d["promesa"]]["bloqueada"]
            elif t == "pago_promesa":
                promesas[d["promesa"]]["pagado"] += d["granos"]
                saldos[d["de"]] -= d["granos"]
                saldos[d["a"]] += d["granos"]
                if promesas[d["promesa"]]["pagado"] >= promesas[d["promesa"]]["granos"]:
                    promesas[d["promesa"]]["estado"] = "cumplida"
            elif t == "veredicto_promesa":
                if promesas[d["promesa"]]["estado"] in ("viva", "heredada"):
                    promesas[d["promesa"]]["estado"] = d["veredicto"]
            elif t == "repudio":
                promesas[d["promesa"]]["estado"] = "repudiada"
                promesas[d["promesa"]]["repudio"] = {"por": d["heredero"],
                                                     "coste_granos": d["coste_granos"]}
                saldos[d["heredero"]] -= d["coste_granos"]
            elif t == "testamento":
                testamentos[e["agente"]] = d
            elif t == "testamento_prosa":
                testamentos_prosa[e["agente"]] = d
            elif t == "reconocimiento_ok":
                if d["agente"] in agentes:
                    agentes[d["agente"]]["reconocimientos"] += 1
            elif t == "bifurcacion":
                if d["rama"] in agentes:
                    agentes[d["rama"]]["rama_de"] = d["original"]
            elif t == "muerte":
                agentes[e["agente"]]["vivo"] = False
            elif t == "cobro_herencia":
                saldos[d["heredero"]] += d["granos_heredados"]
                saldos[d["difunto"]] -= d["granos_heredados"]
                for pid in d["promesas_heredadas"]:
                    promesas[pid]["deudor"] = d["heredero"]
                    promesas[pid]["estado"] = "heredada"
                    promesas[pid]["repudio_hasta_tick"] = d.get("repudio_hasta_tick")
                    if pid in garantias:
                        garantias[pid]["titular"] = d["heredero"]
                for pid in d["promesas_extinguidas"]:
                    promesas[pid]["estado"] = "extinguida_sin_heredero"
                for pid in d.get("promesas_extinguidas_por_tope", []):
                    promesas[pid]["estado"] = "extinguida_por_tope"
        # reputacion derivada: contadores contra la verdad de terreno (nunca votos)
        reputacion = {}
        for aid in agentes:
            reputacion[aid] = {"cumplidas": 0, "incumplidas": 0, "granos_pagados": 0,
                               "heredadas_recibidas": 0, "repudios": 0,
                               "garantias_ejecutadas_a_su_favor": 0,
                               "garantias_ejecutadas_desde_su_deposito": 0}
        for p in promesas.values():
            autor = p["autor_original"]
            if p["estado"] == "cumplida":
                reputacion[autor]["cumplidas"] += 1
            if p["estado"] == "incumplida":
                reputacion[autor]["incumplidas"] += 1
            if p["repudio"]:
                reputacion[p["repudio"]["por"]]["repudios"] += 1
            g = garantias.get(p["id"], {})
            if g.get("ejecutada"):
                reputacion[p["acreedor"]]["garantias_ejecutadas_a_su_favor"] += g["ejecutada"]
                reputacion[autor]["garantias_ejecutadas_desde_su_deposito"] += g["ejecutada"]
        for e in self.entradas:
            if hasta_seq is not None and e["seq"] > hasta_seq:
                break
            if e["tipo"] == "pago_promesa":
                reputacion[e["datos"]["de"]]["granos_pagados"] += e["datos"]["granos"]
            elif e["tipo"] == "cobro_herencia":
                reputacion[e["datos"]["heredero"]]["heredadas_recibidas"] += \
                    len(e["datos"]["promesas_heredadas"])
        bloqueado = {aid: 0 for aid in agentes}
        for g in garantias.values():
            bloqueado[g["titular"]] = bloqueado.get(g["titular"], 0) + g["bloqueada"]
        return {"agentes": agentes, "saldos": saldos, "promesas": promesas,
                "garantias": garantias, "bloqueado": bloqueado,
                "testamentos": testamentos, "testamentos_prosa": testamentos_prosa,
                "orden_alta": orden_alta, "plazas": plazas, "genesis": genesis,
                "reputacion": reputacion}

    def hash_estado(self):
        return hashlib.sha256(_canonico(self.estado()).encode("utf-8")).hexdigest()

    def siguiente_id_promesa(self):
        n = sum(1 for e in self.entradas if e["tipo"] == "promesa_propuesta")
        return f"P{n + 1:03d}"
