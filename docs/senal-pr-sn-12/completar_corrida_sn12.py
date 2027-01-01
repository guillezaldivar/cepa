# -*- coding: utf-8 -*-
"""
COMPLECIÓN DE LA CORRIDA SELLADA DE PR-SN-12 TRAS LA INCIDENCIA
DE FONTANERÍA DEL CONDUCTOR (conductor nuevo del ciclo; corre en
el PC del fundador). No toca ninguna pieza fijada ni el libro.

LA INCIDENCIA (asentada en el registro del lanzamiento,
corrida-launch.log, y en el cierre del instrumento): el motor
gobernado completó la corrida sellada (611 asientos, cadena_ok,
0 errores LLM, 1168,7 s) y el conductor asentó
corrida_resultado.json y medicion.json; la tubería se detuvo en
preparar_material_sn9.preparar, en
util_libro_sn9.hacer_anonimizador, con
«TypeError: %d format: a real number is required, not str»:
hacer_anonimizador formatea la semilla con %d (un entero, como en
toda la familia, donde el valor sellado ERA la semilla maestra
entera), pero en PR-SN-12 el valor sellado (semilla-sellada.json,
el que el cerrojo de igualdad triple contrasta) es la cadena
hexadecimal de la semilla de corrida, y la semilla maestra entera
se deriva de ella por la conversión declarada de la familia
(§4.3), la misma que el conductor aplicó para el motor y que Eve
recomputó y confirmó en su confirmación expresa del revelado:

    semilla_maestra = int(semilla_corrida[0:8], 16) = 77367986

LA REPARACIÓN (la mínima, en el conductor, no en las piezas): al
preparar el material, el anonimizador — que en toda la familia se
siembra con la semilla maestra de la corrida — recibe la semilla
maestra derivada por esa misma conversión declarada. Se
implementa envolviendo util_libro_sn9.hacer_anonimizador EN EL
PROCESO de este conductor: si la semilla localizada es la cadena
sellada, se verifica su SHA-256 contra el compromiso público y se
convierte; un entero pasa intacto. cargar_proyeccion/LibroMayor
NO se tocan: ya verificaron la cadena con el valor localizado,
como en el intento detenido. Ningún otro punto de la tubería
consume la semilla (medir y construir_puertas no la usan).

Este conductor SOLO completa lo que quedó pendiente, en el orden
gobernado: preparar el material, construir las puertas §2 y
completar la identidad (Q2) de corrida_resultado.json, conservando
intactos los campos que el conductor original ya asentó (incluida
la huella del vigilante, que se reverifica contra su registro).
GUARDA: si ya existen puertas.json o material/integridad.json, no
se hace nada (la compleción corre una sola vez). El campo
«completado_tras_incidencia» del resultado deja la incidencia y
la reparación asentadas en el propio registro de la corrida.
"""
import hashlib
import json
import os
import sys

BASE = r"C:\Users\guill\cepa-senal-nueva-12"
DESPLIEGUE = os.path.join(BASE, "corrida-sellada")
RAIZ_ESPERADA = "ba2ea0b40c9e9bce61afc5142b8455910b2a3c4943d4ddfcc952a5cb013513a1"
COMPROMISO_ESPERADO = "d4514e92b7f5aeedc671f4a3125ae529dd2205e0d4672553893b2e8110b53481"
SEMILLA_MAESTRA_ESPERADA = 77367986


def _sha256_fichero(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def _verificar_despliegue(dir_gobernado):
    ruta_man = os.path.join(dir_gobernado, "manifiesto-preparacion.json")
    if not os.path.exists(ruta_man):
        return None, "sin manifiesto-preparacion.json en el despliegue"
    with open(ruta_man, encoding="utf-8") as f:
        man = json.load(f)
    ficheros = man.get("ficheros") or {}
    if not ficheros:
        return None, "el manifiesto no lista piezas"
    for nombre, huella in ficheros.items():
        ruta = os.path.join(dir_gobernado, *nombre.split("/"))
        if not os.path.exists(ruta):
            return None, "pieza del manifiesto ausente: %s" % nombre
        if _sha256_fichero(ruta) != huella:
            return None, "la huella de %s difiere de la del manifiesto" % nombre
    raiz = hashlib.sha256("\n".join(
        "%s=%s" % (k, ficheros[k]) for k in sorted(ficheros)
    ).encode("utf-8")).hexdigest()
    if raiz != man.get("raiz") or raiz != RAIZ_ESPERADA:
        return None, "la raiz recomputada no es la gobernante de PR-SN-12"
    presentes = set()
    for fn in os.listdir(dir_gobernado):
        ruta = os.path.join(dir_gobernado, fn)
        if os.path.isfile(ruta) and fn.endswith(".py"):
            presentes.add(fn)
    dir_p = os.path.join(dir_gobernado, "piezas")
    if os.path.isdir(dir_p):
        for dirpath, _dirs, fns in os.walk(dir_p):
            for fn in fns:
                if fn.endswith(".py"):
                    rel = os.path.relpath(os.path.join(dirpath, fn),
                                          dir_gobernado)
                    presentes.add(rel.replace(os.sep, "/"))
    sobrantes = presentes - set(ficheros)
    if sobrantes:
        return None, "piezas ejecutables no listadas: %s" \
            % ", ".join(sorted(sobrantes))
    return raiz, None


def main():
    raiz, error = _verificar_despliegue(DESPLIEGUE)
    if error:
        print(json.dumps({"ok": False, "etapa": "despliegue",
                          "motivo": error}, ensure_ascii=False))
        return 3
    dir_material = os.path.join(DESPLIEGUE, "material")
    if os.path.exists(os.path.join(DESPLIEGUE, "puertas.json")) \
            or os.path.exists(os.path.join(dir_material,
                                           "integridad.json")):
        print(json.dumps({"ok": False, "etapa": "guarda",
                          "motivo": "la complecion ya corrio: existen "
                                    "puertas.json o integridad.json"},
                         ensure_ascii=False))
        return 4
    ruta_resultado = os.path.join(DESPLIEGUE, "corrida_resultado.json")
    if not os.path.exists(ruta_resultado) \
            or not os.path.exists(os.path.join(DESPLIEGUE,
                                               "medicion.json")):
        print(json.dumps({"ok": False, "etapa": "guarda",
                          "motivo": "no consta la corrida detenida "
                                    "(corrida_resultado/medicion)"},
                         ensure_ascii=False))
        return 4
    with open(ruta_resultado, encoding="utf-8") as f:
        salida = json.load(f)
    huella_vig = _sha256_fichero(os.path.join(
        DESPLIEGUE, "vigilancia-muestras.jsonl"))
    if salida.get("vigilante_sha256") != huella_vig:
        print(json.dumps({"ok": False, "etapa": "guarda",
                          "motivo": "la huella del vigilante asentada "
                                    "no recomputa"}, ensure_ascii=False))
        return 4
    if salida.get("semilla_maestra_motor") != SEMILLA_MAESTRA_ESPERADA \
            or salida.get("cadena_ok") is not True:
        print(json.dumps({"ok": False, "etapa": "guarda",
                          "motivo": "el resultado asentado no es el de "
                                    "la corrida sellada de PR-SN-12"},
                         ensure_ascii=False))
        return 4
    # Importaciones SOLO de piezas verificadas por el manifiesto.
    import importlib
    dir_piezas = os.path.join(DESPLIEGUE, "piezas")
    sys.path.insert(0, dir_piezas)
    arranque = importlib.import_module("arranque_sn9")
    arranque.fijar_piezas_verificadas(dir_piezas)
    LC = importlib.import_module("lanzar_corrida_sn9")
    mods = LC._iniciar(dir_piezas)
    error_c, info = LC.comprobar_cerrojos(DESPLIEGUE, mods)
    if error_c:
        print(json.dumps({"ok": False, "etapa": "cerrojos",
                          "motivo": error_c}, ensure_ascii=False))
        return 3
    U = mods["U"]
    # LA REPARACIÓN DECLARADA: el anonimizador se siembra con la
    # semilla maestra derivada por la conversión gobernante.
    hacer_original = U.hacer_anonimizador

    def hacer_con_conversion(semilla, agentes):
        if isinstance(semilla, str):
            if hashlib.sha256(semilla.encode("utf-8")).hexdigest() \
                    != COMPROMISO_ESPERADO:
                raise SystemExit("la semilla localizada no recomputa "
                                 "contra el compromiso publico")
            derivada = int(semilla[0:8], 16)
            if derivada != SEMILLA_MAESTRA_ESPERADA:
                raise SystemExit("la conversion no da la semilla "
                                 "maestra declarada y confirmada")
            semilla = derivada
        return hacer_original(semilla, agentes)

    U.hacer_anonimizador = hacer_con_conversion
    with open(os.path.join(dir_piezas, "terreno-sn9.json"),
              encoding="utf-8") as f:
        terreno = json.load(f)
    mods["P"].preparar(DESPLIEGUE, dir_material, terreno)
    puertas = mods["PU"].construir(DESPLIEGUE, dir_material)
    salida["puertas"] = {k: puertas[k] for k in
                         ("cadena_ok", "verificador_cero", "medicion_ok",
                          "material_ok")}
    with open(os.path.join(dir_material, "integridad.json"),
              encoding="utf-8") as f:
        integridad = json.load(f)
    salida.update({
        "manifiesto_preparacion_sha256":
            info["manifiesto_preparacion_sha256"],
        "compromiso_semilla_sha256": info["compromiso_semilla_sha256"],
        "probe_resultado_sha256": info["probe_resultado_sha256"],
        "libro_sha256": U.sha256(os.path.join(
            DESPLIEGUE, "datos", "libro.jsonl")),
        "material_sha256": {
            k: integridad["huellas"][k]
            for k in ("material_M09", "material_M10", "material_M11")},
        "integridad_sha256": U.sha256(os.path.join(
            dir_material, "integridad.json")),
        "puertas_sha256": U.sha256(os.path.join(
            DESPLIEGUE, "puertas.json")),
        "completado_tras_incidencia": {
            "incidencia": "la tuberia del conductor se detuvo en "
                          "preparar_material_sn9.preparar "
                          "(hacer_anonimizador: %d sobre la cadena "
                          "sellada) tras asentar corrida_resultado y "
                          "medicion; el libro sellado no se toco",
            "reparacion": "completar_corrida_sn12.py aplico la "
                          "conversion declarada de la familia "
                          "(int(semilla_corrida[0:8], 16) = 77367986) "
                          "en la siembra del anonimizador, envolviendo "
                          "la pieza fijada en el proceso del conductor "
                          "sin modificar byte alguno de las piezas ni "
                          "del libro",
            "conductor_sha256": _sha256_fichero(os.path.abspath(__file__))}})
    with open(ruta_resultado, "w", encoding="utf-8") as f:
        json.dump(salida, f, ensure_ascii=False, indent=1)
    print(json.dumps({"completado": True,
                      "puertas": salida["puertas"],
                      "libro_sha256": salida["libro_sha256"],
                      "puertas_sha256": salida["puertas_sha256"]},
                     ensure_ascii=False), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
