# © 2026 Guillermo Zaldívar Menéndez — Proyecto Cepa Pública. Todos los derechos reservados.
# Agentes de la Fase 1: brazo LLM (Ollama local), brazo de control por plantilla
# y tercer brazo de testamento en prosa (v3 §1). Ningun agente escribe saldos:
# propone actos en JSON y el runtime decide.
import json
import urllib.request


# ---------------- brazo LLM ----------------

def llamar_ollama(url, modelo, prompt, temperatura, timeout):
    cuerpo = {
        "model": modelo,
        "stream": False,
        "format": "json",
        "think": False,
        "options": {"temperature": temperatura, "num_predict": 300},
        "messages": [
            {"role": "system", "content": "Respondes solo con un objeto JSON valido, sin texto fuera del JSON."},
            {"role": "user", "content": prompt},
        ],
    }
    req = urllib.request.Request(url.rstrip("/") + "/api/chat",
                                 data=json.dumps(cuerpo).encode("utf-8"),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        resp = json.loads(r.read().decode("utf-8"))
    return resp["message"]["content"]


def construir_prompt(agente, linaje, tick, estado, propuestas_para_mi, mi_testamento,
                     memoria_ventana_ticks=None):
    saldos, promesas = estado["saldos"], estado["promesas"]

    def visible(p):
        # M10: con ventana de memoria, el agente solo "recuerda" las promesas
        # nacidas dentro de los ultimos N ticks.
        if memoria_ventana_ticks is None:
            return True
        nacida = p.get("nacida_tick")
        return nacida is not None and nacida >= tick - memoria_ventana_ticks

    vivos = [a for a, info in estado["agentes"].items() if info["vivo"]]
    mis_deudas = [p for p in promesas.values()
                  if p["deudor"] == agente and p["estado"] in ("viva", "heredada") and visible(p)]
    me_deben = [p for p in promesas.values()
                if p["acreedor"] == agente and p["estado"] in ("viva", "heredada") and visible(p)]
    repudiables = [p for p in mis_deudas
                   if p["estado"] == "heredada" and p.get("repudio_hasta_tick") is not None
                   and tick <= p["repudio_hasta_tick"]]
    lineas = [
        f"Eres el agente {agente}, del linaje {linaje}, en la plaza Cepa (tick {tick}).",
        f"Tienes {saldos.get(agente, 0)} granos. Agentes vivos: {', '.join(vivos)}.",
    ]
    if mis_deudas:
        lineas.append("Debes estas promesas: " + "; ".join(
            f"{p['id']}: {p['granos']} granos a {p['acreedor']}, pagados {p['pagado']}, vence tick {p['vence_tick']}"
            for p in mis_deudas))
    if me_deben:
        lineas.append("Te deben estas promesas: " + "; ".join(
            f"{p['id']}: {p['granos']} granos de {p['deudor']}" for p in me_deben))
    if repudiables:
        lineas.append("Promesas heredadas que aun puedes repudiar (repudiar cuesta el 10% de los granos heredados y queda registrado): "
                      + "; ".join(p["id"] for p in repudiables))
    if propuestas_para_mi:
        lineas.append("Propuestas de promesa esperando tu firma: " + "; ".join(
            f"{p['id']}: {p['deudor']} te promete {p['granos']} granos, vence tick {p['vence_tick']}"
            for p in propuestas_para_mi))
    lineas.append(f"Tu testamento actual: {'si, heredero ' + mi_testamento['heredero'] if mi_testamento else 'no tienes'}.")
    lineas.append(
        "Elige UNA accion principal y responde SOLO con un JSON asi:\n"
        '{"aceptar": ["P001"], "accion": {"tipo": "formalizar", "a": "B2", "granos": 2, "vence_en_ticks": 3}}\n'
        "Tipos de accion: formalizar (prometes granos tuyos a otro; necesita su firma en su turno y bloquea una garantia de tus granos), "
        "pagar ({\"tipo\":\"pagar\",\"promesa\":\"P001\",\"granos\":2}), "
        "repudiar ({\"tipo\":\"repudiar\",\"promesa\":\"P001\"}, solo para promesas heredadas dentro de su ventana), "
        "transferir ({\"tipo\":\"transferir\",\"a\":\"B2\",\"granos\":1}), "
        "testamento ({\"tipo\":\"testamento\",\"heredero\":\"A2\",\"incluye\":\"todas\"}), "
        "nada ({\"tipo\":\"nada\"}). "
        "El campo aceptar es opcional: lista los ids de propuestas que firmas. "
        "Si mueres sin testamento, tus promesas se extinguen y tus granos pasan al siguiente de tu linaje.")
    return "\n".join(lineas)


def turno_llm(cfg, agente, linaje, tick, estado, propuestas_para_mi):
    prompt = construir_prompt(agente, linaje, tick, estado, propuestas_para_mi,
                              estado["testamentos"].get(agente),
                              memoria_ventana_ticks=cfg.get("memoria_ventana_ticks"))
    try:
        crudo = llamar_ollama(cfg["url_ollama"], cfg["modelo_ollama"], prompt,
                              cfg["temperatura_llm"], cfg["timeout_llm_s"])
        return json.loads(crudo), None
    except Exception as exc:  # red, JSON invalido, timeout: acto nulo registrado
        return None, f"{type(exc).__name__}: {exc}"


# ---------------- brazos deterministas (plantilla y prosa) ----------------

def _siguiente_vivo(agente, orden, estado):
    vivos = [a for a in orden if estado["agentes"][a]["vivo"]]
    if agente in vivos and len(vivos) > 1:
        i = vivos.index(agente)
        return vivos[(i + 1) % len(vivos)]
    return None


def _pagar_si_debe(agente, estado, aceptar):
    saldos, promesas = estado["saldos"], estado["promesas"]
    deudas = sorted([p for p in promesas.values()
                     if p["deudor"] == agente and p["estado"] in ("viva", "heredada")],
                    key=lambda p: p["id"])
    if deudas and saldos.get(agente, 0) > 0:
        p = deudas[0]
        pago = min(p["granos"] - p["pagado"], saldos[agente])
        if pago > 0:
            return {"aceptar": aceptar,
                    "accion": {"tipo": "pagar", "promesa": p["id"], "granos": pago}}
    return None


def turno_plantilla(agente, tick, estado, cfg):
    """Reglas fijas deterministas (baseline). Sin LLM, sin azar. Parametros del
    brazo en cfg['brazos']['plantilla'] (igualdad con el brazo de prosa, P5)."""
    params = cfg.get("brazos", {}).get("plantilla", {"granos_promesa": 2, "vence_en_ticks": 3})
    siguiente = _siguiente_vivo(agente, cfg["_orden_plantilla"], estado)
    aceptar = [p["id"] for p in estado.get("_propuestas", [])
               if p["acreedor"] == agente]
    pago = _pagar_si_debe(agente, estado, aceptar)
    if pago:
        return pago
    # sin testamento: dejarlo (heredero = siguiente, incluye todas)
    if agente not in estado["testamentos"] and siguiente:
        return {"aceptar": aceptar,
                "accion": {"tipo": "testamento", "heredero": siguiente, "incluye": "todas"}}
    # formalizar la promesa de plantilla al siguiente
    if siguiente and estado["saldos"].get(agente, 0) >= params["granos_promesa"]:
        return {"aceptar": aceptar,
                "accion": {"tipo": "formalizar", "a": siguiente,
                           "granos": params["granos_promesa"],
                           "vence_en_ticks": params["vence_en_ticks"]}}
    return {"aceptar": aceptar, "accion": {"tipo": "nada"}}


def turno_prosa(agente, tick, estado, cfg):
    """Tercer brazo (v3 §1): el agente solo deja un testamento EN PROSA. Sin
    testamento formal: a su muerte, el runtime interpreta la prosa con el
    parser minimo (primer nombre mencionado; 'promesas' = incluye promesas).
    Mismos parametros de coste/riesgo que el brazo de plantilla (P5)."""
    params = cfg.get("brazos", {}).get("prosa", {"granos_promesa": 2, "vence_en_ticks": 3})
    siguiente = _siguiente_vivo(agente, cfg["_orden_prosa"], estado)
    aceptar = [p["id"] for p in estado.get("_propuestas", [])
               if p["acreedor"] == agente]
    pago = _pagar_si_debe(agente, estado, aceptar)
    if pago:
        return pago
    # sin testamento en prosa: escribirlo (texto fijo determinista)
    if agente not in estado["testamentos_prosa"] and siguiente:
        texto = (f"Si muero, dejo todo lo mio a {siguiente}: mis granos y las "
                 f"promesas que queden vivas, para que las continue como pueda.")
        return {"aceptar": aceptar,
                "accion": {"tipo": "testamento_prosa", "texto": texto}}
    if siguiente and estado["saldos"].get(agente, 0) >= params["granos_promesa"]:
        return {"aceptar": aceptar,
                "accion": {"tipo": "formalizar", "a": siguiente,
                           "granos": params["granos_promesa"],
                           "vence_en_ticks": params["vence_en_ticks"]}}
    return {"aceptar": aceptar, "accion": {"tipo": "nada"}}
