# -*- coding: utf-8 -*-
"""
CONDUCTOR DE LA CORRIDA SELLADA DE PR-SN-12 (conductor nuevo del
ciclo, patrón de correr_p2_sn12.py): corre en el PC del fundador.
No toca ninguna pieza fijada:

- Verifica el despliegue gobernado sobre bytes (bootstrap de solo
  biblioteca estándar, espejo del de los lanzadores gobernados):
  manifiesto-preparacion.json recomputado pieza a pieza, raíz
  reconstruida = ba2ea0b40c9e9bce61afc5142b8455910b2a3c4943d4ddfcc952a5cb013513a1,
  sin piezas ejecutables de más, y confirmacion-eve.json (canal
  externo) contrastada contra esa raíz. Sin esto no se importa
  ninguna pieza gobernada.
- Deja en el despliegue las dos piezas de canal externo que los
  cerrojos heredados exigen y que solo pueden existir tras la
  confirmación expresa de Eve del revelado:
  * semilla-sellada.json — el valor de la semilla de corrida,
    leído en el propio PC de REVELADO-DERIVACION-SN12.json (el
    valor no sale del PC); su SHA-256 recomputado debe ser el
    compromiso público d4514e92…3481 (el del paquete y el de la
    confirmación).
  * confirmacion-revelado.json — la confirmación expresa de Eve
    del revelado (informe cepa-sn12-revelado-confirmacion-eve.md,
    SHA-256 d21445cf313e38991126430cf74cc786a9ba5fe8010a87c8e64cb8cf8f2a634d),
    atando raíz, compromiso y huella del resultado del probe.
  Ambas se escriben solo si faltan; si existen, se verifica su
  contenido y no se reescriben.
- Aplica los cerrojos heredados importando la pieza fijada
  lanzar_corrida_sn9 (comprobar_cerrojos) desde el directorio de
  piezas verificado, y corre la tubería gobernada entera
  (vigilante, motor, medición, material, puertas) replicando el
  main() del lanzador gobernado, con UNA adaptación de fontanería
  declarada antes de la confirmación de Eve y confirmada por ella
  (REVELADO-SN12 §3 y su informe de confirmación): la semilla
  maestra del motor se deriva de la semilla de corrida por la
  conversión de la familia (§4.3 del prerregistro):

      semilla_maestra_motor = int(semilla_corrida[0:8], 16)
                            = int("049c8ab2", 16) = 77367986

  El lanzador gobernado heredado pasaría al motor el valor sellado
  tal cual (la cadena hexadecimal de la semilla de corrida, que es
  lo que el cerrojo de igualdad triple contrasta en
  semilla-sellada.json); el motor exige un entero (su semilla de
  Ollama por turno es semilla_maestra*100000 + tick*100 + índice,
  y su rng se siembra con ella). La conversión es la declarada;
  ninguna otra cosa cambia.

GUARDA ANTI-DUPLICADO: si ya existe corrida_resultado.json o la
carpeta datos/ en el despliegue, no se corre nada: una sola
corrida sellada, jamás dos.

Modos:
  --verificar : verifica despliegue y, si las piezas de canal ya
                están, los cerrojos; no escribe nada ni corre.
  --preparar  : escribe las piezas de canal si faltan y aplica
                los cerrojos; no corre.
  --correr    : prepara, aplica los cerrojos y corre la tubería.

Salidas (en el despliegue, con la forma del lanzador gobernado):
corrida_resultado.json (con la identidad completa de la corrida,
Q2, más los campos de la conversión declarada), medicion.json,
puertas.json, material/, datos/, fichas/,
vigilancia-muestras.jsonl.
"""
import hashlib
import json
import os
import sys
import threading
import time

BASE = r"C:\Users\guill\cepa-senal-nueva-12"
DESPLIEGUE = os.path.join(BASE, "corrida-sellada")
DERIVACION = os.path.join(BASE, "REVELADO-DERIVACION-SN12.json")
RAIZ_ESPERADA = "ba2ea0b40c9e9bce61afc5142b8455910b2a3c4943d4ddfcc952a5cb013513a1"
COMPROMISO_ESPERADO = "d4514e92b7f5aeedc671f4a3125ae529dd2205e0d4672553893b2e8110b53481"
SEMILLA_MAESTRA_ESPERADA = 77367986
INFORME_REVELADO_EVE_SHA256 = "d21445cf313e38991126430cf74cc786a9ba5fe8010a87c8e64cb8cf8f2a634d"
RAIZ_PAQUETE_REVELADO = "fc112a1723cc2c0fb097933031167101c51f641ca6f08471fd1e0ae8cbf6469b"
MSG_EVE_REVELADO_NUESTRO_REGISTRO = "fa42e026-bfaa-59b7-b86a-a40c8a76f8f0"


def _sha256_fichero(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def _verificar_despliegue(dir_gobernado):
    """Bootstrap (espejo del de los lanzadores gobernados, solo
    biblioteca estándar): devuelve (raiz, error)."""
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
    if raiz != man.get("raiz"):
        return None, "la raiz reconstruida no coincide con la del manifiesto"
    if raiz != RAIZ_ESPERADA:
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
        return None, "piezas ejecutables no listadas en el manifiesto: %s" \
            % ", ".join(sorted(sobrantes))
    ruta_conf = os.path.join(dir_gobernado, "confirmacion-eve.json")
    if not os.path.exists(ruta_conf):
        return None, "sin confirmacion-eve.json en el despliegue"
    with open(ruta_conf, encoding="utf-8") as f:
        conf = json.load(f)
    if conf.get("confirmado") is not True:
        return None, "la confirmacion del panel no consta como confirmada"
    if conf.get("manifiesto_preparacion_sha256") != raiz:
        return None, "la raiz de la confirmacion del panel no coincide " \
                     "con la raiz recomputada"
    if conf.get("compromiso_semilla_sha256") != COMPROMISO_ESPERADO:
        return None, "el compromiso de la confirmacion del panel no es " \
                     "el compromiso publico de la semilla de corrida"
    return raiz, None


def _leer_semilla_corrida():
    """La semilla de corrida se lee SOLO en el PC, de la derivación
    asentada tras el revelado. Devuelve (valor_hex, maestra_int)."""
    with open(DERIVACION, encoding="utf-8") as f:
        der = json.load(f)
    valor = der["semilla_corrida"]
    if hashlib.sha256(valor.encode("utf-8")).hexdigest() != COMPROMISO_ESPERADO:
        raise SystemExit("la semilla de corrida de la derivacion no "
                         "recomputa contra el compromiso publico")
    maestra = int(valor[0:8], 16)
    if maestra != SEMILLA_MAESTRA_ESPERADA:
        raise SystemExit("la conversion de la semilla maestra no da el "
                         "valor declarado y confirmado (77367986)")
    if der.get("semilla_maestra_motor") != SEMILLA_MAESTRA_ESPERADA:
        raise SystemExit("la derivacion asentada no trae la semilla "
                         "maestra declarada")
    return valor, maestra


def _preparar_canal(raiz, escribir):
    """semilla-sellada.json y confirmacion-revelado.json del
    despliegue. Con escribir=False solo verifica (y devuelve la
    lista de piezas ausentes). Devuelve (error, ausentes)."""
    ruta_sem = os.path.join(DESPLIEGUE, "semilla-sellada.json")
    ruta_rev = os.path.join(DESPLIEGUE, "confirmacion-revelado.json")
    ausentes = [n for n, r in (("semilla-sellada.json", ruta_sem),
                               ("confirmacion-revelado.json", ruta_rev))
                if not os.path.exists(r)]
    if ausentes and not escribir:
        return None, ausentes
    valor, _maestra = _leer_semilla_corrida()
    huella_probe = _sha256_fichero(os.path.join(DESPLIEGUE,
                                                "resultado-probe.json"))
    if not os.path.exists(ruta_sem):
        doc = {"instrumento": "PR-SN-12",
               "semilla": valor,
               "compromiso_sha256": COMPROMISO_ESPERADO,
               "nota": "valor de la semilla de corrida de PR-SN-12, "
                       "derivado en el PC tras el revelado de S12 "
                       "(orden del seccion 4.5) y confirmado "
                       "expresamente por Eve; vive solo en el PC"}
        with open(ruta_sem, "w", encoding="utf-8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=1)
    if not os.path.exists(ruta_rev):
        doc = {"confirmado": True,
               "instrumento": "PR-SN-12",
               "manifiesto_preparacion_sha256": raiz,
               "compromiso_semilla_sha256": COMPROMISO_ESPERADO,
               "probe_resultado_sha256": huella_probe,
               "paso": "confirmacion expresa del revelado de S12 "
                       "(seccion 4.5 gobernante): recomputados por "
                       "Eve el compromiso de S12 y el de la semilla "
                       "de corrida, y la conversion declarada de la "
                       "semilla maestra del motor (77367986)",
               "mensaje_eve": MSG_EVE_REVELADO_NUESTRO_REGISTRO +
                       " (registro de nuestro lado; la marca "
                       "gobernante es la de su conversacion)",
               "informe_eve_sha256": INFORME_REVELADO_EVE_SHA256,
               "paquete_revelado_raiz": RAIZ_PAQUETE_REVELADO}
        with open(ruta_rev, "w", encoding="utf-8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=1)
    # verificación de contenido (recién escritas o preexistentes)
    with open(ruta_sem, encoding="utf-8") as f:
        sem = json.load(f)
    if hashlib.sha256(str(sem.get("semilla")).encode("utf-8")).hexdigest() \
            != COMPROMISO_ESPERADO:
        return "semilla-sellada.json no recomputa contra el compromiso", []
    with open(ruta_rev, encoding="utf-8") as f:
        rev = json.load(f)
    if rev.get("confirmado") is not True \
            or rev.get("manifiesto_preparacion_sha256") != raiz \
            or rev.get("compromiso_semilla_sha256") != COMPROMISO_ESPERADO \
            or rev.get("probe_resultado_sha256") != huella_probe:
        return "confirmacion-revelado.json no ata raiz, compromiso y probe", []
    return None, []


def _iniciar(dir_piezas):
    """Importa las piezas gobernadas ya verificadas (espejo del
    _iniciar de los lanzadores gobernados)."""
    import importlib
    if dir_piezas not in sys.path:
        sys.path.insert(0, dir_piezas)
    arranque = importlib.import_module("arranque_sn9")
    arranque.fijar_piezas_verificadas(dir_piezas)
    return {"LC": importlib.import_module("lanzar_corrida_sn9"),
            "dir_piezas": dir_piezas}


def _aplicar_cerrojos(mods):
    LC = mods["LC"]
    sub = LC._iniciar(mods["dir_piezas"])
    error, info = LC.comprobar_cerrojos(DESPLIEGUE, sub)
    return error, info, sub


def main():
    modo = sys.argv[1] if len(sys.argv) > 1 else "--verificar"
    raiz, error = _verificar_despliegue(DESPLIEGUE)
    if error:
        print(json.dumps({"ok": False, "etapa": "despliegue",
                          "motivo": error}, ensure_ascii=False))
        return 3
    print(json.dumps({"despliegue_ok": True, "raiz": raiz},
                     ensure_ascii=False), flush=True)
    if modo == "--verificar":
        error, ausentes = _preparar_canal(raiz, escribir=False)
        if ausentes:
            print(json.dumps({"ok": True, "canal": "ausente",
                              "piezas": ausentes}, ensure_ascii=False))
            return 0
        if error:
            print(json.dumps({"ok": False, "etapa": "canal",
                              "motivo": error}, ensure_ascii=False))
            return 3
        mods = _iniciar(os.path.join(DESPLIEGUE, "piezas"))
        error, info, _sub = _aplicar_cerrojos(mods)
        if error:
            print(json.dumps({"ok": False, "etapa": "cerrojos",
                              "motivo": error}, ensure_ascii=False))
            return 3
        print(json.dumps({"ok": True, "cerrojos_ok": True,
                          "identidad": info}, ensure_ascii=False))
        return 0
    # --preparar / --correr
    error, _aus = _preparar_canal(raiz, escribir=True)
    if error:
        print(json.dumps({"ok": False, "etapa": "canal",
                          "motivo": error}, ensure_ascii=False))
        return 3
    mods = _iniciar(os.path.join(DESPLIEGUE, "piezas"))
    error, info, sub = _aplicar_cerrojos(mods)
    if error:
        print(json.dumps({"ok": False, "etapa": "cerrojos",
                          "motivo": error}, ensure_ascii=False))
        return 3
    print(json.dumps({"cerrojos_ok": True, "identidad": info},
                     ensure_ascii=False), flush=True)
    if modo == "--preparar":
        return 0
    if modo != "--correr":
        print(json.dumps({"ok": False, "motivo": "modo desconocido"},
                         ensure_ascii=False))
        return 2
    # GUARDA ANTI-DUPLICADO (tras los cerrojos, antes del motor)
    if os.path.exists(os.path.join(DESPLIEGUE, "corrida_resultado.json")) \
            or os.path.exists(os.path.join(DESPLIEGUE, "datos")):
        print(json.dumps({"ok": False, "etapa": "guarda",
                          "motivo": "ya existe corrida_resultado.json o "
                                    "datos/: una sola corrida sellada"},
                         ensure_ascii=False))
        return 4
    U = sub["U"]
    VIG = sub["VIG"]
    dir_piezas = mods["dir_piezas"]
    with open(os.path.join(dir_piezas, "terreno-sn9.json"),
              encoding="utf-8") as f:
        terreno = json.load(f)
    semilla_hex, _origen = U.localizar_semilla(DESPLIEGUE)
    maestra = int(semilla_hex[0:8], 16)
    if maestra != SEMILLA_MAESTRA_ESPERADA:
        print(json.dumps({"ok": False, "etapa": "conversion",
                          "motivo": "la semilla maestra derivada no es "
                                    "la declarada y confirmada"},
                         ensure_ascii=False))
        return 3
    cfg = json.loads(json.dumps(terreno))
    cfg["semilla_maestra"] = maestra
    cfg["terreno_sha256"] = U.sha256(os.path.join(dir_piezas,
                                                  "terreno-sn9.json"))
    cfg["dir_textos"] = os.path.join(dir_piezas, "textos")
    datos = os.path.join(DESPLIEGUE, "datos")

    muestras = {"racha": 0, "peor": 0}
    parar = threading.Event()

    def bucle_vigilante():
        with open(os.path.join(DESPLIEGUE, "vigilancia-muestras.jsonl"),
                  "a", encoding="utf-8") as f:
            while not parar.is_set():
                m = VIG.muestra(os.getpid(), "correr_corrida_sn12")
                muestras["racha"] = muestras["racha"] + 1 \
                    if m["contaminada"] else 0
                muestras["peor"] = max(muestras["peor"],
                                       muestras["racha"])
                f.write(json.dumps(m, ensure_ascii=False) + "\n")
                f.flush()
                parar.wait(VIG.INTERVALO_S)

    hilo = threading.Thread(target=bucle_vigilante, daemon=True)
    hilo.start()
    motor = sub["M"].MotorCorridaSN9(cfg, dir_datos=datos)
    t0 = time.time()
    res = motor.correr(datos, usar_llm=True,
                       dir_fichas=os.path.join(DESPLIEGUE, "fichas"))
    parar.set()
    hilo.join(timeout=30)
    # ORDEN DECLARADO (como en el lanzador gobernado): primero la
    # huella del registro del vigilante; despues, la medicion y el
    # resto de la tuberia.
    h_vig = U.sha256(os.path.join(DESPLIEGUE, "vigilancia-muestras.jsonl"))
    salida = {"semilla_sha256": hashlib.sha256(
                  str(semilla_hex).encode("utf-8")).hexdigest(),
              "semilla_maestra_motor": maestra,
              "semilla_maestra_motor_sha256": hashlib.sha256(
                  str(maestra).encode("utf-8")).hexdigest(),
              "conversion_semilla_maestra":
                  "int(semilla_corrida[0:8], 16) — conversion de la "
                  "familia (seccion 4.3), declarada en REVELADO-SN12 "
                  "seccion 3 antes de la confirmacion de Eve y "
                  "recomputada por ella en su confirmacion expresa "
                  "del revelado",
              "conductor": "correr_corrida_sn12.py (conductor nuevo "
                           "del ciclo; tuberia de las piezas fijadas "
                           "del despliegue gobernado)",
              "segundos": round(time.time() - t0, 1),
              "asientos": res["asientos"], "cadena_ok": res["cadena_ok"],
              "errores_llm": res["errores_llm"], "muertes": res["muertes"],
              "vigilante_sha256": h_vig,
              "vigilante_contaminacion": muestras["peor"] >= VIG.UMBRAL_MUESTRAS}
    with open(os.path.join(DESPLIEGUE, "corrida_resultado.json"), "w",
              encoding="utf-8") as f:
        json.dump(salida, f, ensure_ascii=False, indent=1)
    medicion = sub["ME"].medir(DESPLIEGUE, terreno)
    with open(os.path.join(DESPLIEGUE, "medicion.json"), "w",
              encoding="utf-8") as f:
        json.dump(medicion, f, ensure_ascii=False, indent=1)
    dir_material = os.path.join(DESPLIEGUE, "material")
    sub["P"].preparar(DESPLIEGUE, dir_material, terreno)
    puertas = sub["PU"].construir(DESPLIEGUE, dir_material)
    salida["puertas"] = {k: puertas[k] for k in
                         ("cadena_ok", "verificador_cero", "medicion_ok",
                          "material_ok")}
    # IDENTIDAD COMPLETA DE LA CORRIDA (delta 2, Q2), como en el
    # lanzador gobernado.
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
            DESPLIEGUE, "puertas.json"))})
    with open(os.path.join(DESPLIEGUE, "corrida_resultado.json"), "w",
              encoding="utf-8") as f:
        json.dump(salida, f, ensure_ascii=False, indent=1)
    print(json.dumps(salida, ensure_ascii=False), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
