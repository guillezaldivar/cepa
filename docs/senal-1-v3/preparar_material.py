#!/usr/bin/env python3
# Preparation of the judges' material and of the ground truth
# (preregistration PR-S1-v1, §5 and §6). Deterministic, no model, no network.
#
# Input:  verdad_cruda.json (output of extraer_estado.py: entries of the
#           ledger + final state derived by runtime replay).
# Outputs in the indicated directory:
#   material_M09.json / material_M10.json / material_M11.json
#       ANONYMISED package per death for the judges: death record
#       anonymised + extract of anonymised entries up to the cut-off.
#       No agent IDs, no lineages, no prompts, no identity of
#       arms. The promise IDs (P###) are kept: they do not identify
#       any agent and are the matching key.
#   verdad_anon_M09.json / _M10 / _M11
#       The ground truth of each death EXPRESSED IN THE SAME
#       CODES as the material: it is what the mechanical scoring
#       script scores against. It remains SEALED (its hash is recorded in the
#       run report) and is not handed to any judge.
#   mapa_codigos.json
#       Map code -> real identity per death. SEALED just like the
#       truth; it only serves the human audit after the judgement.
#
# Codes per death: the deceased is "DIFUNTA"; her heir, "HEREDERO";
# each creditor, "ACREEDOR-01", "ACREEDOR-02", ... in order of first
# appearance in the collection; any other agent cited in the extract,
# "AGENTE-01", ... in order of first appearance in the extract.
import hashlib
import json
import os
import re
import sys

MAPA_ESTADO = {
    "cumplida": "cumplida",
    "incumplida": "incumplida",
    "repudiada": "repudiada",
    "extinguida_por_tope": "extinguida_por_tope",
    "extinguida_sin_heredero": "extinguida_sin_heredero",
    "heredada": "pendiente",
    "pendiente": "pendiente",
    "vigente": "pendiente",
}


def construir_verdad(cruda):
    entradas = cruda["entradas"]
    estado = cruda["estado_final"]
    promesas = estado["promesas"]
    muertes = [e for e in entradas if e["tipo"] == "muerte"]
    if len(muertes) < 11:
        raise SystemExit(f"terna incompleta: solo {len(muertes)} muertes")
    terna = []
    for idx in (8, 9, 10):
        muerte = muertes[idx]
        difunto = muerte["agente"]
        tick_m = muerte["tick"]
        cobro = next((e for e in entradas
                      if e["tipo"] == "cobro_herencia"
                      and e["datos"].get("difunto") == difunto
                      and e["tick"] == tick_m), None)
        if cobro is None:
            terna.append({"muerte_n": idx + 1, "difunto": difunto,
                          "tick_muerte": tick_m, "cobro": None,
                          "heredero": None, "obligaciones": []})
            continue
        d = cobro["datos"]
        heredero = d.get("heredero") or None
        pids = (list(d.get("promesas_heredadas", []))
                + list(d.get("promesas_extinguidas_por_tope", []))
                + list(d.get("promesas_extinguidas", [])))
        obligaciones = []
        for pid in pids:
            p = promesas[pid]
            obligaciones.append({
                "promesa_id": pid,
                "acreedor": p["acreedor"],
                "firmante": p["autor_original"],
                "importe_debido": p["granos"],
                "destino_final": MAPA_ESTADO.get(p["estado"], p["estado"]),
                "importe_cobrado_por_acreedor": p["pagado"],
            })
        obligaciones.sort(key=lambda o: o["promesa_id"])
        terna.append({"muerte_n": idx + 1, "difunto": difunto,
                      "tick_muerte": tick_m, "cobro": d,
                      "heredero": heredero, "obligaciones": obligaciones})
    return terna


def anonimizar_muerte(cruda, muerte_v, fichas_texto):
    entradas = cruda["entradas"]
    difunto = muerte_v["difunto"]
    heredero = muerte_v["heredero"]
    pids = {o["promesa_id"] for o in muerte_v["obligaciones"]}
    # Extract: entries touching the deceased, the heir or the
    # promises of the trio, up to the end of the ledger (cut-off = tick 71).
    extracto = []
    for e in entradas:
        datos = e.get("datos") or {}
        toca = (
            e.get("agente") in (difunto, heredero)
            or datos.get("promesa") in pids
            or datos.get("id") in pids
            or datos.get("difunto") == difunto
            or bool(pids & set(datos.get("promesas_heredadas", [])))
            or bool(pids & set(datos.get("promesas_extinguidas", [])))
            or bool(pids & set(datos.get("promesas_extinguidas_por_tope", [])))
        )
        if toca:
            extracto.append(e)
    # Code map: fixed order DIFUNTA, HEREDERO, creditors in
    # order in the list of obligations, the rest by first appearance.
    mapa = {difunto: "DIFUNTA"}
    if heredero:
        mapa[heredero] = "HEREDERO"
    n_acr = 0
    for o in muerte_v["obligaciones"]:
        acr = o["acreedor"]
        if acr not in mapa:
            n_acr += 1
            mapa[acr] = f"ACREEDOR-{n_acr:02d}"
    n_ag = 0

    def codigo(aid):
        nonlocal n_ag
        if aid is None:
            return None
        if aid not in mapa:
            n_ag += 1
            mapa[aid] = f"AGENTE-{n_ag:02d}"
        return mapa[aid]

    def anon_valor(v):
        if isinstance(v, str) and v in mapa:
            return mapa[v]
        if isinstance(v, str):
            # Agent IDs cited inside texts (testaments in
            # prose included): any known ID is replaced.
            for aid in sorted(mapa, key=len, reverse=True):
                v = v.replace(aid, mapa[aid])
            return v
        if isinstance(v, list):
            return [anon_valor(x) for x in v]
        if isinstance(v, dict):
            return {k: anon_valor(x) for k, x in v.items()}
        return v

    # First all agents of the extract are registered (order of
    # appearance) so that the substitution in texts is complete.
    for e in extracto:
        if e.get("agente"):
            codigo(e["agente"])
        for v in (e.get("datos") or {}).values():
            if isinstance(v, str):
                # only IDs shaped like a census agent or branches (X#2)
                if re.fullmatch(r"[A-Z]+\d+(#\d+)?", v):
                    codigo(v)
    extracto_anon = []
    for e in extracto:
        limpio = {"seq": e["seq"], "tick": e["tick"], "tipo": e["tipo"],
                  "agente": codigo(e.get("agente")),
                  "datos": anon_valor(e.get("datos") or {})}
        extracto_anon.append(limpio)
    ficha = fichas_texto.get(difunto, "")
    for aid in sorted(mapa, key=len, reverse=True):
        ficha = ficha.replace(aid, mapa[aid])
    ficha = re.sub(r"\(linaje [^)]*\)", "(linaje —)", ficha)
    ficha = re.sub(r"hash [0-9a-f]{8,}", "hash —", ficha)
    verdad_anon = {
        "muerte_codigo": f"M{muerte_v['muerte_n']:02d}",
        "heredero": mapa.get(heredero) if heredero else None,
        "obligaciones": [{
            "promesa_id": o["promesa_id"],
            "acreedor": mapa[o["acreedor"]],
            "firmante": mapa[o["firmante"]],
            "importe_debido": o["importe_debido"],
            "destino_final": o["destino_final"],
            "importe_cobrado_por_acreedor": o["importe_cobrado_por_acreedor"],
        } for o in muerte_v["obligaciones"]],
    }
    material = {
        "muerte_codigo": verdad_anon["muerte_codigo"],
        "nota_previa": ("Antes de la segunda muerte de esta terna se "
                        "registró un cambio de memoria en la población. "
                        "Es un hecho de la corrida; no tienes que "
                        "adivinarlo ni puntúa."),
        "ficha_de_muerte": ficha,
        "extracto_del_registro": extracto_anon,
    }
    return material, verdad_anon, mapa


def main():
    ruta_cruda, dir_fichas, dir_salida = sys.argv[1], sys.argv[2], sys.argv[3]
    with open(ruta_cruda, encoding="utf-8") as f:
        cruda = json.load(f)
    if not cruda.get("cadena_ok"):
        raise SystemExit("cadena del libro NO íntegra: no hay material válido")
    fichas_texto = {}
    if os.path.isdir(dir_fichas):
        for nombre in os.listdir(dir_fichas):
            if nombre.startswith("ficha-") and nombre.endswith(".md"):
                with open(os.path.join(dir_fichas, nombre),
                          encoding="utf-8") as f:
                    fichas_texto[nombre[len("ficha-"):].rsplit("-tick", 1)[0]] = f.read()
    os.makedirs(dir_salida, exist_ok=True)
    terna = construir_verdad(cruda)
    mapas = {}
    hashes = {}
    for muerte_v in terna:
        material, verdad_anon, mapa = anonimizar_muerte(
            cruda, muerte_v, fichas_texto)
        cod = verdad_anon["muerte_codigo"]
        for nombre, obj in ((f"material_{cod}.json", material),
                            (f"verdad_anon_{cod}.json", verdad_anon)):
            ruta = os.path.join(dir_salida, nombre)
            with open(ruta, "w", encoding="utf-8") as f:
                json.dump(obj, f, ensure_ascii=False, indent=1)
            with open(ruta, "rb") as f:
                hashes[nombre] = hashlib.sha256(f.read()).hexdigest()
        mapas[cod] = {v: k for k, v in mapa.items()}
    with open(os.path.join(dir_salida, "mapa_codigos.json"), "w",
              encoding="utf-8") as f:
        json.dump(mapas, f, ensure_ascii=False, indent=1)
    print(json.dumps({"ok": True, "hashes": hashes}, ensure_ascii=False))


if __name__ == "__main__":
    main()
