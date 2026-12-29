# © 2026 Guillermo Zaldívar Menéndez — Proyecto Cepa Pública. Todos los derechos reservados.
# Conductor de la corrida oficial remota de la Fase 1 (despliegue 2026-12-25).
# Sin supervisión: autoprueba -> apertura del libro -> días de 6 ticks hasta
# la muerte 10 -> export firmado tras cada día -> cierre con prueba de
# replay y reconocimiento en copia (NO "migración": ver config, Eve §8.6).
# Idempotente y reanudable: si el proceso muere y el vigía lo relanza,
# continúa el libro donde estaba (la simulación continúa el libro en datos/).
import hashlib
import json
import os
import subprocess
import sys
import time

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)

DATOS = os.path.join(BASE, "datos")
EXPORTS = os.path.join(BASE, "exports")
ESTADO = os.path.join(BASE, "estado-corrida.json")
APERTURA = os.path.join(BASE, "apertura.json")
LOG = os.path.join(BASE, "corrida.log")
OBJETIVO_MUERTES = 10


def ahora():
    return time.strftime("%Y-%m-%dT%H:%M:%S%z")


def log(msg):
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(f"[{ahora()}] {msg}\n")


def sha256_fichero(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(65536), b""):
            h.update(bloque)
    return h.hexdigest()


def guardar_estado(fase, **extra):
    est = {"fase": fase, "actualizado": ahora()}
    est.update(extra)
    with open(ESTADO, "w", encoding="utf-8") as f:
        json.dump(est, f, ensure_ascii=False, indent=1)
    return est


def contar_muertes_y_asientos():
    ruta = os.path.join(DATOS, "libro.jsonl")
    if not os.path.exists(ruta):
        return 0, 0
    muertes = asientos = 0
    with open(ruta, encoding="utf-8") as f:
        for linea in f:
            linea = linea.strip()
            if not linea:
                continue
            asientos += 1
            if json.loads(linea).get("tipo") == "muerte":
                muertes += 1
    return muertes, asientos


def exportar(ts):
    from libro_mayor import LibroMayor
    import replica
    import simulacion
    cfg = simulacion.cargar_config(os.path.join(BASE, "config.json"))
    libro = LibroMayor(os.path.join(DATOS, "libro.jsonl"),
                       os.path.join(DATOS, "claves.json"),
                       cfg["semilla_maestra"])
    os.makedirs(EXPORTS, exist_ok=True)
    muertes, _ = contar_muertes_y_asientos()
    ruta = os.path.join(EXPORTS, f"export-m{muertes:02d}-{ts}.json")
    res = replica.exportar(libro, ruta)
    log(f"export firmado: {ruta} asientos={res['n_asientos']} hash_estado={res['hash_estado']}")
    return res


def main():
    log("conductor iniciado")
    # --- Puerta: autoprueba extendida EN el servidor -------------------------
    if not os.path.exists(DATOS):
        log("datos/ no existe: corriendo autoprueba extendida en el servidor")
        r = subprocess.run([sys.executable, os.path.join(BASE, "autoprueba.py")],
                           cwd=BASE, capture_output=True, text=True)
        log(f"autoprueba terminó con código {r.returncode}")
        resultado = {}
        ruta_res = os.path.join(BASE, "autoprueba_resultado.json")
        if os.path.exists(ruta_res):
            with open(ruta_res, encoding="utf-8") as f:
                resultado = json.load(f)
        if not resultado.get("ok"):
            guardar_estado("autoprueba_fallida", detalle=resultado.get("error", "sin detalle"))
            log("AUTOPRUEBA FALLIDA: no se abre el libro")
            return 1
        guardar_estado("autoprueba_ok", resumen=resultado.get("resumen"))
        log("autoprueba en verde: se abre el libro oficial")
        # --- Apertura del libro oficial --------------------------------------
        with open(APERTURA, "w", encoding="utf-8") as f:
            json.dump({
                "decision_fundador": "2026-12-25 ~22:17 CET: abrir el libro oficial en el servidor remoto y correr hasta la muerte 10 (riesgo de cierre avisado por David; sin tope de gasto para este despliegue)",
                "apertura_local": ahora(),
                "config_sha256": sha256_fichero(os.path.join(BASE, "config.json")),
                "version_config": json.load(open(os.path.join(BASE, "config.json"), encoding="utf-8"))["version_config"],
            }, f, ensure_ascii=False, indent=1)
    else:
        log("datos/ ya existe: reanudando la corrida (sin repetir autoprueba ni apertura)")

    # --- Corrida: días de 6 ticks hasta la muerte 10 --------------------------
    while True:
        muertes, asientos = contar_muertes_y_asientos()
        if muertes >= OBJETIVO_MUERTES:
            break
        guardar_estado("corriendo", muertes=muertes, asientos=asientos)
        log(f"día nuevo: muertes={muertes} asientos={asientos}; lanzando 6 ticks")
        r = subprocess.run([sys.executable, os.path.join(BASE, "simulacion.py"), "--ticks", "6"],
                           cwd=BASE, capture_output=True, text=True)
        if r.returncode != 0:
            log(f"ERROR en simulacion.py (código {r.returncode}): {r.stderr[-2000:]}")
            guardar_estado("error_en_corrida", muertes=muertes, detalle=r.stderr[-2000:])
            return 2
        ts = time.strftime("%Y%m%d-%H%M%S")
        try:
            exp = exportar(ts)
        except Exception as e:  # el export no detiene la corrida; queda registrado
            log(f"ERROR exportando tras el día: {e!r}")
            exp = None
        muertes, asientos = contar_muertes_y_asientos()
        guardar_estado("corriendo", muertes=muertes, asientos=asientos,
                       ultimo_export=exp)
        log(f"día cerrado: muertes={muertes} asientos={asientos}")
        time.sleep(5)

    # --- Cierre: muerte 10 registrada -----------------------------------------
    from libro_mayor import LibroMayor
    import replica
    import simulacion
    cfg = simulacion.cargar_config(os.path.join(BASE, "config.json"))
    libro = LibroMayor(os.path.join(DATOS, "libro.jsonl"),
                       os.path.join(DATOS, "claves.json"),
                       cfg["semilla_maestra"])
    cadena_ok, detalle = libro.verificar_cadena()
    ts = time.strftime("%Y%m%d-%H%M%S")
    exp = exportar(ts)
    # Prueba de replay y reconocimiento en copia (la antigua "prueba de
    # bifurcación"; NO es una migración: Eve §8.6, frase muerta registrada).
    vivos = [a for a, i in libro.estado()["agentes"].items() if i["vivo"]]
    prueba = None
    if vivos:
        prueba = replica.prueba_bifurcacion(
            libro, os.path.join(BASE, "datos_prueba_replay_cierre"), vivos[0])
    muertes, asientos = contar_muertes_y_asientos()
    guardar_estado("cerrada_muerte_10", muertes=muertes, asientos=asientos,
                   cadena_integra=cadena_ok, cadena_detalle=detalle,
                   export_final=exp, prueba_replay_cierre=prueba)
    log(f"CIERRE muerte 10: asientos={asientos} cadena_integra={cadena_ok} prueba_replay={prueba}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
