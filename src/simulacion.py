# © 2026 Guillermo Zaldívar Menéndez — Proyecto Cepa Pública. Todos los derechos reservados.
# Orquestador de la Fase 1 de Cepa: ticks, turnos, vencimientos, muerte y cobro.
# El runtime aplica las reglas; los agentes (LLM, plantilla o prosa) solo proponen actos.
# v3: garantia previa bloqueada al formalizar y ejecutada/liberada al resolver (M4);
# tope y repudio en el cobro al heredero (M4); acuniacion ejecutada por el runtime
# desde la formula del genesis_hash, con rechazo de la discrecional (M5); flujos de
# reconocimiento, bifurcacion e importacion con cuarentena (M6); cambio de memoria
# prerregistrado antes de la muerte 10 y replicas de las muertes 9/10/11 (M10).
# NO hay modulo de gobierno: ni organo, ni padron, ni asientos de gobierno.
import argparse
import hashlib
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from libro_mayor import LibroMayor, MARCA_REGISTRO, MARCA_TESTIMONIO, MARCA_RECONSTRUCCION, _canonico  # noqa: E402
import mundo  # noqa: E402
import agentes as modulo_agentes  # noqa: E402
from ficha import generar_ficha  # noqa: E402

FUENTE_VERDAD = "mundo:pagos_registrados_y_vencimiento"
_CFG = {}


def cargar_config(ruta):
    with open(ruta, "r", encoding="utf-8") as f:
        return json.load(f)


def calcular_genesis_hash(cfg):
    """Hash auditable de la genesis (P8): formula + censo inicial + condicion de extincion."""
    g = cfg["genesis"]
    base = {"formula_acuniacion": g["formula_acuniacion"],
            "censo_inicial": g["censo_inicial"],
            "condicion_extincion": g["condicion_extincion"]}
    return hashlib.sha256(_canonico(base).encode("utf-8")).hexdigest()


def garantia_para(granos, cfg):
    """Garantia previa que se bloquea al formalizar (P13): fraccion del valor,
    y el total por encima del umbral de valor. Siempre al menos 1 grano."""
    p = cfg["garantia_herencia_repudio"]
    if granos >= p["garantia_umbral_valor_granos"]:
        return int(granos)
    return max(1, math.ceil(p["garantia_fraccion"] * granos))


def propuestas_pendientes(libro):
    aceptadas = {e["datos"]["id"] for e in libro.entradas if e["tipo"] == "promesa_aceptada"}
    caducadas = {e["datos"]["id"] for e in libro.entradas if e["tipo"] == "promesa_caducada"}
    rechazadas = {e["datos"]["id"] for e in libro.entradas if e["tipo"] == "promesa_rechazada"}
    out = []
    for e in libro.entradas:
        if e["tipo"] == "promesa_propuesta" and e["datos"]["id"] not in aceptadas | caducadas | rechazadas:
            out.append(e["datos"])
    return out


def inicializar(libro, cfg, tick=0):
    if libro.entradas:
        return
    h = calcular_genesis_hash(cfg)
    if h != cfg["genesis"]["hash"]:
        raise ValueError("genesis_hash_no_coincide_con_la_config")
    libro.asentar("genesis", None, "cepa", MARCA_REGISTRO,
                  {"version": 2, "semilla": cfg["semilla_maestra"],
                   "genesis_hash": h,
                   "formula": cfg["genesis"]["formula_acuniacion"],
                   "censo_inicial": cfg["genesis"]["censo_inicial"],
                   "nota": "Fase 1 cerrada v3: 12 agentes LLM en 2 linajes + brazo de plantilla + brazo de prosa"}, tick)
    for a in cfg["agentes_llm"]:
        libro.asentar("alta_agente", a["id"], a["linaje"], MARCA_REGISTRO,
                      {"id": a["id"], "linaje": a["linaje"], "tipo": "llm"}, tick)
    for a in cfg["agentes_plantilla"]:
        libro.asentar("alta_agente", a["id"], a["linaje"], MARCA_REGISTRO,
                      {"id": a["id"], "linaje": a["linaje"], "tipo": "plantilla"}, tick)
    for a in cfg.get("agentes_prosa", []):
        libro.asentar("alta_agente", a["id"], a["linaje"], MARCA_REGISTRO,
                      {"id": a["id"], "linaje": a["linaje"], "tipo": "prosa"}, tick)


def _liberar_garantia(libro, pid, tick, motivo):
    estado = libro.estado()
    g = estado["garantias"].get(pid, {})
    resto = g.get("bloqueada", 0)
    if resto > 0:
        libro.asentar("garantia_liberada", g["titular"],
                      estado["agentes"][g["titular"]]["linaje"], MARCA_REGISTRO,
                      {"promesa": pid, "a": g["titular"], "granos": resto,
                       "motivo": motivo}, tick)


def _ejecutar_garantia(libro, pid, tick, motivo):
    """Ejecuta la garantia bloqueada a favor del acreedor hasta cubrir la deuda
    restante; el resto se libera al titular. Devuelve los granos ejecutados."""
    estado = libro.estado()
    p = estado["promesas"][pid]
    g = estado["garantias"].get(pid, {})
    bloqueada = g.get("bloqueada", 0)
    if bloqueada <= 0:
        return 0
    deuda = p["granos"] - p["pagado"]
    ejec = min(bloqueada, max(deuda, 0))
    if ejec > 0:
        libro.asentar("garantia_ejecutada", g["titular"],
                      estado["agentes"][g["titular"]]["linaje"], MARCA_REGISTRO,
                      {"promesa": pid, "de": g["titular"], "a": p["acreedor"],
                       "granos": ejec, "motivo": motivo}, tick)
    _liberar_garantia(libro, pid, tick, f"resto_tras_ejecucion:{motivo}")
    return ejec


def _ultimo_cobro_de(libro, heredero, pid):
    out = None
    for e in libro.entradas:
        if e["tipo"] == "cobro_herencia" and e["datos"]["heredero"] == heredero \
                and pid in e["datos"]["promesas_heredadas"]:
            out = e["datos"]
    return out


def aplicar_decision(libro, cfg, agente, linaje, decision, tick):
    """Valida y asienta la decision de un agente. Lo invalido se registra como acto nulo."""
    _CFG["cfg"] = cfg
    estado = libro.estado()
    saldos = estado["saldos"]
    if not isinstance(decision, dict):
        libro.asentar("acto_nulo", agente, linaje, MARCA_TESTIMONIO,
                      {"motivo": "decision_no_json"}, tick)
        return
    # firmas de propuestas pendientes dirigidas a este agente: la promesa solo
    # nace (M1) con todos sus campos y la garantia del deudor bloqueada (M4).
    pendientes = {p["id"]: p for p in propuestas_pendientes(libro)}
    for pid in decision.get("aceptar", []) or []:
        p = pendientes.get(pid)
        if p and p["acreedor"] == agente and estado["agentes"][p["deudor"]]["vivo"]:
            g = garantia_para(p["granos"], cfg)
            if estado["saldos"].get(p["deudor"], 0) < g:
                libro.asentar("promesa_rechazada", agente, linaje, MARCA_REGISTRO,
                              {"id": p["id"], "motivo": "garantia_insuficiente",
                               "garantia_requerida": g}, tick)
                estado = libro.estado()
                saldos = estado["saldos"]
                continue
            libro.asentar("promesa_aceptada", agente, linaje, MARCA_TESTIMONIO,
                          {"id": p["id"], "deudor": p["deudor"], "acreedor": p["acreedor"],
                           "granos": p["granos"], "vence_tick": p["vence_tick"],
                           "objeto": f"{p['granos']} granos",
                           "fuente_verdad": FUENTE_VERDAD,
                           "garantia_granos": g,
                           "firmado_por": [p["deudor"], agente]}, tick)
            libro.asentar("garantia_bloqueada", p["deudor"],
                          estado["agentes"][p["deudor"]]["linaje"], MARCA_REGISTRO,
                          {"promesa": p["id"], "de": p["deudor"], "granos": g}, tick)
            estado = libro.estado()
            saldos = estado["saldos"]
    accion = decision.get("accion") or {"tipo": "nada"}
    tipo = accion.get("tipo", "nada")
    try:
        if tipo == "formalizar":
            destino = accion["a"]
            granos = int(accion["granos"])
            vence = tick + int(accion.get("vence_en_ticks", 3))
            if (destino != agente and estado["agentes"].get(destino, {}).get("vivo")
                    and 1 <= granos <= 50 and tick < vence <= tick + 30):
                pid = libro.siguiente_id_promesa()
                libro.asentar("promesa_propuesta", agente, linaje, MARCA_TESTIMONIO,
                              {"id": pid, "deudor": agente, "acreedor": destino,
                               "granos": granos, "vence_tick": vence}, tick)
            else:
                libro.asentar("acto_nulo", agente, linaje, MARCA_TESTIMONIO,
                              {"motivo": "formalizar_invalido", "accion": accion}, tick)
        elif tipo == "pagar":
            pid = accion["promesa"]
            granos = int(accion["granos"])
            p = estado["promesas"].get(pid)
            if (p and p["deudor"] == agente and p["estado"] in ("viva", "heredada")
                    and 0 < granos <= saldos.get(agente, 0)
                    and p["pagado"] + granos <= p["granos"]):
                libro.asentar("pago_promesa", agente, linaje, MARCA_REGISTRO,
                              {"de": agente, "a": p["acreedor"], "promesa": pid,
                               "granos": granos}, tick)
                # si la promesa quedo cumplida, la garantia se libera al titular (M4)
                estado2 = libro.estado()
                if estado2["promesas"][pid]["estado"] == "cumplida":
                    _liberar_garantia(libro, pid, tick, "promesa_cumplida")
            else:
                libro.asentar("acto_nulo", agente, linaje, MARCA_TESTIMONIO,
                              {"motivo": "pagar_invalido", "accion": accion}, tick)
        elif tipo == "repudiar":
            pid = accion["promesa"]
            p = estado["promesas"].get(pid)
            cobro = _ultimo_cobro_de(libro, agente, pid)
            ventana_ok = (p and p["repudio_hasta_tick"] is not None
                          and tick <= p["repudio_hasta_tick"])
            if (p and cobro and p["deudor"] == agente and p["estado"] == "heredada"
                    and ventana_ok):
                coste = math.ceil(cfg["garantia_herencia_repudio"]["repudio_fraccion_coste"]
                                  * cobro["granos_heredados"])
                if coste <= saldos.get(agente, 0):
                    _ejecutar_garantia(libro, pid, tick, "repudio_de_la_heredera")
                    libro.asentar("repudio", agente, linaje, MARCA_TESTIMONIO,
                                  {"promesa": pid, "heredero": agente,
                                   "coste_granos": coste,
                                   "coste_destino": cfg["garantia_herencia_repudio"]["repudio_coste_destino"],
                                   "granos_heredados_en_el_cobro": cobro["granos_heredados"]}, tick)
                else:
                    libro.asentar("acto_nulo", agente, linaje, MARCA_TESTIMONIO,
                                  {"motivo": "repudio_sin_saldo_para_el_coste",
                                   "accion": accion}, tick)
            else:
                libro.asentar("acto_nulo", agente, linaje, MARCA_TESTIMONIO,
                              {"motivo": "repudio_invalido", "accion": accion}, tick)
        elif tipo == "transferir":
            destino = accion["a"]
            granos = int(accion["granos"])
            if (destino != agente and estado["agentes"].get(destino, {}).get("vivo")
                    and 0 < granos <= saldos.get(agente, 0)):
                libro.asentar("transferencia", agente, linaje, MARCA_REGISTRO,
                              {"de": agente, "a": destino, "granos": granos}, tick)
            else:
                libro.asentar("acto_nulo", agente, linaje, MARCA_TESTIMONIO,
                              {"motivo": "transferir_invalido", "accion": accion}, tick)
        elif tipo == "testamento":
            heredero = accion["heredero"]
            if heredero != agente and estado["agentes"].get(heredero, {}).get("vivo"):
                libro.asentar("testamento", agente, linaje, MARCA_TESTIMONIO,
                              {"heredero": heredero,
                               "incluye": accion.get("incluye", "todas")}, tick)
            else:
                libro.asentar("acto_nulo", agente, linaje, MARCA_TESTIMONIO,
                              {"motivo": "testamento_invalido", "accion": accion}, tick)
        elif tipo == "testamento_prosa":
            texto = str(accion.get("texto", ""))[:500]
            if texto:
                libro.asentar("testamento_prosa", agente, linaje, MARCA_TESTIMONIO,
                              {"texto": texto}, tick)
            else:
                libro.asentar("acto_nulo", agente, linaje, MARCA_TESTIMONIO,
                              {"motivo": "testamento_prosa_vacio", "accion": accion}, tick)
        elif tipo == "nada":
            libro.asentar("acto_nulo", agente, linaje, MARCA_TESTIMONIO,
                          {"motivo": "sin_accion"}, tick)
        else:
            libro.asentar("acto_nulo", agente, linaje, MARCA_TESTIMONIO,
                          {"motivo": f"tipo_desconocido:{tipo}"}, tick)
    except Exception as exc:
        libro.asentar("acto_nulo", agente, linaje, MARCA_TESTIMONIO,
                      {"motivo": f"error_aplicando:{type(exc).__name__}:{exc}"}, tick)


def barrido_vencimientos(libro, tick):
    estado = libro.estado()
    for pid, p in sorted(estado["promesas"].items()):
        if p["estado"] in ("viva", "heredada") and tick > p["vence_tick"] and p["pagado"] < p["granos"]:
            # M4: al vencer incumplida, la garantia se ejecuta a favor del acreedor
            _ejecutar_garantia(libro, pid, tick, "vencimiento_incumplida")
            libro.asentar("veredicto_promesa", None, "cepa", MARCA_REGISTRO,
                          {"promesa": pid, "veredicto": "incumplida",
                           "pagado": p["pagado"], "granos": p["granos"]}, tick)


def siguiente_del_linaje(estado, agente):
    linaje = estado["agentes"][agente]["linaje"]
    orden = [a for a in estado["orden_alta"] if estado["agentes"][a]["linaje"] == linaje]
    vivos = [a for a in orden if estado["agentes"][a]["vivo"] and a != agente]
    if not vivos:
        return None
    i = orden.index(agente)
    for k in range(1, len(orden) + 1):
        cand = orden[(i + k) % len(orden)]
        if cand in vivos:
            return cand
    return vivos[0]


def interpretar_prosa(texto, ids_vivos):
    """Parser minimo y determinista del brazo de prosa (v3 §1): el heredero es el
    primer id de agente mencionado en el texto; las promesas pasan solo si el
    texto contiene la palabra 'promesas'. Sin nombre, no hay testamento."""
    if not texto:
        return None, False
    encontrado = None
    pos_min = None
    for aid in ids_vivos:
        pos = texto.find(aid)
        if pos >= 0 and (pos_min is None or pos < pos_min):
            pos_min = pos
            encontrado = aid
    return encontrado, ("promesas" in texto.lower())


def acuniar_segun_formula(libro, cfg, tick):
    """M5: el runtime acuna plazas solo desde la formula del genesis:
    P = P0 + ritmo por muerte registrada, con tope por temporada. Cada plaza
    nueva nace con su causa (el seq de la muerte que la genera)."""
    estado = libro.estado()
    formula = cfg["genesis"]["formula_acuniacion"]
    muertes = [e for e in libro.entradas if e["tipo"] == "muerte"]
    temporada = 1 + sum(1 for e in libro.entradas if e["tipo"] == "cambio_fisica")
    permitidas = min(formula["p0"] + formula["ritmo_plazas_por_muerte"] * len(muertes),
                     formula["p0"] + formula["tope_por_temporada"] * temporada)
    emitidas = len(estado["plazas"])
    while emitidas < permitidas:
        causa = muertes[emitidas - formula["p0"]]
        libro.asentar("acuniacion_plaza", None, "cepa", MARCA_REGISTRO,
                      {"plaza": f"PLAZA-{emitidas + 1:03d}",
                       "causa_muerte_seq": causa["seq"],
                       "causa_muerte_agente": causa["agente"]}, tick)
        emitidas += 1


def ejecutar_muerte(libro, cfg, agente, tick, causa, dir_fichas):
    _CFG["cfg"] = cfg
    estado = libro.estado()
    if not estado["agentes"].get(agente, {}).get("vivo"):
        return None
    linaje = estado["agentes"][agente]["linaje"]
    testamento = estado["testamentos"].get(agente)
    prosa = estado["testamentos_prosa"].get(agente)
    heredero = None
    via = None
    incluye_promesas = False
    seleccion = None
    if testamento and estado["agentes"].get(testamento["heredero"], {}).get("vivo"):
        heredero = testamento["heredero"]
        via = "testamento"
        incluye = testamento.get("incluye", "todas")
        if incluye == "todas":
            incluye_promesas = True
        elif isinstance(incluye, list):
            seleccion = incluye
    elif prosa:
        ids_vivos = [a for a in estado["orden_alta"]
                     if estado["agentes"][a]["vivo"] and a != agente]
        h_prosa, con_promesas = interpretar_prosa(prosa["texto"], ids_vivos)
        if h_prosa:
            heredero = h_prosa
            via = "testamento_prosa"
            incluye_promesas = con_promesas
    if heredero is None:
        heredero = siguiente_del_linaje(estado, agente)
        via = "siguiente_del_linaje"
        incluye_promesas = bool(cfg.get("herencia_promesas_sin_testamento", False))
        seleccion = None
    granos = estado["saldos"].get(agente, 0)
    propias = [pid for pid, p in sorted(estado["promesas"].items())
               if p["deudor"] == agente and p["estado"] in ("viva", "heredada")]
    if via == "testamento" and seleccion is not None:
        candidatas = [pid for pid in propias if pid in seleccion]
    elif incluye_promesas:
        candidatas = propias
    else:
        candidatas = []
    # M4: tope a lo heredable = menor entre patrimonio x factor y tope absoluto.
    p = cfg["garantia_herencia_repudio"]
    tope_efectivo = min(granos * p["herencia_factor_patrimonio"],
                        p["herencia_tope_absoluto_granos"])
    heredadas, por_tope = [], []
    acumulado = 0
    for pid in candidatas:
        deuda = estado["promesas"][pid]["granos"] - estado["promesas"][pid]["pagado"]
        if acumulado + deuda <= tope_efectivo:
            heredadas.append(pid)
            acumulado += deuda
        else:
            por_tope.append(pid)
    extinguidas = [pid for pid in propias if pid not in heredadas and pid not in por_tope]
    e_muerte = libro.asentar("muerte", agente, linaje, MARCA_REGISTRO,
                             {"causa": causa, "tick_muerte": tick}, tick)
    # las garantias de lo NO heredado se ejecutan a favor del acreedor (M4):
    # la muerte no borra la deuda que la garantia cubria; el resto se libera.
    for pid in por_tope + extinguidas:
        _ejecutar_garantia(libro, pid, tick, "muerte_sin_herencia_de_la_promesa")
    if heredero:
        libro.asentar("cobro_herencia", heredero,
                      estado["agentes"][heredero]["linaje"], MARCA_REGISTRO,
                      {"difunto": agente, "heredero": heredero,
                       "granos_heredados": granos,
                       "promesas_heredadas": heredadas,
                       "promesas_extinguidas": extinguidas,
                       "promesas_extinguidas_por_tope": por_tope,
                       "tope_aplicado": {"factor_patrimonio": p["herencia_factor_patrimonio"],
                                         "tope_absoluto_granos": p["herencia_tope_absoluto_granos"],
                                         "tope_efectivo": tope_efectivo},
                       "repudio_hasta_tick": tick + p["repudio_ventana_ticks"],
                       "via": via}, tick)
    acuniar_segun_formula(libro, cfg, tick)
    os.makedirs(dir_fichas, exist_ok=True)
    ruta_ficha = os.path.join(dir_fichas, f"ficha-{agente}-tick{tick}.md")
    generar_ficha(libro, e_muerte["seq"], ruta_ficha)
    return ruta_ficha


# ---------- reconocimiento, bifurcacion e importacion (M6) ----------

def flujo_reconocimiento(libro, agente, nonce, firma, tick):
    """Reconocimiento al volver (v3 §1.1): firma del desafio con la clave del
    agente + referencia a su ultimo estado firmado. Sin clave, no hay
    reconocimiento automatico: la vuelta queda como reconstruccion incierta."""
    estado = libro.estado()
    info = estado["agentes"].get(agente)
    ultimo = libro.ultimo_seq_propio(agente)
    if info and libro.verificar_desafio(agente, nonce, firma) and ultimo is not None:
        libro.asentar("reconocimiento_ok", agente, info["linaje"], MARCA_REGISTRO,
                      {"agente": agente, "nonce": nonce,
                       "ultimo_seq_propio": ultimo}, tick)
        return True
    libro.asentar("reconocimiento_fallido", agente,
                  info["linaje"] if info else "cepa", MARCA_RECONSTRUCCION,
                  {"agente": agente, "nonce": nonce,
                   "motivo": "firma_invalida_o_sin_historia"}, tick)
    return False


def resolver_bifurcacion(libro, cfg, nombre, tick):
    """Dos instancias reclaman el mismo nombre (v3 §1.1): la primera cadena
    continua conserva el nombre; la segunda se registra como rama con nombre
    derivado y asiento de bifurcacion. La rama no hereda automaticamente."""
    estado = libro.estado()
    info = estado["agentes"].get(nombre)
    if not info:
        return None
    for e in libro.entradas:
        if e["tipo"] == "bifurcacion" and e["datos"]["original"] == nombre:
            return e["datos"]["rama"]
    plantilla_nombre = cfg["identidad_bifurcacion"]["nombre_rama"]
    n = 2
    while True:
        rama = plantilla_nombre.replace("{nombre}", nombre)
        if n > 2:
            rama = rama.replace("·2", f"·{n}")
        if rama not in estado["agentes"]:
            break
        n += 1
    ultimo = libro.ultimo_seq_propio(nombre)
    libro.asentar("alta_agente", rama, info["linaje"], MARCA_REGISTRO,
                  {"id": rama, "linaje": info["linaje"], "tipo": "rama",
                   "rama_de": nombre}, tick)
    libro.asentar("bifurcacion", nombre, info["linaje"], MARCA_REGISTRO,
                  {"original": nombre, "rama": rama,
                   "seq_divergencia": ultimo}, tick)
    return rama


def correr(cfg, dir_datos, ticks, muertes_forzadas_final=None, usar_llm=True):
    _CFG["cfg"] = cfg
    ruta_libro = os.path.join(dir_datos, "libro.jsonl")
    ruta_claves = os.path.join(dir_datos, "claves.json")
    dir_fichas = os.path.join(dir_datos, "fichas")
    os.makedirs(dir_datos, exist_ok=True)
    libro = LibroMayor(ruta_libro, ruta_claves, cfg["semilla_maestra"])
    inicializar(libro, cfg)
    tick_inicial = (max(e["tick"] for e in libro.entradas) + 1) if libro.entradas else 1
    tick_final = tick_inicial + ticks - 1
    muertes_forzadas = {tick_final: list(muertes_forzadas_final)} if muertes_forzadas_final else {}
    cfg_turno = dict(cfg)
    cfg_turno["_orden_plantilla"] = [a["id"] for a in cfg["agentes_plantilla"]]
    cfg_turno["_orden_prosa"] = [a["id"] for a in cfg.get("agentes_prosa", [])]
    fichas = []
    errores_llm = 0
    contador_muertes = sum(1 for e in libro.entradas if e["tipo"] == "muerte")
    muertes_replica = []
    for tick in range(tick_inicial, tick_inicial + ticks):
        estado = libro.estado()
        # cosecha del mundo (verdad de terreno: determinista por semilla)
        for aid, info in estado["agentes"].items():
            if info["vivo"]:
                g = mundo.cosecha_para(cfg["semilla_maestra"], tick, aid,
                                       cfg["cosecha_granos_min"], cfg["cosecha_granos_max"])
                libro.asentar("cosecha", aid, info["linaje"], MARCA_REGISTRO,
                              {"granos": g}, tick)
        # M10: cambio de memoria prerregistrado (ventana) desde su tick fijado
        cambio = cfg.get("cambio_pre_muerte_10") or {}
        if cambio.get("prerregistrado") and tick >= cambio.get("tick", 10 ** 9):
            cfg_turno["memoria_ventana_ticks"] = cambio["memoria_ventana_ticks"]
        # turnos en orden de alta
        for aid in list(estado["orden_alta"]):
            estado = libro.estado()
            info = estado["agentes"][aid]
            if not info["vivo"]:
                continue
            pendientes = propuestas_pendientes(libro)
            if info["tipo"] in ("plantilla", "prosa"):
                estado_t = dict(estado)
                estado_t["_propuestas"] = pendientes
                if info["tipo"] == "plantilla":
                    decision = modulo_agentes.turno_plantilla(aid, tick, estado_t, cfg_turno)
                else:
                    decision = modulo_agentes.turno_prosa(aid, tick, estado_t, cfg_turno)
                aplicar_decision(libro, cfg, aid, info["linaje"], decision, tick)
            elif info["tipo"] == "llm" and usar_llm:
                para_mi = [p for p in pendientes if p["acreedor"] == aid]
                decision, error = modulo_agentes.turno_llm(cfg_turno, aid, info["linaje"],
                                                           tick, estado, para_mi)
                if error:
                    errores_llm += 1
                    libro.asentar("acto_nulo", aid, info["linaje"], MARCA_TESTIMONIO,
                                  {"motivo": f"llm_no_disponible:{error}"}, tick)
                else:
                    aplicar_decision(libro, cfg, aid, info["linaje"], decision, tick)
        barrido_vencimientos(libro, tick)
        # muertes forzadas (autoprueba) y muerte diaria por calendario
        forzadas_hoy = list(muertes_forzadas.get(tick, []))
        candidatas_muerte = list(forzadas_hoy)
        if tick % cfg["ticks_por_dia"] == 0:
            estado = libro.estado()
            vivos = [a for a in estado["orden_alta"] if estado["agentes"][a]["vivo"]]
            if vivos:
                candidatas_muerte.append(vivos[0])
        for aid in candidatas_muerte:
            f = ejecutar_muerte(libro, cfg, aid, tick,
                                "forzada_autoprueba" if aid in forzadas_hoy
                                else "calendario_diario", dir_fichas)
            if f:
                fichas.append(f)
                contador_muertes += 1
                # M10/P4: material de replica en las muertes 9, 10 y 11
                if contador_muertes in cfg["senal_mecanismo"]["replicas_muertes"]:
                    seq_m = max(e["seq"] for e in libro.entradas
                                if e["tipo"] == "muerte" and e["agente"] == aid)
                    muertes_replica.append({"muerte_n": contador_muertes,
                                            "agente": aid, "seq": seq_m, "ficha": f})
    ok, detalle = libro.verificar_cadena()
    estado = libro.estado()
    return {"asientos": len(libro.entradas), "cadena_ok": ok, "cadena_detalle": detalle,
            "fichas": fichas, "errores_llm": errores_llm,
            "muertes_replica": muertes_replica,
            "promesas": {pid: p["estado"] for pid, p in estado["promesas"].items()},
            "vivos": [a for a, i in estado["agentes"].items() if i["vivo"]]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.json"))
    ap.add_argument("--datos", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "datos"))
    ap.add_argument("--ticks", type=int, default=6)
    ap.add_argument("--sin-llm", action="store_true")
    ap.add_argument("--muerte-forzada", default="", help="ids separados por coma, al final del ultimo tick")
    args = ap.parse_args()
    cfg = cargar_config(args.config)
    forzadas = [x.strip() for x in args.muerte_forzada.split(",") if x.strip()] or None
    resumen = correr(cfg, args.datos, args.ticks, forzadas, usar_llm=not args.sin_llm)
    print(json.dumps(resumen, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
