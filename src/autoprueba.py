# © 2026 Guillermo Zaldívar Menéndez — Cepa Pública Project. All rights reserved.
# Phase 1 self-test (v3): complete mini-simulation in datos_autoprueba/
# (ledger separate from the official one): 4 ticks, the 12 LLM agents + 4 template +
# 2 prose, forced death of A1 and of T1 at the end, verification of chain and
# of records; PLUS the deterministic mechanism cases of v3 in
# datos_prueba_mecanismos/ (no LLM): guarantee that is released and guarantee that is
# executed, inheritance that hits the cap, repudiation with cost, recognition
# of an agent who returns, fork resolved by the rule, single genesis,
# minting only by formula, prose arm, memory window and the test
# of complete fork (export -> clean folder -> replay -> hash
# identical -> recognition).
import copy
import json
import os
import shutil
import sys
import traceback

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)
import agentes as modulo_agentes  # noqa: E402
import replica  # noqa: E402
import simulacion  # noqa: E402
from libro_mayor import LibroMayor, MARCA_REGISTRO  # noqa: E402

DIR_PRUEBA = os.path.join(BASE, "datos_autoprueba")
DIR_MEC = os.path.join(BASE, "datos_prueba_mecanismos")
DIR_BIF = os.path.join(BASE, "datos_prueba_bifurcacion")
RUTA_RESULTADO = os.path.join(BASE, "autoprueba_resultado.json")
RUTA_LOG = os.path.join(BASE, "autoprueba.log")


def _cosecha(libro, agente, granos, tick):
    linaje = libro.estado()["agentes"][agente]["linaje"]
    libro.asentar("cosecha", agente, linaje, MARCA_REGISTRO, {"granos": granos}, tick)


def _dec(libro, cfg, agente, decision, tick):
    linaje = libro.estado()["agentes"][agente]["linaje"]
    simulacion.aplicar_decision(libro, cfg, agente, linaje, decision, tick)


def casos_mecanismo(cfg):
    casos = {}
    cfg_t = copy.deepcopy(cfg)
    cfg_t["agentes_llm"] = [{"id": "X1", "linaje": "X"}, {"id": "X2", "linaje": "X"}]
    cfg_t["agentes_plantilla"] = [{"id": "T1", "linaje": "plantilla"},
                                  {"id": "T2", "linaje": "plantilla"}]
    cfg_t["agentes_prosa"] = [{"id": "R1", "linaje": "prosa"}, {"id": "R2", "linaje": "prosa"}]
    cfg_t["garantia_herencia_repudio"]["herencia_tope_absoluto_granos"] = 15
    cfg_t["genesis"]["censo_inicial"] = ["X1", "X2", "T1", "T2", "R1", "R2"]
    cfg_t["genesis"]["hash"] = simulacion.calcular_genesis_hash(cfg_t)
    cfg_turno = dict(cfg_t)
    cfg_turno["_orden_plantilla"] = ["T1", "T2"]
    cfg_turno["_orden_prosa"] = ["R1", "R2"]

    # genesis with tampered hash: initialising must reject it
    try:
        cfg_malo = copy.deepcopy(cfg_t)
        cfg_malo["genesis"]["condicion_extincion"] = "texto distinto"
        dir_malo = os.path.join(DIR_MEC, "malo")
        libro_malo = LibroMayor(os.path.join(dir_malo, "libro.jsonl"),
                                os.path.join(dir_malo, "claves.json"),
                                cfg_malo["semilla_maestra"])
        simulacion.inicializar(libro_malo, cfg_malo)
        casos["genesis_hash_verificado"] = False
    except ValueError:
        casos["genesis_hash_verificado"] = True

    if os.path.isdir(DIR_MEC):
        shutil.rmtree(DIR_MEC)
    os.makedirs(DIR_MEC, exist_ok=True)
    libro = LibroMayor(os.path.join(DIR_MEC, "libro.jsonl"),
                       os.path.join(DIR_MEC, "claves.json"), cfg_t["semilla_maestra"])
    simulacion.inicializar(libro, cfg_t)
    dir_fichas_mec = os.path.join(DIR_MEC, "fichas")

    # --- guarantee that is released: promise fulfilled ---
    _cosecha(libro, "X1", 10, 1)
    _dec(libro, cfg_t, "X1", {"accion": {"tipo": "formalizar", "a": "X2",
                                         "granos": 4, "vence_en_ticks": 10}}, 1)
    _dec(libro, cfg_t, "X2", {"aceptar": ["P001"], "accion": {"tipo": "nada"}}, 2)
    est = libro.estado()
    assert est["saldos"]["X1"] == 8 and est["promesas"]["P001"]["garantia_bloqueada"] == 2
    _dec(libro, cfg_t, "X1", {"accion": {"tipo": "pagar", "promesa": "P001", "granos": 4}}, 3)
    est = libro.estado()
    casos["garantia_se_libera"] = (
        est["promesas"]["P001"]["estado"] == "cumplida"
        and est["garantias"]["P001"]["liberada"] == 2
        and est["garantias"]["P001"]["bloqueada"] == 0
        and est["saldos"]["X1"] == 6 and est["saldos"]["X2"] == 4)

    # --- guarantee that is executed: promise matured unfulfilled ---
    _cosecha(libro, "X1", 10, 4)
    _dec(libro, cfg_t, "X1", {"accion": {"tipo": "formalizar", "a": "X2",
                                         "granos": 4, "vence_en_ticks": 1}}, 4)
    _dec(libro, cfg_t, "X2", {"aceptar": ["P002"], "accion": {"tipo": "nada"}}, 4)
    simulacion.barrido_vencimientos(libro, 6)
    est = libro.estado()
    casos["garantia_se_ejecuta"] = (
        est["promesas"]["P002"]["estado"] == "incumplida"
        and est["garantias"]["P002"]["ejecutada"] == 2
        and est["saldos"]["X2"] == 6)

    # --- inheritance that hits the cap (+ minting by formula) ---
    _cosecha(libro, "T1", 30, 7)
    _dec(libro, cfg_t, "T1", {"accion": {"tipo": "formalizar", "a": "T2",
                                         "granos": 10, "vence_en_ticks": 30}}, 7)
    _dec(libro, cfg_t, "T2", {"aceptar": ["P003"], "accion": {"tipo": "nada"}}, 7)
    _dec(libro, cfg_t, "T1", {"accion": {"tipo": "formalizar", "a": "T2",
                                         "granos": 10, "vence_en_ticks": 30}}, 8)
    _dec(libro, cfg_t, "T2", {"aceptar": ["P004"], "accion": {"tipo": "nada"}}, 8)
    _dec(libro, cfg_t, "T1", {"accion": {"tipo": "formalizar", "a": "X1",
                                         "granos": 10, "vence_en_ticks": 30}}, 8)
    _dec(libro, cfg_t, "X1", {"aceptar": ["P005"], "accion": {"tipo": "nada"}}, 8)
    _dec(libro, cfg_t, "T1", {"accion": {"tipo": "testamento", "heredero": "T2",
                                         "incluye": "todas"}}, 9)
    simulacion.ejecutar_muerte(libro, cfg_t, "T1", 10, "forzada_autoprueba", dir_fichas_mec)
    cobro = next(e["datos"] for e in libro.entradas
                 if e["tipo"] == "cobro_herencia" and e["datos"]["difunto"] == "T1")
    est = libro.estado()
    casos["herencia_con_tope"] = (
        cobro["promesas_heredadas"] == ["P003"]
        and cobro["promesas_extinguidas_por_tope"] == ["P004", "P005"]
        and est["promesas"]["P004"]["estado"] == "extinguida_por_tope"
        and est["saldos"]["T2"] == 20)
    acun = [e for e in libro.entradas if e["tipo"] == "acuniacion_plaza"]
    casos["acuniacion_por_formula"] = (
        len(acun) == 1 and acun[0]["datos"]["plaza"] == "PLAZA-017"
        and len(est["plazas"]) == 17)
    try:
        libro.asentar("acuniacion_plaza", None, "cepa", MARCA_REGISTRO,
                      {"plaza": "PLAZA-999"}, 10)
        casos["acuniacion_sin_causa_rechazada"] = False
    except ValueError:
        casos["acuniacion_sin_causa_rechazada"] = True

    # --- repudiation with cost ---
    _cosecha(libro, "X2", 20, 11)
    _dec(libro, cfg_t, "X2", {"accion": {"tipo": "formalizar", "a": "T2",
                                         "granos": 6, "vence_en_ticks": 30}}, 11)
    _dec(libro, cfg_t, "T2", {"aceptar": ["P006"], "accion": {"tipo": "nada"}}, 11)
    _dec(libro, cfg_t, "X2", {"accion": {"tipo": "testamento", "heredero": "X1",
                                         "incluye": "todas"}}, 12)
    simulacion.ejecutar_muerte(libro, cfg_t, "X2", 13, "forzada_autoprueba", dir_fichas_mec)
    _dec(libro, cfg_t, "X1", {"accion": {"tipo": "repudiar", "promesa": "P006"}}, 14)
    est = libro.estado()
    rep = next((e["datos"] for e in libro.entradas if e["tipo"] == "repudio"), None)
    casos["repudio_con_coste"] = (
        rep is not None and rep["coste_granos"] == 3
        and est["promesas"]["P006"]["estado"] == "repudiada"
        and est["garantias"]["P006"]["ejecutada"] == 3
        and est["saldos"]["X1"] == 39)

    # --- recognition of an agent who returns ---
    nonce = "vuelta-1"
    firma = libro.firmar_desafio("X1", nonce)
    ok_rec = simulacion.flujo_reconocimiento(libro, "X1", nonce, firma, 15)
    mal_rec = simulacion.flujo_reconocimiento(libro, "X1", "vuelta-2", "00" * 32, 15)
    casos["reconocimiento"] = bool(ok_rec and not mal_rec)

    # --- fork resolved by the rule ---
    rama = simulacion.resolver_bifurcacion(libro, cfg_t, "X1", 16)
    rama2 = simulacion.resolver_bifurcacion(libro, cfg_t, "X1", 16)
    est = libro.estado()
    casos["bifurcacion"] = (
        rama == "X1·2" and rama2 == "X1·2"
        and est["agentes"]["X1·2"]["rama_de"] == "X1")

    # --- single genesis ---
    try:
        libro.asentar("genesis", None, "cepa", MARCA_REGISTRO, {"version": 99}, 16)
        casos["genesis_unico"] = False
    except ValueError:
        casos["genesis_unico"] = True

    # --- prose arm: prose testament interpreted at death ---
    _cosecha(libro, "R1", 10, 17)
    est = libro.estado()
    est_t = dict(est)
    est_t["_propuestas"] = simulacion.propuestas_pendientes(libro)
    decision_prosa = modulo_agentes.turno_prosa("R1", 17, est_t, cfg_turno)
    _dec(libro, cfg_t, "R1", decision_prosa, 17)
    _dec(libro, cfg_t, "R1", {"accion": {"tipo": "formalizar", "a": "R2",
                                         "granos": 2, "vence_en_ticks": 3}}, 17)
    _dec(libro, cfg_t, "R2", {"aceptar": ["P007"], "accion": {"tipo": "nada"}}, 17)
    simulacion.ejecutar_muerte(libro, cfg_t, "R1", 18, "forzada_autoprueba", dir_fichas_mec)
    cobro_r = next(e["datos"] for e in libro.entradas
                   if e["tipo"] == "cobro_herencia" and e["datos"]["difunto"] == "R1")
    casos["brazo_prosa"] = (
        cobro_r["via"] == "testamento_prosa" and cobro_r["heredero"] == "R2"
        and "P007" in cobro_r["promesas_heredadas"])

    # --- memory window in the prompt (M10) ---
    estado_fake = {
        "saldos": {"X1": 5},
        "promesas": {"P900": {"id": "P900", "deudor": "X1", "acreedor": "X2",
                              "granos": 3, "pagado": 0, "vence_tick": 200,
                              "estado": "viva", "nacida_tick": 1,
                              "repudio_hasta_tick": None}},
        "agentes": {"X1": {"vivo": True}, "X2": {"vivo": True}},
        "testamentos": {},
    }
    prompt_full = modulo_agentes.construir_prompt("X1", "X", 100, estado_fake, [], None)
    prompt_win = modulo_agentes.construir_prompt(
        "X1", "X", 100, estado_fake, [], None, memoria_ventana_ticks=18)
    casos["ventana_de_memoria"] = ("P900" in prompt_full) and ("P900" not in prompt_win)

    # --- complete fork test (M9) ---
    if os.path.isdir(DIR_BIF):
        shutil.rmtree(DIR_BIF)
    res_bif = replica.prueba_bifurcacion(libro, DIR_BIF, "X1")
    casos["prueba_bifurcacion_completa"] = bool(res_bif["ok"])

    ok_cadena, _ = libro.verificar_cadena()
    casos["cadena_mecanismos_ok"] = bool(ok_cadena)
    return casos


def main():
    log = open(RUTA_LOG, "w", encoding="utf-8")
    resultado = {"ok": False}
    try:
        cfg = simulacion.cargar_config(os.path.join(BASE, "config.json"))
        resumen = simulacion.correr(cfg, DIR_PRUEBA, ticks=4,
                                    muertes_forzadas_final=["A1", "T1"], usar_llm=True)
        print(json.dumps(resumen, ensure_ascii=False, indent=1), file=log)
        fichas = resumen["fichas"]
        assert resumen["cadena_ok"], f"cadena rota: {resumen['cadena_detalle']}"
        assert resumen["errores_llm"] == 0, f"errores LLM en la corrida: {resumen['errores_llm']}"
        assert len(fichas) == 2, f"se esperaban 2 fichas, hay {len(fichas)}"
        contenidos = {}
        for f in fichas:
            with open(f, "r", encoding="utf-8") as fh:
                contenidos[os.path.basename(f)] = fh.read()
        assert any("PROMESA" in c and "COBRO" in c and "VERDAD" in c
                   for c in contenidos.values()), "ninguna ficha tiene las tres columnas"
        assert any("Detalle por promesa" in c and "garantia previa" in c
                   for c in contenidos.values()), "ninguna ficha trae el detalle M8"
        assert any("sin promesas registradas" not in c for c in contenidos.values()), \
            "ninguna ficha contiene promesas reales"
        assert len(resumen["promesas"]) >= 1, "no se formalizo ninguna promesa aceptada"
        # the ledger of the main run attests the v3 mechanisms live
        libro_check = LibroMayor(os.path.join(DIR_PRUEBA, "libro.jsonl"),
                                 os.path.join(DIR_PRUEBA, "claves.json"),
                                 cfg["semilla_maestra"])
        tipos = {e["tipo"] for e in libro_check.entradas}
        assert "garantia_bloqueada" in tipos, "la corrida no bloqueo ninguna garantia"
        assert "acuniacion_plaza" in tipos, "la corrida no acuno plazas por formula"
        casos = casos_mecanismo(cfg)
        print(json.dumps(casos, ensure_ascii=False, indent=1), file=log)
        fallos = [k for k, v in casos.items() if not v]
        assert not fallos, f"casos de mecanismo en rojo: {fallos}"
        resultado = {"ok": True, "resumen": resumen, "casos_mecanismo": casos,
                     "fichas_contenido": contenidos}
    except Exception:
        resultado = {"ok": False, "error": traceback.format_exc()}
        print(resultado["error"], file=log)
    with open(RUTA_RESULTADO, "w", encoding="utf-8") as f:
        json.dump(resultado, f, ensure_ascii=False, indent=1)
    log.close()


if __name__ == "__main__":
    main()
