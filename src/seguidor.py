# © 2026 Guillermo Zaldívar Menéndez — Cepa Pública Project. All rights reserved.
# Cepa follower on Guille's PC (permanent follower node, Phase 1).
#
# What it does, once per pass (scheduled task, pythonw.exe, no consoles):
#   1. It looks for the most recent signed export in the bridge folder
#      C:\Users\guill\cepa-replica\exports\ — that is where traer-replica.sh
#      (Noa side) deposits the exports coming out of the main pod, brought
#      from hidden_files/replica-remota/ of Noa's workspace.
#   2. It verifies it with the core's own code (replica.importar:
#      intact chain entry by entry + identical state hash).
#   3. If it verifies, it becomes the «last good one»: the export is saved in
#      seguidor\exports\, its verified import in seguidor\importado\
#      and the manifest in seguidor\manifiesto.json.
#   4. If it does not verify, the export is set aside to seguidor\rechazados\ and is
#      noted; the last good one is NOT touched.
#   5. Each pass leaves a line in seguidor\seguidor.log with its result:
#      ok / no news / verification error.
#
# What it does NOT do, by design (specification in README-gemelo.md):
#   - It never opens a ledger: it creates no datos\ and runs no ticks or simulations.
#   - It never promotes or takes over: the mechanical takeover criterion is
#     specified in the twin's runbook, but in this phase the follower
#     only syncs and verifies; the takeover remains specified, not armed.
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

# Source folders for exports (bridge pod -> Noa's workspace -> this PC).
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

    # Verification with the core code, in a staging folder
    # inside seguidor\ (never datos\).
    import replica  # noqa: E402  (from the core, untouched)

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

    # Accepted: the verified import becomes the persistent one and the
    # export enters the history of accepted ones.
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
