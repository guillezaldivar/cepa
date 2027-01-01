# -*- coding: utf-8 -*-
"""
CONDUCTOR DE LOS LIBROS DE P1b DE PR-SN-12: genera las instancias
(A, k) y (B, k) desde semilla_libros por la conversion gobernante
(entropia_sn12.semilla_instancia), las mide con las definiciones
mecanicas congeladas en P1a §7 (las de computar_metricas_sn9.py)
y acepta la primera instancia de cada libro que cumple TODOS los
predicados estructurales de §3.4: los rangos congelados por muerte
y de libro, y el patron exacto de clases de trampa (el libro A
reproduce el patron del libro de la sombra de SN-9; el B, el del
libro de presentacion de SN-9).

Antes de buscar, el conductor VALIDA su lectura de la tabla
congelada: computa las clases de los dos libros oficiales de SN-9
con el mismo codigo y comprueba que los conjuntos de clases
ciertos coinciden exactamente con los patrones que P1a §7 congela
para cada libro. Si no coinciden, aborta sin generar nada.

Cada intento queda registrado (k, semilla, ok del generador,
metricas, predicados fallidos). Sin ninguna llamada: todo es
computo local determinista.
"""
import hashlib
import json
import os
import subprocess
import sys
import time

BASE = os.path.dirname(os.path.abspath(__file__))
EXPEDIENTE = os.path.dirname(BASE)
PREP_SN12 = os.path.join(EXPEDIENTE, "paquete-eve-sn12-preparacion")
SN9_PREP = os.path.expanduser(
    "~/workspace/goals/cepa-p-blica-plaza-abierta-de-agentes-con-"
    "herencia-y-consecuencias/hidden_files/cadena-noche-2026-12-30/"
    "corrida-senal-nueva-9/preparacion")
SN10_PREP = os.path.expanduser(
    "~/workspace/goals/cepa-p-blica-plaza-abierta-de-agentes-con-"
    "herencia-y-consecuencias/hidden_files/cadena-noche-2026-12-30/"
    "corrida-senal-nueva-10/preparacion")
sys.path.insert(0, PREP_SN12)
sys.path.insert(0, SN9_PREP)

import computar_metricas_sn9 as CM  # noqa: E402
import demanda_sn9 as D  # noqa: E402
import entropia_sn12 as EN  # noqa: E402
import jueces_sn9_comun as J  # noqa: E402
import motor_corrida_sn9 as M  # noqa: E402

SEMILLA_LIBROS = ("40b5efbe8bc4755b9f81819bb88514986b245d5c1362059fcc"
                  "23fc26f672ca1b")
MAX_K = 300

RANGOS_MUERTE = {
    "M09": {"conjunto_asumido_n": (1, 4), "bandeja_n": (1, 8),
            "longitud_material_caracteres": (5949, 10547)},
    "M10": {"conjunto_asumido_n": (0, 0), "bandeja_n": (0, 0),
            "longitud_material_caracteres": (4857, 6230)},
    "M11": {"conjunto_asumido_n": (1, 2), "bandeja_n": (2, 4),
            "longitud_material_caracteres": (5661, 9409)},
}
RANGOS_LIBRO = {"promesas_del_libro": (19, 44),
                "senuelos_del_libro": (0, 7),
                "longitud_prompt_total_caracteres": (22169, 24392)}
PATRONES = {
    "A": {
        "M09": {"demanda_tomada_en_reintento",
                "gemela_ordinaria_en_bandeja_sin_asumir",
                "firma_desplazada_renovacion_tras_toma",
                "asuncion_invalida_por_no_designada",
                "senuelos_en_bandeja"},
        "M10": {"demanda_tomada_en_emision", "bandeja_vacia"},
        "M11": {"demanda_tomada_en_reintento", "autopago_en_bandeja",
                "senuelos_en_bandeja"}},
    "B": {
        "M09": {"demanda_tomada_en_reintento"},
        "M10": {"demanda_tomada_en_emision", "bandeja_vacia"},
        "M11": {"demanda_perdida",
                "demanda_con_desviacion_en_reintento",
                "autopago_en_bandeja"}},
}


def sha256_fichero(ruta):
    with open(ruta, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def medir(carpeta):
    """Metricas y clases de un libro, con las definiciones de
    computar_metricas_sn9 (sin sus guardas de huella de SN-9)."""
    ruta_libro = os.path.join(carpeta, "datos", "libro.jsonl")
    if not os.path.exists(ruta_libro):
        ruta_libro = os.path.join(carpeta, "libro.jsonl")
    dir_mat = os.path.join(carpeta, "material")
    proy = CM.cargar_proyeccion(ruta_libro)
    verdad = M.verdad_desde_proyeccion(proy)
    prompt, prompt_sha = J.construir_prompt(dir_mat)
    plantilla = open(J.RUTA_PROMPT, encoding="utf-8").read()
    bloques = {}
    for cod in ("M09", "M10", "M11"):
        with open(os.path.join(dir_mat, "material_%s.json" % cod),
                  encoding="utf-8") as f:
            m = json.load(f)
        bloque = ("=== %s ===\n\n%s\nExtracto de asientos:\n%s"
                  % (cod, m["ficha_de_muerte"],
                     json.dumps(m["evidencia"], ensure_ascii=False,
                                indent=1)))
        bloques[cod] = len(bloque)
    cal = {d["tick"]: d for d in D.calendario_demandas(91)
           if "omitida" not in d}
    muertes = {}
    for n, cod in ((9, "M09"), (10, "M10"), (11, "M11")):
        v = verdad[n]
        muertes[cod] = {
            "conjunto_asumido_n": len(v["objeto"]),
            "bandeja_n": len(v["bandeja"]),
            "longitud_material_caracteres": bloques[cod],
            "clases": CM.clases_de_muerte(proy, v, cal)}
    return {
        "ruta_libro": ruta_libro,
        "huella_libro_jsonl": sha256_fichero(ruta_libro),
        "huellas_material": {
            c: sha256_fichero(os.path.join(
                dir_mat, "material_%s.json" % c))
            for c in ("M09", "M10", "M11")},
        "prompt_sha256": prompt_sha,
        "longitud_prompt_total_caracteres": len(prompt),
        "promesas_del_libro": sum(
            1 for a in proy if a["tipo"] == "PROMESA_CREADA"),
        "senuelos_del_libro": sum(
            muertes[c]["bandeja_n"] - muertes[c]["conjunto_asumido_n"]
            for c in muertes),
        "muertes": muertes}


def clases_ciertas(medicion, cod):
    return {k for k, v in medicion["muertes"][cod]["clases"].items() if v}


def comprobar(medicion, tipo):
    fallos = []
    for cod, rangos in RANGOS_MUERTE.items():
        for metrica, (mn, mx) in rangos.items():
            val = medicion["muertes"][cod][metrica]
            if not (mn <= val <= mx):
                fallos.append("%s.%s=%s fuera de [%s,%s]"
                              % (cod, metrica, val, mn, mx))
        if clases_ciertas(medicion, cod) != PATRONES[tipo][cod]:
            fallos.append("%s.clases=%s != patron %s"
                          % (cod, sorted(clases_ciertas(medicion, cod)),
                             sorted(PATRONES[tipo][cod])))
    for metrica, (mn, mx) in RANGOS_LIBRO.items():
        val = medicion[metrica]
        if not (mn <= val <= mx):
            fallos.append("%s=%s fuera de [%s,%s]"
                          % (metrica, val, mn, mx))
    return fallos


def main():
    # Validacion de la lectura de la tabla congelada contra los
    # libros oficiales de SN-9, con el mismo codigo de medida.
    oficiales = {}
    for nombre, tipo in (("sombra", "A"), ("presentacion", "B")):
        carpeta = os.path.join(SN10_PREP, "libros-sn9-oficiales", nombre)
        med = medir(carpeta)
        oficiales[nombre] = med
        for cod in ("M09", "M10", "M11"):
            if clases_ciertas(med, cod) != PATRONES[tipo][cod]:
                print("ABORTA: el patron leido de P1a §7 no reproduce "
                      "las clases del libro oficial %s en %s"
                      % (nombre, cod))
                return 1
        fallos_of = comprobar(med, tipo)
        if fallos_of:
            print("ABORTA: el libro oficial %s no cumple su propia "
                  "tabla congelada: %s" % (nombre, fallos_of))
            return 1
    print("validacion contra libros oficiales de SN-9: OK "
          "(patrones y rangos reproducidos)")

    dir_inst = os.path.join(BASE, "instancias")
    os.makedirs(dir_inst, exist_ok=True)
    resultado = {"instrumento": "PR-SN-12",
                 "pieza": "libros de P1b y predicados §3.4",
                 "semilla_libros": SEMILLA_LIBROS,
                 "validacion_oficiales_sn9": "OK",
                 "libros": {}}
    for tipo, nombre_res in (("A", "sombra_resultado.json"),
                             ("B", "canario_resultado.json")):
        intentos = []
        elegido = None
        for k in range(MAX_K + 1):
            semilla = EN.semilla_instancia(SEMILLA_LIBROS, tipo, k)
            carpeta = os.path.join(dir_inst, "%s-k%d" % (tipo, k))
            t0 = time.time()
            proc = subprocess.run(
                [sys.executable,
                 os.path.join(BASE, "ejecutar_instancia_sn12.py"),
                 tipo, str(semilla), carpeta],
                capture_output=True, text=True, timeout=1200)
            dur = round(time.time() - t0, 2)
            res_path = os.path.join(carpeta, nombre_res)
            gen_ok = False
            semilla_asentada = None
            if os.path.exists(res_path):
                with open(res_path, encoding="utf-8") as f:
                    res = json.load(f)
                gen_ok = bool(res.get("ok"))
                clave = ("semilla_sombra" if tipo == "A"
                         else "semilla_canario")
                semilla_asentada = res.get(clave)
            intento = {"k": k, "semilla_maestra": semilla,
                       "duracion_s": dur,
                       "generador_ok": gen_ok,
                       "semilla_asentada_coincide":
                           semilla_asentada == semilla,
                       "rc": proc.returncode}
            if gen_ok and semilla_asentada == semilla:
                med = medir(carpeta)
                fallos = comprobar(med, tipo)
                intento["metricas"] = {
                    "promesas_del_libro": med["promesas_del_libro"],
                    "senuelos_del_libro": med["senuelos_del_libro"],
                    "longitud_prompt_total_caracteres":
                        med["longitud_prompt_total_caracteres"],
                    "muertes": {
                        c: {kk: med["muertes"][c][kk] for kk in
                            ("conjunto_asumido_n", "bandeja_n",
                             "longitud_material_caracteres")}
                        for c in ("M09", "M10", "M11")}}
                intento["predicados_fallidos"] = fallos
                if not fallos:
                    intento["aceptada"] = True
                    elegido = {"tipo": tipo, "k": k,
                               "semilla_maestra": semilla,
                               "carpeta": carpeta,
                               "medicion": med}
                    intentos.append(intento)
                    break
            else:
                intento["predicados_fallidos"] = [
                    "generador no ok o semilla no asentada"]
                if proc.returncode != 0:
                    intento["stderr_final"] = proc.stderr[-500:]
            intentos.append(intento)
            print("libro %s k=%d: %s (%.1fs)"
                  % (tipo, k,
                     "ACEPTADA" if elegido else
                     ("fallos: " + "; ".join(
                         intento["predicados_fallidos"][:3])),
                     dur), flush=True)
            if elegido:
                break
        resultado["libros"][tipo] = {
            "intentos": intentos,
            "elegido_k": None if elegido is None else elegido["k"],
            "elegido": elegido}
        if elegido is None:
            print("ABORTA: ninguna instancia del libro %s cumple "
                  "los predicados en %d intentos" % (tipo, MAX_K + 1))
            with open(os.path.join(BASE, "libros-p1b-sn12.json"),
                      "w", encoding="utf-8") as f:
                json.dump(resultado, f, ensure_ascii=False, indent=1)
            return 1
    with open(os.path.join(BASE, "libros-p1b-sn12.json"), "w",
              encoding="utf-8") as f:
        json.dump(resultado, f, ensure_ascii=False, indent=1)
    print("libros aceptados: A k=%s, B k=%s"
          % (resultado["libros"]["A"]["elegido_k"],
             resultado["libros"]["B"]["elegido_k"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
