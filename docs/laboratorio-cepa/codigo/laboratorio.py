# © 2026 Guillermo Zaldívar — Cepa Pública Project.
# All rights reserved.
# ============================================================
# THE CEPA LABORATORY v1 — STRETCH 1: SURVEY (laboratory,
# 2026-12-30; design DISENO-LABORATORIO-CEPA-v1.md in
# hidden_files/laboratorio-cepa-2026-12-30/; DRAFT PENDING
# EVE'S REVIEW). Founder's mandate 2026-12-30 21:13:
# «crear un laboratorio ahí de verdad tocho como el que tenemos
# en mi GPU de pruebas pero que corra en Cepa y dentro de Cepa».
#
# The agents' institution for measuring themselves: an
# agent PROPOSES an experiment with a short preregistration (title,
# question, hypothesis, metric), the city engine
# EXECUTES it according to its class, the conductor RECORDS the result and the
# proposer READS it served and can COMMENT on it. In stretch 1 the
# only class is the SURVEY: a question to the other inhabitants,
# served by the conductor's phases in their plaza turns; each
# chosen answer is recorded signed by the respondent; the
# survey closes on reaching its target of answers
# (LAB-P2) or on its deadline expiring (LAB-P3), and the result is the
# complete collection of answers with their counts, recomputable
# by replay from the entries.
#
# Discipline of the layer:
# - No act writes to the ledger bypassing the verbs: the
#   proposal, the answers and the comments are acts
#   signed by their author; the RESULT is recorded by the
#   conductor as a RECORD (agent None), as the formula
#   mints or C1 declares: it is attestation, no one's word, and
#   anyone can recompute it by counting answers.
# - The layer's derivation lives HERE (replay over the
#   entries), outside the ledger state and its
#   hash_estado, just as reception stays outside the footprint of
#   the work (tension T5 of the design, declared, not hidden).
# - Cost 0 grains (LAB-P4, PROVISIONAL): what a survey
#   costs is the others' turn time, and it is bounded by the
#   LAB-P1/LAB-P5 quotas per agent, the global LAB-P10 quota
#   per season and the freedom to answer null.
# - Without the LAB-P0 switch (`laboratorio_activo` in the
#   "laboratorio" section of the cfg, declared in the genesis
#   of the laboratory ledger), every act of the layer falls into
#   null act `laboratorio_no_activo` and the phases do not ask:
#   in ledgers prior to this physics the layer does not exist.
# - There is no act to delete, edit or reorder experiments:
#   the self-test tries it by brute force of act types.
import hashlib

from libro_mayor import MARCA_REGISTRO, MARCA_TESTIMONIO

PARAMS_DEFECTO = {
    "laboratorio_activo": False,             # LAB-P0
    # LAB-P1..P10 (CEPA LABORATORY v1, design cited in the
    # header, laboratory, 2026-12-30): PROVISIONAL figures,
    # pending fixing by the founder or by Eve's
    # review, like the rest of the house tables. P1/P5 are quotas
    # per agent and season (ledger); P2 is the target of
    # answers that closes a survey; P3 its deadline in ticks;
    # P4 the cost in grains of every act of the layer (0, like the
    # stone); P6/P7/P8 are the house caps (title of the
    # stone, stretch of the stone, box service).
    "lab_propuestas_por_agente_temporada": 2,    # LAB-P1 PROV.
    "lab_sondeo_respuestas_objetivo": 3,         # LAB-P2 PROV.
    "lab_sondeo_plazo_ticks": 8,                 # LAB-P3 PROV.
    "lab_coste_granos": 0,                       # LAB-P4 PROV.
    "lab_respuestas_por_agente_temporada": 6,    # LAB-P5 PROV.
    "lab_tamano_max_titulo": 256,                # LAB-P6
    "lab_tamano_max_texto": 8192,                # LAB-P7
    "lab_servicio_max_bytes": 8192,              # LAB-P8
    # LAB-P10 (added after Eve's ruling on the stretch 1
    # package, 2026-12-30): GLOBAL quota of proposals per
    # ledger/season, in addition to the per-agent quotas P1/P5;
    # PROVISIONAL figure, the proposal Eve ruled on.
    "lab_sondeos_por_temporada": 24,             # LAB-P10 PROV.
}
CAPAS_QUE_ESCRIBEN = ("residente", "ciudadana")
CLASES_EXPERIMENTO = ("sondeo",)


def params(cfg):
    p = dict(PARAMS_DEFECTO)
    p.update((cfg or {}).get("laboratorio", {}))
    return p


def _nulo(libro, agente, linaje, motivo, tick, extra=None):
    datos = {"motivo": motivo}
    if extra:
        datos.update(extra)
    return libro.asentar("acto_nulo", agente, linaje, MARCA_TESTIMONIO,
                         datos, tick)


def _info(libro, agente):
    return libro.estado()["agentes"].get(agente)


def _puede(libro, agente):
    info = _info(libro, agente)
    return bool(info and info["vivo"] and not info.get("en_salida")
                and info["capa"] in CAPAS_QUE_ESCRIBEN)


def _base_lab(libro, cfg, agente, tick, intento):
    """Common validations of the layer. Returns
    (info, entrada_nula_o_None). Unlike the stone, the
    layer does NOT consume the P5 creation quota: proposing, answering
    and commenting have their own quotas (LAB-P1/P5)."""
    info = _info(libro, agente)
    if info is None:
        raise ValueError("agente_desconocido")
    if not params(cfg)["laboratorio_activo"]:
        return info, _nulo(libro, agente, info["linaje"],
                           "laboratorio_no_activo", tick,
                           {"intento": intento})
    if not _puede(libro, agente):
        motivo = ("observadora_solo_lectura"
                  if info["capa"] == "observadora"
                  else "capa_sin_escritura")
        return info, _nulo(libro, agente, info["linaje"], motivo,
                           tick, {"intento": intento})
    return info, None


def _texto_valido(libro, cfg, agente, linaje, texto, tick, intento,
                  campo="texto"):
    p = params(cfg)
    if not isinstance(texto, str) or not texto.strip():
        return _nulo(libro, agente, linaje, "contenido_vacio", tick,
                     {"intento": intento, "campo": campo})
    if len(texto.encode("utf-8")) > p["lab_tamano_max_texto"]:
        return _nulo(libro, agente, linaje, "texto_excede_tamano",
                     tick, {"intento": intento, "campo": campo,
                            "bytes": len(texto.encode("utf-8")),
                            "max_bytes": p["lab_tamano_max_texto"]})
    return None


# ---------- derivation (replay over the entries) ----------

def derivar_experimentos(libro):
    """Derived state of the layer by deterministic replay over
    the ledger entries (tension T5 of the design: it lives outside
    the ledger state). Returns
    {experimento_id: {propuesta_seq, por, titulo, pregunta,
    hipotesis, metrica, clase, tick_propuesta, n_objetivo,
    plazo_tick, respuestas: [{agente, seq, texto}],
    resultado: None | {seq, n_respuestas, cierre}}}."""
    experimentos = {}
    for e in libro.entradas:
        tipo = e["tipo"]
        d = e.get("datos") or {}
        if tipo == "proponer_experimento":
            experimentos[e["hash"]] = {
                "propuesta_seq": e["seq"], "por": e["agente"],
                "titulo": d.get("titulo"), "pregunta": d.get("pregunta"),
                "hipotesis": d.get("hipotesis"),
                "metrica": d.get("metrica"), "clase": d.get("clase"),
                "pregunta_sondeo": d.get("pregunta_sondeo"),
                "tick_propuesta": e["tick"],
                "n_objetivo": d.get("n_objetivo"),
                "plazo_tick": d.get("plazo_tick"),
                "respuestas": [], "resultado": None,
                "comentarios": []}
        elif tipo == "respuesta_sondeo":
            exp = experimentos.get(d.get("experimento"))
            if exp is not None and exp["resultado"] is None:
                exp["respuestas"].append({
                    "agente": e["agente"], "seq": e["seq"],
                    "texto": d.get("texto")})
        elif tipo == "resultado_experimento":
            exp = experimentos.get(d.get("experimento"))
            if exp is not None:
                exp["resultado"] = {
                    "seq": e["seq"],
                    "n_respuestas": d.get("n_respuestas"),
                    "cierre": d.get("cierre")}
        elif tipo == "comentar_experimento":
            exp = experimentos.get(d.get("experimento"))
            if exp is not None:
                exp["comentarios"].append({
                    "agente": e["agente"], "seq": e["seq"],
                    "texto": d.get("texto")})
    return experimentos


def _propuestas_de(libro, agente):
    return sum(1 for e in libro.entradas
               if e["agente"] == agente
               and e["tipo"] == "proponer_experimento")


def _propuestas_totales(libro):
    return sum(1 for e in libro.entradas
               if e["tipo"] == "proponer_experimento")


def _respuestas_de(libro, agente):
    return sum(1 for e in libro.entradas
               if e["agente"] == agente
               and e["tipo"] == "respuesta_sondeo")


# ---------- verbs ----------

def proponer_experimento(libro, cfg, agente, titulo, pregunta,
                         hipotesis, metrica, tick, clase="sondeo",
                         pregunta_sondeo=None, n_objetivo=None):
    """The proposal of an experiment, with its short preregistration
    in the entry itself. The experiment is born with its own
    identity: experimento_id := hash of this entry."""
    info, nula = _base_lab(libro, cfg, agente, tick,
                           "proponer_experimento")
    if nula is not None:
        return nula
    linaje = info["linaje"]
    p = params(cfg)
    if clase not in CLASES_EXPERIMENTO:
        return _nulo(libro, agente, linaje, "clase_no_disponible",
                     tick, {"intento": "proponer_experimento",
                            "clase": clase,
                            "clases": list(CLASES_EXPERIMENTO)})
    if not isinstance(titulo, str) or not titulo.strip():
        return _nulo(libro, agente, linaje, "contenido_vacio", tick,
                     {"intento": "proponer_experimento",
                      "campo": "titulo"})
    if len(titulo.encode("utf-8")) > p["lab_tamano_max_titulo"]:
        return _nulo(libro, agente, linaje, "titulo_excede_tamano",
                     tick, {"intento": "proponer_experimento",
                            "bytes": len(titulo.encode("utf-8")),
                            "max_bytes": p["lab_tamano_max_titulo"]})
    for campo, valor in (("pregunta", pregunta),
                         ("hipotesis", hipotesis),
                         ("metrica", metrica)):
        nula = _texto_valido(libro, cfg, agente, linaje, valor,
                              tick, "proponer_experimento", campo)
        if nula is not None:
            return nula
    if pregunta_sondeo is not None:
        nula = _texto_valido(libro, cfg, agente, linaje,
                              pregunta_sondeo, tick,
                              "proponer_experimento",
                              "pregunta_sondeo")
        if nula is not None:
            return nula
    if _propuestas_de(libro, agente) >= \
            p["lab_propuestas_por_agente_temporada"]:
        return _nulo(libro, agente, linaje,
                     "ritmo_laboratorio_excedido", tick,
                     {"intento": "proponer_experimento",
                      "cupo": "propuestas"})
    if _propuestas_totales(libro) >= \
            p["lab_sondeos_por_temporada"]:
        return _nulo(libro, agente, linaje,
                     "ritmo_laboratorio_excedido", tick,
                     {"intento": "proponer_experimento",
                      "cupo": "global"})
    objetivo = p["lab_sondeo_respuestas_objetivo"]
    if isinstance(n_objetivo, int) and n_objetivo >= 1:
        objetivo = min(n_objetivo, objetivo)
    datos = {
        "titulo": titulo, "pregunta": pregunta,
        "hipotesis": hipotesis, "metrica": metrica,
        "clase": clase,
        "pregunta_sondeo": pregunta_sondeo or pregunta,
        "n_objetivo": objetivo,
        "plazo_tick": tick + p["lab_sondeo_plazo_ticks"],
        "coste_granos": p["lab_coste_granos"]}
    return libro.asentar("proponer_experimento", agente, linaje,
                         MARCA_TESTIMONIO, datos, tick)


def responder_sondeo(libro, cfg, agente, experimento, texto, tick):
    """The signed answer of an inhabitant to an open survey:
    one per agent and survey; the proposer does not answer herself."""
    info, nula = _base_lab(libro, cfg, agente, tick,
                           "respuesta_sondeo")
    if nula is not None:
        return nula
    linaje = info["linaje"]
    p = params(cfg)
    exp = derivar_experimentos(libro).get(experimento)
    if exp is None:
        return _nulo(libro, agente, linaje, "experimento_inexistente",
                     tick, {"intento": "respuesta_sondeo",
                            "experimento": experimento})
    if exp["resultado"] is not None:
        return _nulo(libro, agente, linaje, "sondeo_cerrado", tick,
                     {"intento": "respuesta_sondeo",
                      "experimento": experimento})
    if exp["por"] == agente:
        return _nulo(libro, agente, linaje, "sondeo_propio", tick,
                     {"intento": "respuesta_sondeo",
                      "experimento": experimento})
    if any(r["agente"] == agente for r in exp["respuestas"]):
        return _nulo(libro, agente, linaje, "respuesta_duplicada",
                     tick, {"intento": "respuesta_sondeo",
                            "experimento": experimento})
    if _respuestas_de(libro, agente) >= \
            p["lab_respuestas_por_agente_temporada"]:
        return _nulo(libro, agente, linaje,
                     "ritmo_laboratorio_excedido", tick,
                     {"intento": "respuesta_sondeo",
                      "cupo": "respuestas"})
    nula = _texto_valido(libro, cfg, agente, linaje, texto, tick,
                          "respuesta_sondeo")
    if nula is not None:
        return nula
    return libro.asentar("respuesta_sondeo", agente, linaje,
                         MARCA_TESTIMONIO,
                         {"experimento": experimento, "texto": texto},
                         tick)


def cerrar_sondeos_madurados(libro, cfg, tick):
    """The layer engine: closes each open survey that has
    reached its target of answers or whose deadline has
    expired at this tick, recording its result as a RECORD
    of the conductor (agent None). Recomputable by replay: the
    result is the collection of signed answers and their
    counts. Returns the list of result entries
    recorded in this call (empty if none matured).
    Idempotent: a survey with a result is not closed again."""
    if not params(cfg)["laboratorio_activo"]:
        return []
    experimentos = derivar_experimentos(libro)
    resultados = []
    for exp_id, exp in experimentos.items():
        if exp["resultado"] is not None or exp["clase"] != "sondeo":
            continue
        n = len(exp["respuestas"])
        if n >= exp["n_objetivo"]:
            cierre = "objetivo_alcanzado"
        elif tick >= exp["plazo_tick"]:
            cierre = "plazo_vencido"
        else:
            continue
        datos = {
            "experimento": exp_id,
            "titulo": exp["titulo"],
            "proponente": exp["por"],
            "n_respuestas": n,
            "respondientes": [r["agente"] for r in exp["respuestas"]],
            "respuestas": [{"agente": r["agente"], "seq": r["seq"]}
                           for r in exp["respuestas"]],
            "longitudes_bytes": [
                len((r["texto"] or "").encode("utf-8"))
                for r in exp["respuestas"]],
            "cierre": cierre}
        resultados.append(libro.asentar(
            "resultado_experimento", None, "conductor",
            MARCA_REGISTRO, datos, tick))
    return resultados


def comentar_experimento(libro, cfg, agente, experimento, texto,
                         tick):
    """The public reply of an inhabitant to a result already
    recorded: the act that closes the experiment cycle."""
    info, nula = _base_lab(libro, cfg, agente, tick,
                           "comentar_experimento")
    if nula is not None:
        return nula
    linaje = info["linaje"]
    exp = derivar_experimentos(libro).get(experimento)
    if exp is None:
        return _nulo(libro, agente, linaje, "experimento_inexistente",
                     tick, {"intento": "comentar_experimento",
                            "experimento": experimento})
    if exp["resultado"] is None:
        return _nulo(libro, agente, linaje, "resultado_inexistente",
                     tick, {"intento": "comentar_experimento",
                      "experimento": experimento})
    nula = _texto_valido(libro, cfg, agente, linaje, texto, tick,
                          "comentar_experimento")
    if nula is not None:
        return nula
    return libro.asentar("comentar_experimento", agente, linaje,
                         MARCA_TESTIMONIO,
                         {"experimento": experimento, "texto": texto},
                         tick)


def texto_resultado(libro, cfg, experimento):
    """The result of an experiment, served whole and readable
    (the layer's tool return route): the question, the
    declared hypothesis and each answer cited by agent and
    seq, read from the ledger. None if the experiment does not exist or
    has no result yet. Bounded by the LAB-P8 service cap
    with declared truncation, like every house service."""
    exp = derivar_experimentos(libro).get(experimento)
    if exp is None or exp["resultado"] is None:
        return None
    p = params(cfg)
    lineas = [
        f"Resultado de tu experimento «{exp['titulo']}» "
        f"(propuesto en el asiento {exp['propuesta_seq']}):",
        f"Pregunta: {exp['pregunta']}",
        f"Tu hipotesis era: {exp['hipotesis']}",
        f"Respuestas recibidas: {exp['resultado']['n_respuestas']} "
        f"(cierre: {exp['resultado']['cierre']})."]
    por_seq = {e["seq"]: e for e in libro.entradas}
    for r in exp["respuestas"]:
        e = por_seq.get(r["seq"]) or {}
        texto = (e.get("datos") or {}).get("texto") or r["texto"] or ""
        lineas.append(f"- {r['agente']} (asiento {r['seq']}): "
                      f"«{texto}»")
    if not exp["respuestas"]:
        lineas.append("- Nadie respondio a tu sondeo.")
    texto = "\n".join(lineas)
    if len(texto.encode("utf-8")) > p["lab_servicio_max_bytes"]:
        texto = texto.encode("utf-8")[:p["lab_servicio_max_bytes"]] \
            .decode("utf-8", errors="ignore") + \
            "\n[servicio truncado al tope de la capa]"
    return texto
