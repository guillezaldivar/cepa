# © 2026 Guillermo Zaldívar Menéndez — Proyecto Cepa Pública. Todos los derechos reservados.
# Seguidor de Cepa en el PC de Guille (nodo seguidor permanente, Fase 1).
#
# Qué hace, una vez por pasada (tarea programada, pythonw.exe, sin consolas):
#   1. Busca el export firmado más reciente en la carpeta puente
#      C:\Users\guill\cepa-replica\exports\ — ahí es donde traer-replica.sh
#      (lado Noa) deposita los exports que salen del pod principal, traídos
#      desde hidden_files/replica-remota/ del workspace de Noa.
#   2. Lo verifica con el propio código del corazón (replica.importar:
#      cadena íntegra asiento a asiento + hash de estado idéntico).
#   3. Si verifica, pasa a ser el «último bueno»: el export se guarda en
#      seguidor\exports\, su importación verificada en seguidor\importado\
#      y el manifiesto en seguidor\manifiesto.json.
#   4. Si no verifica, el export se aparta a seguidor\rechazados\ y queda
#      anotado; el último bueno NO se toca.
#   5. Cada pasada deja una línea en seguidor\seguidor.log con su resultado:
#      ok / sin novedad / error de verificación.
#
# Qué NO hace, por diseño (especificación en README-gemelo.md):
#   - Nunca abre un libro: no crea datos\ ni corre ticks ni simulaciones.
#   - Nunca promueve ni releva: el criterio mecánico de relevo está
#     especificado en el runbook del gemelo, pero en esta fase el seguidor
#     solo sincroniza y verifica; el relevo queda especificado, no armado.
import hashlib
import json
import os
import shutil
import sys
import traceback
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)

DIR_SEG = os.path.join(BASE, "seguidor")
DIR_EXPORTS = os.path.join(DIR_SEG, "exports")
DIR_RECHAZADOS = os.path.join(DIR_SEG, "rechazados")
DIR_IMPORTADO = os.path.join(DIR_SEG, "importado")
DIR_STAGING = os.path.join(DIR_SEG, "_staging")
RUTA_LOG = os.path.join(DIR_SEG, "seguidor.log")
RUTA_MANIFIESTO = os.path.join(DIR_SEG, "manifiesto.json")

# Carpetas fuente de exports (puente pod -> workspace de Noa -> este PC).
FUENTES = [r"C:\Users\guill\cepa-replica\exports"]


def _ahora():
    return datetime.now().isoformat(timespec="seconds")


def _log(texto):
    os.makedirs(DIR_SEG, exist_ok=True)
    with open(RUTA_LOG, "a", encoding="utf-8") as f:
        f.write(f"[{_ahora()}] {texto}\n")


def _sha256(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(65536), b""):
            h.update(bloque)
    return h.hexdigest()


def _leer_manifiesto():
    try:
        with open(RUTA_MANIFIESTO, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def _candidato_mas_reciente():
    mejor = None
    for fuente in FUENTES:
        if not os.path.isdir(fuente):
            continue
        for nombre in os.listdir(fuente):
            if not nombre.lower().endswith(".json"):
                continue
            ruta = os.path.join(fuente, nombre)
            try:
                mtime = os.path.getmtime(ruta)
            except OSError:
                continue
            if mejor is None or mtime > mejor[0]:
                mejor = (mtime, ruta)
    return mejor[1] if mejor else None


def _pasada():
    for d in (DIR_SEG, DIR_EXPORTS, DIR_RECHAZADOS):
        os.makedirs(d, exist_ok=True)

    ruta_export = _candidato_mas_reciente()
    if ruta_export is None:
        _log("sin novedad: ninguna fuente tiene exports todavía")
        return
    nombre = os.path.basename(ruta_export)
    sha = _sha256(ruta_export)

    manifiesto = _leer_manifiesto()
    if manifiesto and manifiesto.get("sha256") == sha:
        _log(f"sin novedad: {nombre} ya es el último bueno verificado")
        return

    # Verificación con el código del corazón, en una carpeta de staging
    # dentro de seguidor\ (nunca datos\).
    import replica  # noqa: E402  (del corazón, sin tocarlo)

    if os.path.isdir(DIR_STAGING):
        shutil.rmtree(DIR_STAGING)
    try:
        res = replica.importar(ruta_export, DIR_STAGING)
        ok = bool(res["cadena_ok"] and res["hash_identico"])
        detalle = (f"cadena_ok={res['cadena_ok']} "
                   f"hash_identico={res['hash_identico']} "
                   f"detalle={res['cadena_detalle']}")
    except Exception:
        ok = False
        detalle = "excepción al importar:\n" + traceback.format_exc()

    if not ok:
        destino = os.path.join(DIR_RECHAZADOS, nombre)
        if not os.path.exists(destino):
            shutil.copy2(ruta_export, destino)
        if os.path.isdir(DIR_STAGING):
            shutil.rmtree(DIR_STAGING)
        _log(f"error de verificación: {nombre} sha256={sha[:16]}… {detalle}")
        return

    # Aceptado: la importación verificada pasa a ser la persistente y el
    # export entra en el historial de aceptados.
    if os.path.isdir(DIR_IMPORTADO):
        shutil.rmtree(DIR_IMPORTADO)
    os.rename(DIR_STAGING, DIR_IMPORTADO)
    shutil.copy2(ruta_export, os.path.join(DIR_EXPORTS, nombre))

    with open(ruta_export, "r", encoding="utf-8") as f:
        payload = json.load(f)
    manifiesto = {
        "fuente": ruta_export,
        "nombre": nombre,
        "sha256": sha,
        "n_asientos": payload.get("n_asientos"),
        "hash_estado": payload.get("hash_estado"),
        "ultimo_hash": payload.get("ultimo_hash"),
        "cadena_ok": True,
        "hash_identico": True,
        "verificado_en": _ahora(),
    }
    tmp = RUTA_MANIFIESTO + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(manifiesto, f, indent=1, ensure_ascii=False)
    os.replace(tmp, RUTA_MANIFIESTO)
    _log(f"ok: nuevo último bueno {nombre} sha256={sha[:16]}… "
         f"n_asientos={manifiesto['n_asientos']} "
         f"hash_estado={str(manifiesto['hash_estado'])[:16]}…")


if __name__ == "__main__":
    try:
        _pasada()
    except Exception:
        try:
            _log("error interno:\n" + traceback.format_exc())
        except Exception:
            pass
    sys.exit(0)
