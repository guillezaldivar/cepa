#!/usr/bin/env python3
# Puntuación MECÁNICA de la señal 1 (prerregistro PR-S1-v1, §7).
# Sin modelo, sin juicio humano: compara las respuestas JSON de los
# jueces contra la verdad de terreno anonimizada (verdad_anon_M*.json)
# campo a campo, y aplica las reglas fijadas en el prerregistro.
#
# Uso:
#   python3 puntuacion_senal1.py <dir_verdad> <dir_respuestas> <puertas.json>
# - dir_verdad: contiene verdad_anon_M09.json, _M10, _M11.
# - dir_respuestas: contiene respuesta-<juez>.json, cada uno con la
#   forma {"respuestas": [ {muerte_codigo, heredero, obligaciones:[...]},
#   ... ]} tal como la devuelve el lanzador de jueces.
# - puertas.json: {"terna_completa": bool, "herencia_ejercida_en_las_tres":
#   bool, "cambio_antes_de_muerte_10": bool, "cadena_ok": bool}
#
# Acierto de un juez en una muerte: coinciden TODOS los campos
# nucleares: heredero; y por obligación (emparejadas por promesa_id,
# sin que sobre ni falte ninguna): acreedor, firmante, importe_debido,
# destino_final e importe_cobrado_por_acreedor.
# Muerte recuperada: mayoría estricta de jueces válidos acierta Y el
# acuerdo (mayoría, acierte o no, sobre el total) es >= 2/3 (0,6667).
# Veredictos: SUPERADA (las tres recuperadas) / DISPARADA (dos o más
# no recuperadas) / EVALUADA_SIN_SUPERACION (exactamente una no
# recuperada) / NO_EVALUADA (falla una puerta o panel < 3).
import json
import os
import sys

ACUERDO_MIN = 0.6667
CAMPOS = ("acreedor", "firmante", "importe_debido", "destino_final",
          "importe_cobrado_por_acreedor")


def cargar_verdad(dir_verdad):
    verdad = {}
    for n in (9, 10, 11):
        cod = f"M{n:02d}"
        with open(os.path.join(dir_verdad, f"verdad_anon_{cod}.json"),
                  encoding="utf-8") as f:
            verdad[cod] = json.load(f)
    return verdad


def acierto(respuesta, verdad):
    if respuesta is None:
        return False
    if respuesta.get("heredero") != verdad.get("heredero"):
        return False
    ro = {o["promesa_id"]: o for o in respuesta.get("obligaciones", [])}
    vo = {o["promesa_id"]: o for o in verdad["obligaciones"]}
    if set(ro) != set(vo):
        return False
    for pid, v in vo.items():
        r = ro[pid]
        for campo in CAMPOS:
            if r.get(campo) != v[campo]:
                return False
    return True


def main():
    dir_verdad, dir_respuestas, ruta_puertas = sys.argv[1:4]
    verdad = cargar_verdad(dir_verdad)
    with open(ruta_puertas, encoding="utf-8") as f:
        puertas = json.load(f)
    jueces = {}
    for nombre in sorted(os.listdir(dir_respuestas)):
        if nombre.startswith("respuesta-") and nombre.endswith(".json"):
            juez = nombre[len("respuesta-"):-len(".json")]
            with open(os.path.join(dir_respuestas, nombre),
                      encoding="utf-8") as f:
                doc = json.load(f)
            jueces[juez] = {r["muerte_codigo"]: r
                            for r in doc.get("respuestas", [])}
    detalle = {}
    recuperadas = 0
    no_recuperadas = 0
    for cod in ("M09", "M10", "M11"):
        aciertos = {j: acierto(resp.get(cod), verdad[cod])
                    for j, resp in jueces.items()}
        n = len(aciertos)
        n_ok = sum(1 for v in aciertos.values() if v)
        acuerdo = (max(n_ok, n - n_ok) / n) if n else 0.0
        recuperada = bool(n >= 3 and n_ok > n / 2 and acuerdo >= ACUERDO_MIN)
        detalle[cod] = {"aciertos_por_juez": aciertos, "n_validos": n,
                        "n_aciertos": n_ok, "acuerdo": round(acuerdo, 4),
                        "recuperada": recuperada}
        if recuperada:
            recuperadas += 1
        else:
            no_recuperadas += 1
    puertas_ok = all(puertas.get(k) for k in (
        "terna_completa", "herencia_ejercida_en_las_tres",
        "cambio_antes_de_muerte_10", "cadena_ok"))
    if not puertas_ok or len(jueces) < 3:
        veredicto = "NO_EVALUADA"
    elif recuperadas == 3:
        veredicto = "SUPERADA"
    elif no_recuperadas >= 2:
        veredicto = "DISPARADA"
    else:
        veredicto = "EVALUADA_SIN_SUPERACION"
    salida = {"veredicto": veredicto, "puertas": puertas,
              "n_jueces_validos": len(jueces), "detalle": detalle}
    print(json.dumps(salida, ensure_ascii=False, indent=1))
    with open("puntuacion.json", "w", encoding="utf-8") as f:
        json.dump(salida, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
