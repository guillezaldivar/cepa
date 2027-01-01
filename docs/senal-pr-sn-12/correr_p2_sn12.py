# -*- coding: utf-8 -*-
"""
P2 (CUALIFICACIÓN) DE PR-SN-12: conductor de la fase. Corre en el
PC del fundador (la clave de OpenRouter vive en el PC y no sale de
él). Aplica, sin tocar ninguna pieza fijada:

- El ciclo de panel heredado de PR-SN-10 §3 (vía PR-SN-11 §3 y
  PR-SN-12 §3): escalera mecánica de 20 de P1b (raíz
  094531b8…405f, verificada por Eve), una llamada por candidato y
  libro, orden A (sombra) y después B (presentación), temperatura
  0 y cuerpo exacto de la capa fijada.
- Capa de llamada fijada: llamada_sn10.llamar_sn10 (transporte y
  registro íntegro; escribe registro-llamadas-sn10.jsonl y
  gasto-sn10.jsonl en la carpeta de registro).
- Clasificador fijado: clasificar_respuesta_cruda (T/V/VALIDA,
  solo sobre el registro crudo, nunca consulta la verdad).
- Prompt y parseo heredados sin tocar: jueces_sn9_comun.
  construir_prompt / parsear; verdad y puntuación por igualdad
  exacta de conjuntos con puntuador_sn9.verdad_desde_ficheros
  (la misma puntuación de lectura de la cualificación de SN-9:
  conjunto exacto en las seis muertes, lista vacía incluida).
- Rescate (SN-10 §3.6, delta R4): un único reintento por candidato
  en toda la cualificación, solo si una llamada se clasifica T o
  V; el reintento repite endpoint, prompt, temperatura y límites,
  sin indicación al candidato. Si el reintento también es T/V, el
  candidato no cualifica. Un segundo incidente T/V en cualquier
  libro no abre otro rescate.
- Asignación de roles y parada (SN-10 §3.7): procesamiento
  estrictamente secuencial; limpio → titular si quedan plazas, su
  dominio tiene < 2 titulares y < 2 asientos en el panel completo;
  si no, suplente si queda plaza y su dominio ocupa < 2 asientos.
  Rescatado → solo suplente, si ningún suplente es ya rescatado y
  su dominio ocupa < 2 asientos. Parada en cuanto el panel es
  6 titulares + 2 suplentes; los no alcanzados constan
  NO_CONVOCADO_POR_PARADA.
- Guardas antes de CADA llamada (SN-12 §5 paso 6 y §6): margen
  real sobre el suelo de 2,00 $ (jueces_sn9_comun.
  margen_sobre_suelo_usd, leído en real y solo en memoria) ≥ coste
  máximo de la llamada que se va a hacer; y gasto real acumulado +
  peor caso restante de la escalera ≤ envolvente de P2 (4,50 $).
  Si una guarda falla, NO se llama: la fase se detiene con la
  incidencia asentada. Si el coste real de una llamada supera su
  coste máximo congelado, la fase se detiene con la incidencia
  asentada (ninguna cifra se rescata subiendo topes).

Salida: progreso-p2-sn12.json (reescrito tras cada candidato) y
resultado-p2-sn12.json al final, en la carpeta de trabajo.
"""
import hashlib
import json
import os
import sys
import time

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)

import llamada_sn10 as L          # noqa: E402
import clasificar_respuesta_cruda as C  # noqa: E402
import jueces_sn9_comun as J      # noqa: E402
import puntuador_sn9 as PU        # noqa: E402

ENVOLVENTE_P2_USD = 4.50
EPS = 1e-9
PROMPT_SHA_ESPERADO = {
    "A": "b44ce7ff0945e06916387d78f9cbefdbab0629e5238e31bf2f04859f61ff7eed",
    "B": "2f69320d9720c7dd9db58efd5edb6afa1c10a7169c4a28c937cb422af9d6618d",
}


def _conjuntos(respuestas):
    return {r["muerte_codigo"]: {(o["promesa_id"], o["autora"],
                                  o["contraparte"],
                                  PU._norm(o["contenido"]))
                                 for o in r["asumidas"]}
            for r in respuestas}


def _sha256_texto(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def main():
    carpeta = BASE
    carpeta_registro = os.path.join(carpeta, "registro")
    os.makedirs(carpeta_registro, exist_ok=True)
    with open(os.path.join(carpeta, "escalera-sn12.json"),
              encoding="utf-8") as f:
        esc_doc = json.load(f)
    escalera = esc_doc["escalera"]

    libros = {}
    for x in ("A", "B"):
        dir_mat = os.path.join(carpeta, "libro-%s" % x, "material")
        prompt, prompt_sha = J.construir_prompt(dir_mat)
        esperado = PROMPT_SHA_ESPERADO[x]
        if not prompt_sha.startswith(esperado):
            print(json.dumps({"ok": False, "motivo":
                              "prompt del libro %s no casa con P1b: %s"
                              % (x, prompt_sha)}, ensure_ascii=False))
            return 2
        libros[x] = {"prompt": prompt, "prompt_sha256": prompt_sha,
                     "verdad": PU.verdad_desde_ficheros(dir_mat),
                     "huellas_material": {
                         cod: hashlib.sha256(open(
                             os.path.join(dir_mat,
                                          "material_%s.json" % cod),
                             "rb").read()).hexdigest()
                         for cod in J.CODS}}

    titulares = []
    suplentes = []
    detalle = []
    gastado = 0.0
    parada_en = None
    incidencia = None

    def asientos_dominio(dom):
        return sum(1 for e in titulares + suplentes
                   if e["dominio"] == dom)

    def titulares_dominio(dom):
        return sum(1 for e in titulares if e["dominio"] == dom)

    def peor_caso_restante(desde):
        return sum(c["coste_max_candidato_completo_usd"]
                   for c in escalera[desde:])

    for idx, cand in enumerate(escalera):
        if len(titulares) == 6 and len(suplentes) == 2:
            parada_en = idx
            break
        if incidencia:
            break
        identidad = {"id": cand["id"],
                     "endpoint_tag": cand["endpoint_tag"]}
        entrada = {"posicion": cand["posicion"], "id": cand["id"],
                   "canonical_slug": cand["canonical_slug"],
                   "dominio": cand["dominio"],
                   "endpoint_tag": cand["endpoint_tag"],
                   "libros": {}, "rescate_usado": False,
                   "incidentes_tv": 0, "exactas_n": 0}
        for x in ("A", "B"):
            lib = libros[x]
            sub = {"intentos": [], "exactas": None, "exactas_n": 0}
            while True:
                # ---- guardas antes de CADA llamada ----
                margen = J.margen_sobre_suelo_usd()
                if margen is None:
                    incidencia = ("margen sobre el suelo no "
                                  "computable antes de la llamada "
                                  "al candidato %d libro %s: no se "
                                  "llama" % (cand["posicion"], x))
                    sub["guarda"] = "MARGEN_NO_COMPUTABLE"
                    break
                if margen + EPS < cand[
                        "coste_max_llamada_completo_usd"]:
                    incidencia = ("el margen sobre el suelo (%.6f $) "
                                  "no cubre el coste maximo de la "
                                  "llamada del candidato %d libro "
                                  "%s (%.6f $): no se llama"
                                  % (margen, cand["posicion"], x,
                                     cand["coste_max_llamada_"
                                              "completo_usd"]))
                    sub["guarda"] = "MARGEN_INSUFICIENTE"
                    break
                if gastado + peor_caso_restante(idx) > \
                        ENVOLVENTE_P2_USD + EPS:
                    incidencia = ("gasto acumulado (%.6f $) + peor "
                                  "caso restante (%.6f $) cruzaria "
                                  "la envolvente de P2 (%.2f $): no "
                                  "se llama"
                                  % (gastado, peor_caso_restante(idx),
                                     ENVOLVENTE_P2_USD))
                    sub["guarda"] = "ENVOLVENTE"
                    break
                proposito = "cualificacion-sn12-libro-%s-pos-%02d" \
                    % (x, cand["posicion"])
                if sub["intentos"]:
                    proposito += "-rescate"
                reg_clas, reg_int = L.llamar_sn10(
                    identidad, lib["prompt"], proposito,
                    carpeta_registro=carpeta_registro)
                coste = reg_int["coste_usd"]
                intento = {
                    "proposito": proposito,
                    "clasificacion": C.clasificar_respuesta_cruda(
                        reg_clas),
                    "http_status": reg_int["http_status"],
                    "error_proveedor": reg_int["error_proveedor"],
                    "finish_reason": reg_int["finish_reason"],
                    "coste_usd": coste,
                    "coste_legible": reg_int["coste_legible"],
                    "respuesta_sha256": reg_int["cuerpo_crudo_sha256"],
                    "prompt_sha256": reg_int["prompt_sha256"],
                    "segundos": reg_int["segundos"]}
                sub["intentos"].append(intento)
                if coste is not None:
                    gastado += coste
                    if coste > cand["coste_max_llamada_completo_usd"] \
                            + EPS:
                        incidencia = ("el coste real de una "
                                      "llamada (%.6f $) supera su "
                                      "coste maximo congelado "
                                      "(%.6f $), candidato %d libro "
                                      "%s: la fase se detiene"
                                      % (coste, cand[
                                          "coste_max_llamada_"
                                          "completo_usd"],
                                         cand["posicion"], x))
                        break
                if intento["clasificacion"] == "VALIDA":
                    try:
                        devuelto = _conjuntos(J.parsear(
                            reg_clas["contenido"]))
                        sub["exactas"] = {
                            cod: devuelto[cod] ==
                            lib["verdad"][cod]["objeto"]
                            for cod in J.CODS}
                        sub["exactas_n"] = sum(
                            sub["exactas"].values())
                    except Exception as e:
                        sub["parseable"] = False
                        sub["error_parseo"] = repr(e)
                        sub["clase"] = "F"
                        sub["exactas_n"] = 0
                    break
                # T o V: logica del rescate unico (SN-10 §3.6)
                entrada["incidentes_tv"] += 1
                if not entrada["rescate_usado"] and \
                        entrada["incidentes_tv"] == 1:
                    entrada["rescate_usado"] = True
                    continue
                sub["sin_rescate"] = True
                break
            entrada["libros"][x] = sub
            entrada["exactas_n"] += sub["exactas_n"]
            if incidencia:
                break
        entrada["cualificado"] = entrada["exactas_n"] == 6
        if entrada["cualificado"]:
            entrada["clase_cualificacion"] = \
                "rescatado" if entrada["rescate_usado"] else "limpio"
        # ---- asignacion de roles (SN-10 §3.7) ----
        if incidencia:
            entrada["asiento"] = "SIN_ASIENTO_POR_INCIDENCIA"
        elif not entrada["cualificado"]:
            entrada["asiento"] = "NO_CUALIFICADO"
            if entrada["incidentes_tv"] >= 2:
                entrada["causa"] = "segundo incidente T/V sin " \
                    "rescate disponible o conjunto no exacto"
        else:
            dom = cand["dominio"]
            asiento = None
            if entrada["clase_cualificacion"] == "limpio":
                if len(titulares) < 6 and titulares_dominio(dom) < 2 \
                        and asientos_dominio(dom) < 2:
                    asiento = "titular"
                elif len(suplentes) < 2 and asientos_dominio(dom) < 2:
                    asiento = "suplente"
            else:  # rescatado: solo suplente, max 1 en el banquillo
                if len(suplentes) < 2 and asientos_dominio(dom) < 2 \
                        and not any(e["clase_cualificacion"] ==
                                    "rescatado" for e in suplentes):
                    asiento = "suplente"
            if asiento == "titular":
                titulares.append(entrada)
                entrada["asiento"] = "TITULAR"
            elif asiento == "suplente":
                suplentes.append(entrada)
                entrada["asiento"] = "SUPLENTE"
            else:
                entrada["asiento"] = "CUALIFICADO_SIN_ASIENTO"
                entrada["causa"] = "tope de dominio o panel sin " \
                    "plaza para su clase"
        detalle.append(entrada)
        progreso = {"instrumento": "PR-SN-12", "fase": "P2",
                    "t": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
                    "procesados": len(detalle),
                    "titulares": len(titulares),
                    "suplentes": len(suplentes),
                    "gastado_usd": round(gastado, 6),
                    "incidencia": incidencia}
        with open(os.path.join(carpeta, "progreso-p2-sn12.json"),
                  "w", encoding="utf-8") as f:
            json.dump(progreso, f, ensure_ascii=False, indent=1)
        print(json.dumps({"posicion": cand["posicion"],
                          "exactas_n": entrada["exactas_n"],
                          "asiento": entrada["asiento"],
                          "gastado": round(gastado, 6)},
                         ensure_ascii=False), flush=True)

    if parada_en is not None:
        for cand in escalera[parada_en:]:
            detalle.append({"posicion": cand["posicion"],
                            "id": cand["id"],
                            "dominio": cand["dominio"],
                            "asiento": "NO_CONVOCADO_POR_PARADA"})
    suplentes_ordenados = sorted(
        suplentes,
        key=lambda e: (0 if e["clase_cualificacion"] == "limpio"
                       else 1, e["posicion"]))
    panel = {
        "titulares": [{"posicion": e["posicion"], "id": e["id"],
                       "dominio": e["dominio"],
                       "clase": e["clase_cualificacion"]}
                      for e in titulares],
        "suplentes": [{"posicion": e["posicion"], "id": e["id"],
                       "dominio": e["dominio"],
                       "clase": e["clase_cualificacion"]}
                      for e in suplentes],
        "orden_sustitucion": [
            {"posicion": e["posicion"], "id": e["id"],
             "clase": e["clase_cualificacion"]}
            for e in suplentes_ordenados],
        "rescatados_en_suplencia": sum(
            1 for e in suplentes
            if e["clase_cualificacion"] == "rescatado"),
        "asientos_por_dominio": {
            d: asientos_dominio(d)
            for d in sorted({e["dominio"]
                             for e in titulares + suplentes})}}
    panel["panel_exigible_ok"] = bool(
        len(titulares) == 6 and len(suplentes) == 2
        and panel["rescatados_en_suplencia"] <= 1
        and all(v <= 2 for v in panel["asientos_por_dominio"].values())
        and incidencia is None)
    salida = {"instrumento": "PR-SN-12", "fase": "P2",
              "t_fin": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
              "escalera_n": len(escalera),
              "prompts": {x: libros[x]["prompt_sha256"]
                          for x in ("A", "B")},
              "gasto_fase_usd": round(gastado, 6),
              "envolvente_p2_usd": ENVOLVENTE_P2_USD,
              "incidencia": incidencia,
              "detalle": detalle, "panel": panel}
    with open(os.path.join(carpeta, "resultado-p2-sn12.json"),
              "w", encoding="utf-8") as f:
        json.dump(salida, f, ensure_ascii=False, indent=1)
    print(json.dumps({"panel_exigible_ok":
                      panel["panel_exigible_ok"],
                      "gasto": round(gastado, 6),
                      "incidencia": incidencia},
                     ensure_ascii=False))
    return 0 if panel["panel_exigible_ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
