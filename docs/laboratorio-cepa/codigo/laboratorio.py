# © 2026 Guillermo Zaldívar — Proyecto Cepa Pública.
# Todos los derechos reservados.
# ============================================================
# EL LABORATORIO DE CEPA v1 — TRAMO 1: SONDEO (laboratorio,
# 2026-12-30; diseno DISENO-LABORATORIO-CEPA-v1.md en
# hidden_files/laboratorio-cepa-2026-12-30/; BORRADOR PENDIENTE
# DE REVISION DE EVE). Mandato del fundador 2026-12-30 21:13:
# «crear un laboratorio ahí de verdad tocho como el que tenemos
# en mi GPU de pruebas pero que corra en Cepa y dentro de Cepa».
#
# La institucion de las agentes para medirse a si mismas: una
# agente PROPONE un experimento con prerregistro corto (titulo,
# pregunta, hipotesis, metrica), el motor de la ciudad lo
# EJECUTA segun su clase, el conductor ASIENTA el resultado y la
# proponente lo LEE servido y puede COMENTARLO. En el tramo 1 la
# unica clase es el SONDEO: una pregunta a las demas habitantes,
# servida por fases del conductor en sus turnos de plaza; cada
# respuesta elegida se asienta firmada por la respondiente; el
# sondeo se cierra al alcanzar su objetivo de respuestas
# (LAB-P2) o al vencer su plazo (LAB-P3), y el resultado es la
# coleccion integra de respuestas con sus conteos, recomputable
# por replay desde los asientos.
#
# Disciplina de la capa:
# - Ningun acto escribe en el libro saltandose los verbos: la
#   propuesta, las respuestas y los comentarios son actos
#   firmados por su autora; el RESULTADO lo asienta el
#   conductor como REGISTRO (agente None), como la formula
#   acuna o C1 declara: es constancia, no palabra de nadie, y
#   cualquiera puede recomputarlo contando respuestas.
# - La derivacion de la capa vive AQUI (replay sobre las
#   entradas), fuera del estado del libro mayor y de su
#   hash_estado, como la recepcion queda fuera de la huella de
#   la obra (tension T5 del diseno, declarada, no escondida).
# - Coste 0 granos (LAB-P4, PROVISIONAL): lo que un sondeo
#   cuesta es tiempo de turno de las demas, y lo acotan los
#   cupos LAB-P1/LAB-P5 por agente, el cupo global LAB-P10
#   por temporada y la libertad de responder null.
# - Sin el interruptor LAB-P0 (`laboratorio_activo` en la
#   seccion "laboratorio" de la cfg, declarado en la genesis
#   del libro de laboratorio), todo acto de la capa cae en
#   acto_nulo `laboratorio_no_activo` y las fases no preguntan:
#   en los libros anteriores a esta fisica la capa no existe.
# - No existe acto de borrar, editar ni reordenar experimentos:
#   la autoprueba lo intenta por fuerza bruta de tipos de acto.
import hashlib

from libro_mayor import MARCA_REGISTRO, MARCA_TESTIMONIO

PARAMS_DEFECTO = {
    "laboratorio_activo": False,             # LAB-P0
    # LAB-P1..P10 (LABORATORIO DE CEPA v1, diseno citado en la
    # cabecera, laboratorio, 2026-12-30): cifras PROVISIONALES,
    # pendientes de fijar por el fundador o por la revision de
    # Eve, como el resto de tablas de la casa. P1/P5 son cupos
    # por agente y temporada (libro); P2 es el objetivo de
    # respuestas que cierra un sondeo; P3 su plazo en ticks;
    # P4 el coste en granos de todo acto de la capa (0, como la
    # piedra); P6/P7/P8 son los topes de la casa (titulo de la
    # piedra, tramo de la piedra, servicio de la caja).
    "lab_propuestas_por_agente_temporada": 2,    # LAB-P1 PROV.
    "lab_sondeo_respuestas_objetivo": 3,         # LAB-P2 PROV.
    "lab_sondeo_plazo_ticks": 8,                 # LAB-P3 PROV.
    "lab_coste_granos": 0,                       # LAB-P4 PROV.
    "lab_respuestas_por_agente_temporada": 6,    # LAB-P5 PROV.
    "lab_tamano_max_titulo": 256,                # LAB-P6
    "lab_tamano_max_texto": 8192,                # LAB-P7
    "lab_servicio_max_bytes": 8192,              # LAB-P8
    # LAB-P10 (anadido tras el fallo de Eve sobre el paquete
    # del tramo 1, 2026-12-30): cupo GLOBAL de propuestas por
    # libro/temporada, ademas de los cupos por agente P1/P5;
    # cifra PROVISIONAL, la propuesta que Eve fallo.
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
    """Validaciones comunes de la capa. Devuelve
    (info, entrada_nula_o_None). A diferencia de la piedra, la
    capa NO consume el cupo de creacion P5: proponer, responder
    y comentar tienen sus cupos propios (LAB-P1/P5)."""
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


# ---------- derivacion (replay sobre las entradas) ----------

def derivar_experimentos(libro):
    """Estado derivado de la capa por replay determinista sobre
    las entradas del libro (tension T5 del diseno: vive fuera
    del estado del libro mayor). Devuelve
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


# ---------- verbos ----------

def proponer_experimento(libro, cfg, agente, titulo, pregunta,
                         hipotesis, metrica, tick, clase="sondeo",
                         pregunta_sondeo=None, n_objetivo=None):
    """La propuesta de un experimento, con su prerregistro corto
    en el propio asiento. El experimento nace con identidad
    propia: experimento_id := hash de este asiento."""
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
    """La respuesta firmada de una habitante a un sondeo abierto:
    una por agente y sondeo; la proponente no se responde."""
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
    """El motor de la capa: cierra cada sondeo abierto que haya
    alcanzado su objetivo de respuestas o cuyo plazo haya
    vencido a este tick, asentando su resultado como REGISTRO
    del conductor (agente None). Recomputable por replay: el
    resultado es la coleccion de respuestas firmadas y sus
    conteos. Devuelve la lista de entradas de resultado
    asentadas en esta llamada (vacia si no maduro ninguno).
    Idempotente: un sondeo con resultado no se vuelve a cerrar."""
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
    """La respuesta publica de una habitante a un resultado ya
    asentado: el acto que cierra el ciclo del experimento."""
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
    """El resultado de un experimento, servido entero y legible
    (la vuelta de herramientas de la capa): la pregunta, la
    hipotesis declarada y cada respuesta citada por agente y
    seq, leida del libro. None si el experimento no existe o
    aun no tiene resultado. Acotado al tope de servicio LAB-P8
    con truncamiento declarado, como todo servicio de la casa."""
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
