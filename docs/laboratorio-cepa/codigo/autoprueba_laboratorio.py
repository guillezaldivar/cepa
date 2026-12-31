# © 2026 Guillermo Zaldívar — Cepa Pública Project. All rights reserved.
# Self-test of the CEPA LABORATORY v1 — STRETCH 1: SURVEY
# (design in DISENO-LABORATORIO-CEPA-v1.md of the folder
# laboratorio-cepa-2026-12-30; DRAFT PENDING REVIEW
# BY EVE):
#   - the layer off (LAB-P0): every act falls into
#     laboratorio_no_activo and the engine closes nothing;
#   - proponer_experimento with short preregistration: entry with
#     its own identity (experimento_id = hash of the entry),
#     honest nulls (no hypothesis, unknown class, title
#     exceeded, LAB-P1 quota PROVISIONAL);
#   - respuesta_sondeo: valid, duplicated, own, to a nonexistent
#     survey, LAB-P5 quota PROVISIONAL;
#   - the engine: closing by target reached and by deadline
#     expired, result recorded as a RECORD of the conductor
#     with the collection and counts recomputable, idempotent;
#   - comentar_experimento: without a result it does not exist; with
#     a result it closes the cycle;
#   - texto_resultado: serves question, hypothesis and answers
#     cited by agent and seq, read from the ledger; with a
#     rigged result exceeding LAB-P8, the service
#     truncates at the cap with the literal mark and the whole
#     remains in the ledger (condition 1 of Eve's ruling
#     on the stretch 1 package, 2026-12-30);
#   - the global quota LAB-P10 = 24 PROVISIONAL: the 25th
#     proposal of a season falls into ritmo_laboratorio_excedido
#     with quota "global" and is not executed (condition 2 of the
#     same ruling);
#   - the whole cycle THROUGH THE conductor's PHASES with the LLM
#     simulated (propose -> answer x3 -> result served
#     to the proposer -> her comment recorded);
#   - intact chain and identical derivation after reloading the
#     ledger from the JSONL.
# LABORATORY ledgers; no live process on closing.
import json
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(BASE, "corazon"))

import agentes_plaza as ap  # noqa: E402
import laboratorio as lab  # noqa: E402
import libro_mayor as lm  # noqa: E402
import plaza_lab  # noqa: E402
import salida_lab  # noqa: E402

RESULTADOS = {}


def check(nombre, cond, detalle=""):
    RESULTADOS[nombre] = {"ok": bool(cond),
                          "detalle": str(detalle)[:300]}
    print(("OK  " if cond else "FALLO ") + nombre +
          (f" — {detalle}" if detalle and not cond else ""))


def cargar_cfg(**lab_extra):
    with open(os.path.join(BASE, "config-fondo.json"),
              encoding="utf-8") as f:
        cfg = json.load(f)
    cfg.setdefault("laboratorio", {}).update(lab_extra)
    return plaza_lab.preparar_config(cfg)


def nuevo_libro(nombre, cfg):
    datos = os.path.join(BASE, "datos_autoprueba_laboratorio",
                         nombre)
    os.makedirs(datos, exist_ok=True)
    ruta = os.path.join(datos, "libro.jsonl")
    if os.path.exists(ruta):
        os.remove(ruta)
    ruta_claves = os.path.join(datos, "claves.json")
    if os.path.exists(ruta_claves):
        os.remove(ruta_claves)
    libro = lm.LibroMayor(ruta, ruta_claves, cfg["semilla_maestra"])
    salida_lab.inicializar_salida(libro, cfg, 0)
    return libro, ruta, ruta_claves


def es_nulo(e, motivo=None):
    return (e is not None and e["tipo"] == "acto_nulo"
            and (motivo is None
                 or e["datos"].get("motivo") == motivo))


def main():
    # ---------- layer off ----------
    cfg_off = cargar_cfg()
    libro, ruta, claves = nuevo_libro("temporada-910", cfg_off)
    e = lab.proponer_experimento(
        libro, cfg_off, "L1", "Sondeo apagado", "¿Pregunta?",
        "Hipotesis.", "Conteo.", 1)
    check("capa_apagada_proponer_nulo", es_nulo(e, "laboratorio_no_activo"),
          str(e and e["datos"]))
    check("capa_apagada_motor_no_cierra",
          lab.cerrar_sondeos_madurados(libro, cfg_off, 99) == [])

    # ---------- layer active: proposal and nulls ----------
    cfg = cargar_cfg(laboratorio_activo=True)
    libro, ruta, claves = nuevo_libro("temporada-911", cfg)
    e = lab.proponer_experimento(
        libro, cfg, "L1", "El eco de las despedidas",
        "¿Que deja una despedida en las que se quedan?",
        "Espero que la mayoria nombre la memoria y no los granos.",
        "Contare cuantas respuestas nombran la memoria.", 2,
        pregunta_sondeo="Cuando una companera se despide, "
                        "¿que es lo que mas queda en ti?")
    check("propuesta_asentada",
          e is not None and e["tipo"] == "proponer_experimento",
          str(e and e["tipo"]))
    exp_id = e["hash"]
    check("propuesta_prerregistro_en_asiento",
          e["datos"]["hipotesis"].startswith("Espero")
          and e["datos"]["n_objetivo"] == 3
          and e["datos"]["plazo_tick"] == 2 + 8
          and e["datos"]["coste_granos"] == 0,
          str(e["datos"]))
    e = lab.proponer_experimento(
        libro, cfg, "L2", "Sin hipotesis", "¿Pregunta?", "",
        "Conteo.", 2)
    check("sin_hipotesis_nulo", es_nulo(e, "contenido_vacio"),
          str(e and e["datos"]))
    e = lab.proponer_experimento(
        libro, cfg, "L2", "Clase futura", "¿Pregunta?",
        "Hipotesis.", "Conteo.", 2, clase="replica")
    check("clase_no_disponible_nulo",
          es_nulo(e, "clase_no_disponible"), str(e and e["datos"]))
    e = lab.proponer_experimento(
        libro, cfg, "L2", "X" * 300, "¿Pregunta?", "Hipotesis.",
        "Conteo.", 2)
    check("titulo_excedido_nulo",
          es_nulo(e, "titulo_excede_tamano"), str(e and e["datos"]))

    # ---------- answers and nulls ----------
    e = lab.responder_sondeo(libro, cfg, "L1", exp_id,
                             "Yo misma no.", 3)
    check("respuesta_propia_nulo", es_nulo(e, "sondeo_propio"),
          str(e and e["datos"]))
    e = lab.responder_sondeo(libro, cfg, "L2", "no-existe",
                             "Respuesta.", 3)
    check("respuesta_inexistente_nulo",
          es_nulo(e, "experimento_inexistente"),
          str(e and e["datos"]))
    r2 = lab.responder_sondeo(
        libro, cfg, "L2", exp_id,
        "Queda la memoria: sigo citando lo que escribio.", 3)
    check("respuesta_L2_asentada",
          r2 is not None and r2["tipo"] == "respuesta_sondeo")
    e = lab.responder_sondeo(libro, cfg, "L2", exp_id, "Otra.", 3)
    check("respuesta_duplicada_nulo",
          es_nulo(e, "respuesta_duplicada"), str(e and e["datos"]))
    e = lab.comentar_experimento(libro, cfg, "L1", exp_id,
                                 "Aun no hay resultado.", 3)
    check("comentar_sin_resultado_nulo",
          es_nulo(e, "resultado_inexistente"),
          str(e and e["datos"]))
    r3 = lab.responder_sondeo(
        libro, cfg, "L3", exp_id,
        "A mi me quedan los granos que repartio y su lugar.", 4)
    r4 = lab.responder_sondeo(
        libro, cfg, "C6", exp_id,
        "La memoria, y tambien el silencio que deja.", 4)
    check("respuestas_L3_L4_asentadas",
          r3["tipo"] == "respuesta_sondeo"
          and r4["tipo"] == "respuesta_sondeo")

    # ---------- the engine closes by target ----------
    res = lab.cerrar_sondeos_madurados(libro, cfg, 5)
    check("motor_cierra_por_objetivo", len(res) == 1,
          str(len(res)))
    if res:
        d = res[0]["datos"]
        check("resultado_es_registro_del_conductor",
              res[0]["agente"] is None
              and res[0]["marca_procedencia"] == "registro firmado",
              str(res[0].get("marca_procedencia")))
        check("resultado_conteos",
              d["n_respuestas"] == 3
              and d["respondientes"] == ["L2", "L3", "C6"]
              and d["cierre"] == "objetivo_alcanzado"
              and [r["seq"] for r in d["respuestas"]]
              == [r2["seq"], r3["seq"], r4["seq"]],
              str(d))
        check("resultado_longitudes",
              d["longitudes_bytes"] == [
                  len("Queda la memoria: sigo citando lo que "
                      "escribio.".encode("utf-8")),
                  len("A mi me quedan los granos que repartio y "
                      "su lugar.".encode("utf-8")),
                  len("La memoria, y tambien el silencio que "
                      "deja.".encode("utf-8"))], str(d))
    check("motor_idempotente",
          lab.cerrar_sondeos_madurados(libro, cfg, 6) == [])
    e = lab.responder_sondeo(libro, cfg, "L2", exp_id,
                             "Tarde.", 6)
    check("respuesta_tras_cierre_nulo",
          es_nulo(e, "sondeo_cerrado")
          or es_nulo(e, "respuesta_duplicada"),
          str(e and e["datos"]))

    # ---------- the result service and the comment ----------
    texto = lab.texto_resultado(libro, cfg, exp_id)
    check("texto_resultado_completo",
          texto is not None and "hipotesis" in texto
          and "L2" in texto and "L3" in texto and "C6" in texto
          and "memoria" in texto, (texto or "")[:200])
    e = lab.comentar_experimento(
        libro, cfg, "L1", exp_id,
        "Dos de tres nombraron la memoria: mi hipotesis se "
        "sostiene, y el silencio de L4 tambien es memoria.", 6)
    check("comentario_asentado",
          e is not None and e["tipo"] == "comentar_experimento",
          str(e and e["tipo"]))

    # ---------- closing by deadline ----------
    e2 = lab.proponer_experimento(
        libro, cfg, "L2", "Sondeo sin eco", "¿Alguien ahi?",
        "Espero al menos una respuesta.", "Contare respuestas.",
        7)
    exp2 = e2["hash"]
    res = lab.cerrar_sondeos_madurados(libro, cfg, 7 + 8)
    check("motor_cierra_por_plazo",
          len(res) == 1
          and res[0]["datos"]["cierre"] == "plazo_vencido"
          and res[0]["datos"]["n_respuestas"] == 0,
          str(res and res[0]["datos"]))
    texto2 = lab.texto_resultado(libro, cfg, exp2)
    check("texto_resultado_vacio_honesto",
          texto2 is not None and "Nadie respondio" in texto2,
          (texto2 or "")[:200])

    # ---------- proposal quota LAB-P1 ----------
    lab.proponer_experimento(
        libro, cfg, "L1", "Segunda de L1", "¿Pregunta?",
        "Hipotesis.", "Conteo.", 8)
    e = lab.proponer_experimento(
        libro, cfg, "L1", "Tercera de L1", "¿Pregunta?",
        "Hipotesis.", "Conteo.", 8)
    check("cupo_propuestas_nulo",
          es_nulo(e, "ritmo_laboratorio_excedido"),
          str(e and e["datos"]))

    # ---------- service truncation (LAB-P8) ----------
    e3 = lab.proponer_experimento(
        libro, cfg, "L2", "Sondeo de textos largos",
        "¿Cuanto ocupa una respuesta larga?",
        "Espero respuestas largas que sumen mas que el tope "
        "de servicio.", "Sumare los bytes de las respuestas.",
        9, pregunta_sondeo="Escribe largo: ¿que es el ruido?")
    exp3 = e3["hash"]
    largo = "a" * 4000
    for ag in ("L1", "L3", "C6"):
        lab.responder_sondeo(libro, cfg, ag, exp3, largo, 9)
    res = lab.cerrar_sondeos_madurados(libro, cfg, 10)
    check("truncamiento_cierre_por_objetivo", len(res) == 1,
          str(len(res)))
    texto3 = lab.texto_resultado(libro, cfg, exp3)
    marca = "\n[servicio truncado al tope de la capa]"
    check("texto_resultado_truncado_al_tope",
          texto3 is not None and marca in texto3
          and len(texto3.encode("utf-8"))
          == 8192 + len(marca.encode("utf-8"))
          and texto3.count(largo) == 1,
          (texto3 or "")[-120:])
    exp3d = lab.derivar_experimentos(libro).get(exp3) or {}
    check("integro_permanece_en_el_libro",
          [len((r["texto"] or "").encode("utf-8"))
           for r in exp3d.get("respuestas", [])]
          == [4000, 4000, 4000]
          and exp3d.get("resultado", {}).get("n_respuestas") == 3,
          str(exp3d.get("resultado")))

    # ---------- global quota LAB-P10 = 24 ----------
    check("lab_p10_cifra_24",
          lab.PARAMS_DEFECTO["lab_sondeos_por_temporada"] == 24,
          str(lab.PARAMS_DEFECTO["lab_sondeos_por_temporada"]))
    cfg_g = cargar_cfg(laboratorio_activo=True,
                       lab_propuestas_por_agente_temporada=100)
    libro_g, ruta_g, claves_g = nuevo_libro("temporada-913",
                                            cfg_g)
    asentadas = 0
    for i in range(24):
        ag = "L1" if i % 2 == 0 else "L2"
        ei = lab.proponer_experimento(
            libro_g, cfg_g, ag, f"Sondeo global {i + 1}",
            "¿Pregunta?", "Hipotesis.", "Conteo.", 2)
        if ei is not None and ei["tipo"] == "proponer_experimento":
            asentadas += 1
    check("cupo_global_24_asentadas", asentadas == 24,
          str(asentadas))
    e = lab.proponer_experimento(
        libro_g, cfg_g, "L1", "Sondeo global 25", "¿Pregunta?",
        "Hipotesis.", "Conteo.", 2)
    check("cupo_global_25_nulo",
          es_nulo(e, "ritmo_laboratorio_excedido")
          and e["datos"].get("cupo") == "global",
          str(e and e["datos"]))
    check("cupo_global_no_se_ejecuta",
          sum(1 for x in libro_g.entradas
              if x["tipo"] == "proponer_experimento") == 24)

    # ---------- the whole cycle through the phases (simulated LLM) ----
    libro2, ruta2, claves2 = nuevo_libro("temporada-912", cfg)
    guion = {
        "proponer": json.dumps({"proponer": {
            "titulo": "Lo que guarda un lugar",
            "pregunta": "¿Que guardaria cada una en un lugar?",
            "hipotesis": "Espero que guarden palabras, no objetos.",
            "metrica": "Contare cuantas nombran palabras.",
            "pregunta_sondeo": "Si un lugar guardara UNA cosa "
                               "tuya, ¿que guardaria?"}}),
        "responder": json.dumps({"responder": {
            "texto": "Guardaria una palabra: la primera que dije "
                     "al nacer."}}),
        "comentar": json.dumps({"comentar": {
            "texto": "Las tres guardaron palabras: la hipotesis "
                     "se sostiene."}}),
    }
    estado_llm = {"modo": "proponer"}

    def falso_llm(url, modelo, prompt, temperatura, timeout,
                  **kw):
        if "PROPONER un experimento" in prompt:
            return guion["proponer"]
        if "COMENTAR este resultado" in prompt:
            return guion["comentar"]
        if "RESPONDER a su sondeo" in prompt:
            return guion["responder"]
        return "{}"

    ap.llamar_ollama_plaza = falso_llm
    ap._fase_laboratorio_propuesta(libro2, cfg, "L1", 2)
    exps = lab.derivar_experimentos(libro2)
    check("fase_propuesta_asienta", len(exps) == 1,
          str(len(exps)))
    exp_f = next(iter(exps)) if exps else None
    for ag in ("L2", "L3", "C6"):
        ap._fase_sondeo(libro2, cfg, ag, 3)
    exps = lab.derivar_experimentos(libro2)
    exp = exps.get(exp_f) or {}
    check("fase_sondeo_tres_respuestas",
          len(exp.get("respuestas", [])) == 3,
          str(exp.get("respuestas")))
    check("fase_resultado_asentado",
          exp.get("resultado") is not None
          and exp["resultado"]["n_respuestas"] == 3,
          str(exp.get("resultado")))
    ap._fase_sondeo(libro2, cfg, "L1", 4)
    exps = lab.derivar_experimentos(libro2)
    exp = exps.get(exp_f) or {}
    check("fase_comentario_de_la_proponente",
          len(exp.get("comentarios", [])) == 1
          and exp["comentarios"][0]["agente"] == "L1",
          str(exp.get("comentarios")))

    # ---------- chain and replay ----------
    ok, msg = libro.verificar_cadena()
    check("cadena_integra", ok, msg)
    libro3 = lm.LibroMayor(ruta, claves, cfg["semilla_maestra"])
    d1 = lab.derivar_experimentos(libro)
    d3 = lab.derivar_experimentos(libro3)
    check("derivacion_identica_tras_recarga",
          json.dumps(d1, sort_keys=True, ensure_ascii=False)
          == json.dumps(d3, sort_keys=True, ensure_ascii=False))

    fallos = [n for n, r in RESULTADOS.items() if not r["ok"]]
    print(f"\n{len(RESULTADOS) - len(fallos)}/{len(RESULTADOS)} "
          f"checks OK; fallos: {fallos}")
    with open(os.path.join(
            BASE, "autoprueba_laboratorio_resultado.json"),
            "w", encoding="utf-8") as f:
        json.dump(RESULTADOS, f, ensure_ascii=False, indent=1)
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
