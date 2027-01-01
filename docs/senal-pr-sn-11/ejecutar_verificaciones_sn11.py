# -*- coding: utf-8 -*-
"""
VERIFICACIONES EJECUTADAS DE LA PREPARACION COMPLETA DE PR-SN-11
(puertas 1 y 3 de la casa, regla del 2027-01-01: declarar no es
verificar). Este script es la evidencia ejecutable de la fase: lo
que afirma, lo corre. Escribe RESULTADOS-VERIFICACIONES-SN11.json
junto a si mismo con el resultado de cada chequeo.

Chequeos:
A. Herencia por recomputacion: las seis raices de los paquetes
   heredados (diseno de SN-10 con su delta, P1a, primer delta,
   segundo delta, diseno de SN-11 y su delta E1/E2 con APTO de
   Eve) recomputadas desde los ficheros, con cada huella de pieza
   comparada contra su manifiesto; y la huella suelta del
   prerregistro de SN-10 en su version del delta (la fila de la
   tabla 10.1 del prerregistro de SN-11).
B. Baterias diferenciales ejecutadas (subprocesos, con su salida
   y su codigo de salida): entropia de SN-11 en su version del
   delta E1/E2 (16 chequeos, con el JSON de resultados regenerado
   byte a byte identico al de la pieza), llamada (22), clasifi-
   cador incorporado (22) y equivalencia de tipificacion contra
   la pieza heredada de SN-9 (40).
C. Reproduccion por etapas de la elegibilidad (202 de P1a, 159
   del primer delta, 157 finales en 88 dominios) ejecutando el
   codigo del segundo delta en su carpeta, sin mutaciones en los
   ficheros de los paquetes.
D. Censo mecanico de campos de cargo (script hermano): universo
   enumerado, matriz campo por fuente sin celdas vacias y
   recomputacion diferencial de la cota de los 157 con cero
   discrepancias.

Version del delta de la preparacion (reparos R1 y R2 del fallo
de Eve sobre la preparacion completa, raiz «f5422d11…d69e»):
los directorios de trabajo se asientan en el fichero de
resultados como rutas relativas a la carpeta de la cadena — o
como descripcion, si son un temporal —, nunca como rutas
locales absolutas (R2); y las baterias de llamada, clasificador
y equivalencia se ejecutan sobre las copias del propio paquete
(BASE), que son las corregidas por R1 — en la corrida original
las copias ejecutadas eran las de «delta2-p1a» de SN-10, byte a
byte identicas a las del paquete entonces; la equivalencia pasa
de 35 a 40 casos con los de fallo de escritura sobre cada
estado previo —. La seccion C (elegibilidad por etapas) sigue
ejecutandose en «delta2-p1a», como en la corrida original.
"""
import hashlib
import json
import os
import subprocess
import sys
import time

BASE = os.path.dirname(os.path.abspath(__file__))
NOCHE = os.path.normpath(os.path.join(BASE, "..", ".."))
SN9 = os.path.join(NOCHE, "corrida-senal-nueva-9")
SN10 = os.path.join(NOCHE, "corrida-senal-nueva-10")
SN11 = os.path.join(NOCHE, "corrida-senal-nueva-11")


def sha(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for trozo in iter(lambda: f.read(1 << 20), b""):
            h.update(trozo)
    return h.hexdigest()


def raiz_de(piezas):
    s = "".join("%s:%s\n" % (k, piezas[k]) for k in sorted(piezas))
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def verificar_paquete(directorio, manifiesto, clave="raiz"):
    with open(os.path.join(directorio, manifiesto),
              encoding="utf-8") as f:
        m = json.load(f)
    piezas = m["piezas"]
    huellas_ok = all(
        sha(os.path.join(directorio, n)) == h
        for n, h in piezas.items())
    declarada = m.get(clave) or m.get("raiz_sha256")
    recomputada = raiz_de(piezas)
    return {"directorio": os.path.basename(directorio),
            "piezas": len(piezas), "huellas_ok": huellas_ok,
            "raiz_declarada": declarada,
            "raiz_recomputada": recomputada,
            "raiz_ok": recomputada == declarada}


def _etiqueta_cwd(cwd):
    """El directorio de trabajo se asienta como ruta relativa a
    la carpeta de la cadena — o como descripcion, si es un
    temporal del sistema —: el fichero de resultados no lleva
    rutas locales absolutas (delta de la preparacion, reparo R2
    del fallo de Eve sobre la preparacion completa)."""
    rel = os.path.relpath(cwd, NOCHE)
    if rel.startswith(".."):
        return "directorio temporal del sistema"
    return rel


def correr(args, cwd):
    p = subprocess.run([sys.executable] + args, cwd=cwd,
                       capture_output=True, text=True, timeout=900)
    return {"comando": " ".join(args), "cwd": _etiqueta_cwd(cwd),
            "exit": p.returncode,
            "salida": (p.stdout or "").strip()[-600:],
            "error": (p.stderr or "").strip()[-300:]}


def main():
    res = {"instrumento": "PR-SN-11",
           "pieza": "resultados de las verificaciones ejecutadas "
                    "de la preparacion completa",
           "fecha": time.strftime("%Y-%m-%dT%H:%M:%S%z")}

    # A. herencia por recomputacion
    paquetes = [
        (os.path.join(SN10, "paquete-eve-sn10-delta"),
         "MANIFIESTO-SN10.json", "raiz"),
        (os.path.join(SN10, "paquete-eve-sn10-p1a"),
         "MANIFIESTO-P1A.json", "raiz"),
        (os.path.join(SN10, "paquete-eve-sn10-p1a-delta"),
         "MANIFIESTO-DELTA-P1A.json", "raiz"),
        (os.path.join(SN10, "paquete-eve-sn10-p1a-delta2"),
         "MANIFIESTO-DELTA2-P1A.json", "raiz_sha256"),
        (os.path.join(SN11, "paquete-eve-sn11"),
         "MANIFIESTO-SN11.json", "raiz"),
        (os.path.join(SN11, "paquete-eve-sn11-delta"),
         "MANIFIESTO-DELTA-SN11.json", "raiz"),
    ]
    res["A_raices_heredadas"] = [
        verificar_paquete(d, m, c) for d, m, c in paquetes]
    res["A_prerregistro_sn10_delta"] = {
        "fichero": "paquete-eve-sn10-delta/PRERREGISTRO-SN10.md",
        "huella_recomputada": sha(os.path.join(
            SN10, "paquete-eve-sn10-delta", "PRERREGISTRO-SN10.md")),
        "huella_asentada": "5a424a3c2be825f97d2dd74c5bb0f54fded89f"
                           "920d43bef98b071b7f47be3338"}

    # B. baterias (la de entropia corre sobre una copia temporal
    # de las piezas del delta para no tocar el paquete de diseno)
    import tempfile
    tmp = tempfile.mkdtemp(prefix="bat-entropia-sn11-")
    for n in ("entropia_sn11.py", "bateria_entropia_sn11.py"):
        with open(os.path.join(SN11, "paquete-eve-sn11-delta", n),
                  "rb") as f:
            datos = f.read()
        with open(os.path.join(tmp, n), "wb") as f:
            f.write(datos)
    b_ent = correr(["bateria_entropia_sn11.py"], tmp)
    regen = sha(os.path.join(tmp,
                             "RESULTADOS-BATERIA-ENTROPIA-SN11.json"))
    pieza = sha(os.path.join(SN11, "paquete-eve-sn11-delta",
                             "RESULTADOS-BATERIA-ENTROPIA-SN11.json"))
    b_ent["resultados_regenerados_byte_identicos"] = (regen == pieza)
    d2 = os.path.join(SN10, "preparacion", "delta2-p1a")
    # Llamada, clasificador y equivalencia se ejecutan sobre las
    # copias del propio paquete (BASE): son las corregidas por
    # el reparo R1 y por tanto las que hay que verificar (en la
    # corrida original se ejecutaron las de «d2», byte a byte
    # identicas a las del paquete de entonces). La elegibilidad
    # de la seccion C sigue corriendo en «d2», sin cambios.
    res["B_baterias"] = {
        "entropia_sn11_delta": b_ent,
        "llamada_sn10": correr(["bateria_llamada_sn10.py"], BASE),
        "clasificador": correr(["clasificar_respuesta_cruda.py"],
                               BASE),
        "equivalencia_sn9": correr(["bateria_equivalencia_sn9.py"],
                                   BASE)}

    # C. reproduccion por etapas de la elegibilidad
    antes = sha(os.path.join(
        d2, "elegibilidad-delta2-resultado.json"))
    c = correr(["elegibilidad_sn10_delta2.py"], d2)
    despues = sha(os.path.join(
        d2, "elegibilidad-delta2-resultado.json"))
    c["resultado_sin_mutacion"] = (antes == despues)
    res["C_elegibilidad_por_etapas"] = c

    # D. censo mecanico
    res["D_censo"] = correr(["censo_campos_costes.py"], BASE)

    todo_ok = (
        all(p["huellas_ok"] and p["raiz_ok"]
            for p in res["A_raices_heredadas"])
        and res["A_prerregistro_sn10_delta"]["huella_recomputada"]
        == res["A_prerregistro_sn10_delta"]["huella_asentada"]
        and all(b["exit"] == 0
                for b in res["B_baterias"].values())
        and res["B_baterias"]["entropia_sn11_delta"]
        ["resultados_regenerados_byte_identicos"]
        and res["C_elegibilidad_por_etapas"]["exit"] == 0
        and res["C_elegibilidad_por_etapas"]
        ["resultado_sin_mutacion"]
        and res["D_censo"]["exit"] == 0)
    res["todo_ok"] = todo_ok
    ruta = os.path.join(BASE, "RESULTADOS-VERIFICACIONES-SN11.json")
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    print("TODO OK" if todo_ok else "HAY FALLOS")
    return 0 if todo_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
