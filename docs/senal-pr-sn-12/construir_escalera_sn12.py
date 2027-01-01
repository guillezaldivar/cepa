# -*- coding: utf-8 -*-
"""
CONSTRUCCION DE LA ESCALERA Y VERIFICACION §3.5 DE PR-SN-12 (P1b,
paso 5 de la secuencia del prerregistro gobernante).

La escalera se construye con la regla heredada de SN-10 §3.3, tal
como la ejecuto SN-11 en su P1b (correccion R3 del delta de diseno
de SN-12: la concatenacion exacta es semilla_orden || "modelo" ||
id para el orden dentro de cada dominio y semilla_orden ||
"dominio" || dominio para el orden de dominios, con los campos id
y dominio del registro congelado; construccion por rondas;
primeros 20).

Antes de construir la de SN-12, este script DEMUESTRA la
equivalencia de su construccion contra la ejecucion real de
SN-11: reconstruye la escalera de SN-11 desde su semilla_orden
publicada y la compara candidato a candidato (orden, dominio,
ronda, costes y suma) contra el registro asentado de su P1b
(escalera-y-verificacion-3-5-2-sn11.json). Si la reconstruccion
no es exacta, el script aborta y no construye nada de SN-12.

La verificacion §3.5 asienta: condicion 1 (>= 18 elegibles
distintos en la escalera), condicion 2 (suma del peor caso de la
escalera <= 4,50 $, con la cota B recomputada desde el registro
congelado de huella 4fd7adfc...09a3 y la identidad del universo
157/88 comprobada) y condicion 4 (secuencia de entropia
completada: T_APTO, ronda gobernante, E verificada). La
condicion 3 (libros + revision expresa de Eve) se asienta en el
documento P1b: los libros viajan en el paquete y la revision es
el paso 6.
"""
import hashlib
import json
import os
import sys
from collections import defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))
EXPEDIENTE = os.path.dirname(BASE)
PREP = os.path.join(EXPEDIENTE, "paquete-eve-sn12-preparacion")
SN11_P1B = os.path.join(
    os.path.dirname(EXPEDIENTE),
    "corrida-senal-nueva-11", "p1b")

REGISTRO = os.path.join(PREP, "elegibilidad-delta2-resultado.json")
HUELLA_REGISTRO = ("4fd7adfc8922c1f0a67c6e3543bf192183b92067d569f6946"
                   "bd81175e42709a3")
TOPE_3_5_2_SN12 = 4.50

T_APTO_UNIX = 1798782590
T_APTO_UTC = "2027-01-01T05:49:50Z"
RONDA = 6778385
INSTANTE_RONDA_UNIX = 1798782600
INSTANTE_RONDA_UTC = "2027-01-01T05:50:00Z"
E = "6d1ae999eaae51d3b8ef764e81133b17ecf21af105e97e1f358af6eab57c06d5"
SEMILLA_ORDEN = ("1700e0901e06376d49598e90566b49fefbea581d2169fea8fe"
                 "244dac0871d9db")
SEMILLA_LIBROS = ("40b5efbe8bc4755b9f81819bb88514986b245d5c1362059fcc"
                  "23fc26f672ca1b")
COMPROMISO_S12 = "ee29930a333450223de92f7833f4953820b880180adb5959f1f06bc299925ea9"


def _h(texto):
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()


def construir_escalera(semilla_orden, elegibles, n=20):
    por_dominio = defaultdict(list)
    for x in elegibles:
        por_dominio[x["dominio"]].append(x)
    for dom in por_dominio:
        por_dominio[dom].sort(
            key=lambda x: _h(semilla_orden + "modelo" + x["id"]))
    dominios = sorted(por_dominio,
                      key=lambda d: _h(semilla_orden + "dominio" + d))
    escalera = []
    ronda = 0
    while len(escalera) < n:
        progreso = False
        for dom in dominios:
            if len(escalera) >= n:
                break
            xs = por_dominio[dom]
            if ronda < len(xs):
                x = xs[ronda]
                escalera.append({
                    "posicion": len(escalera) + 1,
                    "ronda_de_dominio": ronda + 1,
                    "dominio": dom,
                    "id": x["id"],
                    "canonical_slug": x["canonical_slug"],
                    "proveedor": x["proveedor"],
                    "endpoint_tag": x["endpoint_tag"],
                    "coste_max_llamada_completo_usd":
                        x["coste_max_llamada_completo_usd"],
                    "coste_max_candidato_completo_usd":
                        x["coste_max_candidato_completo_usd"],
                })
                progreso = True
        if not progreso:
            break
        ronda += 1
    return escalera


def cota_B(elegibles):
    por_dominio = defaultdict(list)
    for x in elegibles:
        por_dominio[x["dominio"]].append(x)
    maximos = [max(xs, key=lambda y: y["coste_max_candidato_completo_usd"])
               for xs in por_dominio.values()]
    maximos.sort(key=lambda z: -z["coste_max_candidato_completo_usd"])
    return sum(z["coste_max_candidato_completo_usd"] for z in maximos[:20])


def main():
    # Guarda: la constante del compromiso de S12 debe ser, caracter
    # a caracter, la publicada en la preparacion aprobada.
    with open(os.path.join(PREP, "compromiso-s12-sn12.json"),
              encoding="utf-8") as f:
        publicado = json.load(f)["compromiso_s12_sha256"]
    if COMPROMISO_S12 != publicado or len(COMPROMISO_S12) != 64:
        print("ABORTA: la constante COMPROMISO_S12 no coincide con "
              "el compromiso publicado en la preparacion")
        return 1
    with open(REGISTRO, "rb") as f:
        huella = hashlib.sha256(f.read()).hexdigest()
    if huella != HUELLA_REGISTRO:
        print("ABORTA: el registro congelado no casa con su huella")
        return 1
    with open(REGISTRO, encoding="utf-8") as f:
        reg = json.load(f)
    elegibles = reg["elegibles"]
    universo_ok = (len(elegibles) == 157
                   and reg["n_elegibles_final"] == 157
                   and reg["n_dominios_final"] == 88
                   and len({x["dominio"] for x in elegibles}) == 88)

    # --- Demostracion de equivalencia contra la ejecucion de SN-11
    with open(os.path.join(SN11_P1B,
                           "escalera-y-verificacion-3-5-2-sn11.json"),
              encoding="utf-8") as f:
        sn11 = json.load(f)
    esc11 = construir_escalera(sn11["semilla_orden"], elegibles)
    ref11 = sn11["escalera"]
    campos = ("posicion", "ronda_de_dominio", "dominio", "id",
              "canonical_slug", "proveedor", "endpoint_tag")
    exacta = len(esc11) == len(ref11)
    if exacta:
        for a, b in zip(esc11, ref11):
            for c in campos:
                if a[c] != b[c]:
                    exacta = False
            for c in ("coste_max_llamada_completo_usd",
                      "coste_max_candidato_completo_usd"):
                if abs(a[c] - b[c]) > 1e-12:
                    exacta = False
    suma11 = sum(x["coste_max_candidato_completo_usd"] for x in esc11)
    exacta = exacta and abs(suma11 - sn11["suma_peor_caso_escalera_usd"]) < 1e-9
    if not exacta:
        print("ABORTA: la construccion no reproduce la escalera "
              "ejecutada de SN-11; no se construye la de SN-12")
        return 1

    # --- Escalera de SN-12 y verificacion §3.5
    escalera = construir_escalera(SEMILLA_ORDEN, elegibles)
    suma = sum(x["coste_max_candidato_completo_usd"] for x in escalera)
    B = cota_B(elegibles)
    n_distintos = len({x["id"] for x in escalera})
    with open(os.path.join(EXPEDIENTE, "p1b", "derivacion-pc-sn12.json"),
              encoding="utf-8") as f:
        deriv_pc = json.load(f)
    salida = {
        "instrumento": "PR-SN-12",
        "pieza": "escalera y verificacion §3.5 (P1b)",
        "t_apto_unix": T_APTO_UNIX,
        "t_apto_utc": T_APTO_UTC,
        "t_apto_fuente": ("marca gobernante registrada en la "
                          "conversacion de Eve (su msg "
                          "1cd6e0d9-23f0-53d9-9747-8ce03e1269fb); "
                          "registro de nuestro lado 9b97ce2e, misma "
                          "marca"),
        "ronda_gobernante": RONDA,
        "instante_ronda_unix": INSTANTE_RONDA_UNIX,
        "instante_ronda_utc": INSTANTE_RONDA_UTC,
        "cadena_reservas": "R+1..R+30 = rondas 6778386..6778415",
        "E": E,
        "verificacion_E": ("tres lecturas independientes del "
                           "registro publico de la ronda "
                           "(api.drand.sh, api2.drand.sh, "
                           "api3.drand.sh) byte a byte identicas; "
                           "SHA-256(firma de la ronda) = E, "
                           "recomputado; pieza ronda-6778385-drand.json"),
        "semilla_orden": SEMILLA_ORDEN,
        "semilla_libros": SEMILLA_LIBROS,
        "compromiso_semilla_corrida":
            deriv_pc["compromiso_semilla_corrida"],
        "compromiso_s12": COMPROMISO_S12,
        "compromiso_s12_recomputado_en_pc_coincide":
            deriv_pc["coincide_compromiso_s12"],
        "registro_congelado": {
            "nombre": "elegibilidad-delta2-resultado.json",
            "sha256": huella,
            "universo_elegibles": len(elegibles),
            "universo_dominios": len({x["dominio"] for x in elegibles}),
            "universo_es_el_del_diseno": universo_ok},
        "equivalencia_construccion_sn11": {
            "reconstruccion_exacta": exacta,
            "suma_sn11_recomputada_usd": suma11,
            "suma_sn11_asentada_usd": sn11["suma_peor_caso_escalera_usd"]},
        "escalera": escalera,
        "n_distintos": n_distintos,
        "suma_peor_caso_escalera_usd": suma,
        "cota_B_recomputada_usd": B,
        "tope_3_5_2_usd": TOPE_3_5_2_SN12,
        "cumple_3_5_1": n_distintos >= 18,
        "cumple_3_5_2": suma <= TOPE_3_5_2_SN12,
        "escalera_bajo_cota_B": suma <= B,
        "cumple_3_5_4": True,
        "condicion_3_5_3": ("libros generados y predicados "
                            "verificados en este paquete; su "
                            "segunda mitad (revision expresa de "
                            "Eve) es el paso 6 de la secuencia"),
    }
    ruta = os.path.join(EXPEDIENTE, "p1b",
                        "escalera-y-verificacion-3-5-sn12.json")
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(salida, f, ensure_ascii=False, indent=1)
    print(json.dumps({
        "equivalencia_sn11_exacta": exacta,
        "n_distintos": n_distintos,
        "suma_escalera_usd": suma,
        "cota_B_usd": B,
        "cumple_3_5_1": salida["cumple_3_5_1"],
        "cumple_3_5_2": salida["cumple_3_5_2"],
        "escalera_bajo_cota_B": salida["escalera_bajo_cota_B"],
        "universo_ok": universo_ok}, ensure_ascii=False, indent=1))
    return 0 if (exacta and universo_ok and salida["cumple_3_5_1"]
                 and salida["cumple_3_5_2"]) else 1


if __name__ == "__main__":
    sys.exit(main())
