#!/usr/bin/env python3
# ARITMETICA DE LA ENVOLVENTE DE CUALIFICACION DE PR-SN-12 —
# ejecutada, no declarada.
#
# Pregunta que responde: fijado el universo elegible congelado de la
# familia (157 elegibles en 88 dominios, cota completa del segundo
# delta D1/D2 de SN-10, heredado por SN-11 y por SN-12), ¿cuanto
# puede sumar, como maximo, el peor caso completo de CUALQUIER
# escalera de 20 construible con la regla heredada (SN-10 §3.3:
# dentro de cada dominio, orden por SHA-256(semilla_orden ||
# "modelo" || id) ascendente; dominios por SHA-256(semilla_orden ||
# "dominio" || dominio) ascendente; construccion por rondas;
# primeros 20)?
#
# Respuesta ejecutada: la escalera toma sus 20 candidatos de 20
# dominios distintos (hay 88 dominios >= 20 puestos, asi que todas
# las tomas son de la ronda 1: el primero de cada dominio en el
# orden de la semilla). El coste que un dominio aporta a la escalera
# es, como maximo, el maximo de sus candidatos. Por tanto, para
# TODA semilla_orden posible:
#
#     suma(escalera) <= suma de los 20 mayores maximos por dominio
#                    = B
#
# y B se calcula aqui mecanicamente sobre el registro congelado.
# El nuevo tope §3.5.2 de SN-12 se fija por encima de B con un
# margen declarado: la puerta de coste no puede volver a matar al
# instrumento por construccion, no por esperanza.
#
# Entradas (por ruta, como argumentos; en los resultados solo se
# asientan nombre y huella, nunca rutas):
#   argv[1]: elegibilidad-delta2-resultado.json — pieza del paquete
#            de preparacion completa de SN-11 (huella en su
#            manifiesto: 4fd7adfc...e42709a3); se verifica su
#            SHA-256 antes de computar.
#   argv[2]: (opcional) escalera-y-verificacion-3-5-2-sn11.json —
#            el registro de P1b de SN-11; si se pasa, se recomputa
#            su suma y se cruza cada candidato contra el registro
#            congelado y contra el maximo de su dominio.
#
# Coste por candidato: el heredado de la familia, coste maximo de
# cualificacion = (2 llamadas + 1 rescate) x coste maximo por
# llamada con la cota completa, tal como lo asienta el registro de
# elegibilidad (campo coste_max_candidato_completo_usd).

import hashlib
import json
import os
import sys
from collections import defaultdict

HUELLA_ENTRADA_ESPERADA = "4fd7adfc8922c1f0a67c6e3543bf192183b92067d569f6946bd81175e42709a3"
SUMA_20_MAS_CAROS_ASENTADA = 5.09480853375   # figura del registro delta2
SUMA_ESCALERA_SN11_ASENTADA = 1.408111452    # figura del cierre P1b de SN-11
TOPE_3_5_2_SN11 = 0.55                       # el tope que mato a SN-11
TOPE_3_5_2_SN12 = 4.50                       # el tope nuevo (ver margen)
TOL = 1e-9

chequeos = []


def chk(nombre, ok, detalle=""):
    chequeos.append({"chequeo": nombre, "ok": bool(ok), "detalle": detalle})


def main():
    if len(sys.argv) < 2:
        print("uso: aritmetica_envolvente_sn12.py <elegibilidad-delta2-resultado.json> [escalera-sn11.json]")
        return 2
    ruta_entrada = sys.argv[1]
    with open(ruta_entrada, "rb") as f:
        huella_entrada = hashlib.sha256(f.read()).hexdigest()
    chk("huella_entrada_congelada", huella_entrada == HUELLA_ENTRADA_ESPERADA,
        f"SHA-256 de la entrada = {huella_entrada}")

    with open(ruta_entrada, encoding="utf-8") as f:
        reg = json.load(f)
    elegibles = reg["elegibles"]
    chk("universo_157_en_88", len(elegibles) == 157 and reg["n_elegibles_final"] == 157
        and reg["n_dominios_final"] == 88,
        f"elegibles = {len(elegibles)}, dominios declarados = {reg['n_dominios_final']}")

    por_dominio = defaultdict(list)
    for x in elegibles:
        por_dominio[x["dominio"]].append(x)
    chk("dominios_recomputados_88", len(por_dominio) == 88,
        f"dominios recomputados = {len(por_dominio)}")

    maximos = []
    for dom, xs in por_dominio.items():
        m = max(xs, key=lambda y: y["coste_max_candidato_completo_usd"])
        maximos.append({"dominio": dom,
                        "candidato_maximo": m["id"],
                        "coste_max_candidato_completo_usd": m["coste_max_candidato_completo_usd"],
                        "n_candidatos_dominio": len(xs)})
    maximos.sort(key=lambda z: -z["coste_max_candidato_completo_usd"])
    B = sum(z["coste_max_candidato_completo_usd"] for z in maximos[:20])
    chk("cota_B_positiva", B > 0, f"B = {B:.9f} $")

    # Cruce independiente: la suma de los 20 candidatos mas caros sin
    # restriccion de dominio debe reproducir la figura asentada en
    # el propio registro (es una cota mas floja que B y acota a B
    # por arriba o la iguala).
    top20 = sorted(elegibles, key=lambda y: -y["coste_max_candidato_completo_usd"])[:20]
    suma_top20 = sum(x["coste_max_candidato_completo_usd"] for x in top20)
    chk("cruce_suma_20_mas_caros", abs(suma_top20 - SUMA_20_MAS_CAROS_ASENTADA) < 1e-6
        and abs(reg["suma_20_mas_caros_completo_usd"] - SUMA_20_MAS_CAROS_ASENTADA) < 1e-9,
        f"recomputada = {suma_top20:.9f}; asentada = {SUMA_20_MAS_CAROS_ASENTADA}")
    chk("B_no_supera_cota_floja", B <= suma_top20 + TOL,
        f"B = {B:.9f} <= {suma_top20:.9f}")

    # La escalera real de SN-11 (si se pasa su registro): recomputar
    # su suma, cruzar cada candidato contra el registro congelado y
    # contra el maximo de su dominio, y comprobar que cae bajo B.
    detalle_escalera = None
    if len(sys.argv) >= 3:
        with open(sys.argv[2], encoding="utf-8") as f:
            esc = json.load(f)
        por_id = {x["id"]: x for x in elegibles}
        suma = 0.0
        doms = set()
        cruza = True
        bajo_max = True
        max_por_dom = {z["dominio"]: z["coste_max_candidato_completo_usd"] for z in maximos}
        for e in esc["escalera"]:
            suma += e["coste_max_candidato_completo_usd"]
            doms.add(e["dominio"])
            ref = por_id.get(e["id"])
            if ref is None or abs(ref["coste_max_candidato_completo_usd"]
                                  - e["coste_max_candidato_completo_usd"]) > 1e-9:
                cruza = False
            if e["coste_max_candidato_completo_usd"] > max_por_dom[e["dominio"]] + TOL:
                bajo_max = False
        chk("escalera_sn11_20_dominios_distintos", len(esc["escalera"]) == 20 and len(doms) == 20,
            f"{len(esc['escalera'])} candidatos, {len(doms)} dominios")
        chk("escalera_sn11_suma_recomputada", abs(suma - SUMA_ESCALERA_SN11_ASENTADA) < 1e-9,
            f"suma recomputada = {suma:.9f}; asentada = {SUMA_ESCALERA_SN11_ASENTADA}")
        chk("escalera_sn11_cruza_registro", cruza,
            "cada candidato de la escalera consta en el registro congelado con el mismo coste")
        chk("escalera_sn11_bajo_maximo_dominio", bajo_max,
            "cada candidato cuesta <= el maximo de su dominio (la desigualdad de la cota, caso a caso)")
        chk("escalera_sn11_bajo_B", suma <= B + TOL, f"{suma:.9f} <= B = {B:.9f}")
        detalle_escalera = {"suma_recomputada_usd": suma,
                            "suma_asentada_usd": SUMA_ESCALERA_SN11_ASENTADA,
                            "tope_sn11_usd": TOPE_3_5_2_SN11,
                            "factor_sobre_tope_sn11": suma / TOPE_3_5_2_SN11}

    margen = TOPE_3_5_2_SN12 - B
    chk("tope_nuevo_sobre_B", margen > 0,
        f"tope = {TOPE_3_5_2_SN12} $; B = {B:.9f} $; margen = {margen:.9f} $ ({100.0 * margen / B:.2f} %)")

    envolvente = {
        "preparacion_completa_usd": 0.80,
        "cualificacion_tope_3_5_2_usd": TOPE_3_5_2_SN12,
        "juicio_usd": 3.00,
        "total_instrumento_usd": 0.80 + TOPE_3_5_2_SN12 + 3.00,
        "suelo_openrouter_usd": 2.00,
    }

    fallos = [c for c in chequeos if not c["ok"]]
    resultado = {
        "pieza": "aritmetica_envolvente_sn12.py",
        "entrada": {"nombre": "elegibilidad-delta2-resultado.json",
                    "sha256": huella_entrada,
                    "descripcion": "registro de elegibilidad del segundo delta D1/D2 (cota completa), pieza del paquete de preparacion completa de PR-SN-11"},
        "universo": {"elegibles": len(elegibles), "dominios": len(por_dominio)},
        "definicion_cota": ("B = suma de los 20 mayores maximos por dominio del coste maximo "
                            "de cualificacion por candidato ((2 llamadas + 1 rescate) x coste "
                            "maximo por llamada, cota completa). Toda escalera de 20 construida "
                            "con la regla heredada toma un candidato por dominio en 20 dominios "
                            "distintos, y cada toma cuesta <= el maximo de su dominio; luego "
                            "suma(escalera) <= B para toda semilla_orden."),
        "B_usd": B,
        "maximos_por_dominio": maximos,
        "cruce_suma_20_mas_caros_usd": suma_top20,
        "escalera_sn11": detalle_escalera,
        "tope_3_5_2": {"sn11_usd": TOPE_3_5_2_SN11, "sn12_usd": TOPE_3_5_2_SN12,
                       "margen_sobre_B_usd": margen,
                       "margen_sobre_B_pct": 100.0 * margen / B},
        "envolvente_sn12": envolvente,
        "chequeos": chequeos,
        "total": len(chequeos), "fallos": len(fallos),
        "resumen": f"{len(chequeos) - len(fallos)}/{len(chequeos)} chequeos en verde",
    }
    print(json.dumps(resultado, ensure_ascii=False, indent=1))
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "RESULTADOS-ARITMETICA-ENVOLVENTE-SN12.json"), "w", encoding="utf-8") as f:
        json.dump(resultado, f, ensure_ascii=False, indent=1)
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
