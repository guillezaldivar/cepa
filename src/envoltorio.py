# © 2026 Guillermo Zaldívar Menéndez — Cepa Pública Project. All rights reserved.
# Cepa export wrapper (deployment layer, does NOT touch the core).
# It answers Ebe's criticism of the export format (2026-12-25), accepted,
# with Eve's specification clarification of the same day:
#   1. The core export carries no manifest signature or public key:
#      only per-entry HMAC, and the payload includes seed and keys, so
#      whoever holds custody could recalculate and forge entries.
#   2. Agent-less «runtime» entries carry no HMAC (core mechanism change:
#      it is NOT improvised here; it remains a known deviation).
#   3. Verifying hash_estado requires replay: mirror verification is
#      partial and declared (file hash + chain recalculated from
#      GENESIS + manifest signature; the per-entry HMAC is not verifiable
#      without the keys, which do not leave).
# Version 3 (2026-12-25, urgent fix): v2 removed `semilla` and
# `claves` only from the FIRST LEVEL, but the master seed travelled nested in
# entradas[seq=1].datos.semilla of the genesis, and from it are derived all the
# HMAC keys (sha256("cepa-fase1:{semilla}:{agente}")). The sharing
# review caught it BEFORE any payload left towards Ebe/Eve.
# V3 performs a DEEP, recursive sanitisation (any `semilla` field at
# any level becomes the fixed mark "REDACTED"; any keys field
# disappears) and, since sanitising the genesis changes its body, it RECALCULATES the
# mirror chain entry by entry: the mirror is a sanitised projection
# with its own chain verifiable without the runtime, and the manifest binds both
# ends (sha256 and ultimo_hash of the original complete export +
# ultimo_hash_cadena_espejo). Self-check before writing: the canonical
# text of the mirror cannot contain either the seed value or any
# key value; if it contained any, the wrapper refuses to write.
# The Phase 1 seed and HMAC keys are DECLARED COMPROMISED
# (see estado-fase1.md): the root of trust of the closed ledger is the chain
# of Ed25519-signed manifests, not the HMAC layer. Design fix
# for future runs (core, not wrapper): the seed lives outside the
# ledger and the genesis only carries a commitment (hash) to it, never its value.
# For each complete export in exports/ it produces in exports/espejo/:
#   - <nombre>.espejo.json      v3 mirror payload: sanitised projection of the
#                               export (no seed at any level and no
#                               keys; the per-entry HMAC values
#                               remain), with its chain recalculated. It is the
#                               only thing that leaves towards mirrors (Ebe/Eve).
#   - manifiesto-<nombre>.json  Ed25519-signed manifest OUTSIDE the payload
#                               binding: hash of the complete export file,
#                               export version, n_asientos, ultimo_hash
#                               and original hash_estado, ultimo_hash of the
#                               mirror chain, run day (= no. of
#                               deaths recorded), hash of the previous export
#                               and hash of its manifest (chain of
#                               manifests), genesis_hash and date.
# The private key lives ONLY on the pod, OUTSIDE the volume
# (/root/.cepa-claves/), and on Guille's PC. Never inside an export or
# the volume. The public one is anchored via a separate channel in Noa's
# workspace (anclas/) so the mirrors can pin it.
import base64
import hashlib
import json
import os
import shutil
import sys
import time

BASE = os.path.dirname(os.path.abspath(__file__))
EXPORTS = os.path.join(BASE, "exports")
ESPEJO = os.path.join(EXPORTS, "espejo")
DIR_CLAVES = "/root/.cepa-claves"
RUTA_PRIV = os.path.join(DIR_CLAVES, "manifiesto-ed25519.key")
RUTA_PUB = os.path.join(DIR_CLAVES, "manifiesto-ed25519.pub")
VERSION_MANIFIESTO = 3
MARCA = "REDACTED"
CAMPOS_CUERPO = ("seq", "tick", "tipo", "agente", "linaje",
                 "marca_procedencia", "datos", "hash_prev")
CAMPOS_OBLIGATORIOS = ("version_export", "dia_corrida", "export_anterior",
                       "ultimo_hash_cadena_espejo")


def canonico(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False)


def sha256_fichero(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(65536), b""):
            h.update(bloque)
    return h.hexdigest()


def cargar_o_generar_clave():
    from cryptography.hazmat.primitives.asymmetric.ed25519 import (
        Ed25519PrivateKey)
    from cryptography.hazmat.primitives import serialization
    if os.path.exists(RUTA_PRIV):
        with open(RUTA_PRIV, "rb") as f:
            priv = Ed25519PrivateKey.from_private_bytes(f.read())
    else:
        os.makedirs(DIR_CLAVES, mode=0o700, exist_ok=True)
        priv = Ed25519PrivateKey.generate()
        raw = priv.private_bytes(
            serialization.Encoding.Raw,
            serialization.PrivateFormat.Raw,
            serialization.NoEncryption())
        with open(RUTA_PRIV, "wb") as f:
            f.write(raw)
        os.chmod(RUTA_PRIV, 0o600)
    pub_raw = priv.public_key().public_bytes(
        serialization.Encoding.Raw, serialization.PublicFormat.Raw)
    with open(RUTA_PUB, "w", encoding="utf-8") as f:
        f.write(pub_raw.hex() + "\n")
    return priv, pub_raw


def genesis_hash():
    with open(os.path.join(BASE, "config.json"), encoding="utf-8") as f:
        cfg = json.load(f)
    gen = cfg["genesis"]
    return gen.get("hash") or gen.get("genesis_hash")


def leer_payload(ruta):
    with open(ruta, encoding="utf-8") as f:
        return json.load(f)


def sanear(obj, semilla, claves_vals):
    """Deep, recursive sanitisation: every `semilla` field (at any
    level, including the `datos` of any entry) becomes the fixed mark;
    every keys field disappears; every scalar equal to the seed or to a
    key value becomes the mark."""
    if isinstance(obj, dict):
        out = {}
        for k, v in obj.items():
            if k == "semilla":
                out[k] = MARCA
                continue
            if k in ("claves", "clave"):
                continue
            out[k] = sanear(v, semilla, claves_vals)
        return out
    if isinstance(obj, list):
        return [sanear(v, semilla, claves_vals) for v in obj]
    if str(obj) == str(semilla) or (isinstance(obj, str)
                                    and obj in claves_vals):
        return MARCA
    return obj


def recalcular_cadena(entradas):
    """Recalculates hash_prev and hash of each entry with the canonical body
    (already sanitised) and returns the hash that closes the mirror chain. The
    per-entry signatures are kept as values; they are not recalculated."""
    prev = "GENESIS"
    for e in entradas:
        e["hash_prev"] = prev
        cuerpo = {k: e[k] for k in CAMPOS_CUERPO}
        e["hash"] = hashlib.sha256(
            (prev + canonico(cuerpo) + e["firma"]).encode("utf-8")
        ).hexdigest()
        prev = e["hash"]
    return prev


def construir_espejo(payload):
    semilla = payload["semilla"]
    claves_vals = set(payload["claves"].values())
    espejo = {k: v for k, v in payload.items()
              if k not in ("semilla", "claves")}
    espejo = sanear(espejo, semilla, claves_vals)
    cierre = recalcular_cadena(espejo["entradas"])
    espejo["ultimo_hash_original"] = payload["ultimo_hash"]
    espejo["ultimo_hash"] = cierre
    espejo["payload_espejo"] = True
    espejo["saneado"] = (
        "semilla sustituida por la marca fija 'REDACTED' donde apareciera; "
        "claves de agentes eliminadas (los valores HMAC por asiento se "
        "conservan); cadena de hashes recalculada tras el saneado, cierra "
        "en el campo ultimo_hash de este payload; el ultimo_hash original "
        "del export completo consta en ultimo_hash_original y en el "
        "manifiesto firmado.")
    espejo["nota"] = (
        "Payload de espejo v3: proyección saneada del export completo, "
        "sin semilla ni claves de agentes. Su cadena de hashes es propia, "
        "recalculada tras el saneado, y cierra en ultimo_hash; el "
        "ultimo_hash original del export completo consta en "
        "ultimo_hash_original y en el manifiesto firmado. La verificación "
        "de espejos es parcial y declarada: sha256 del fichero + cadena "
        "recalculada desde GENESIS + firma del manifiesto; hash_estado "
        "solo se verifica por replay en réplicas de confianza.")
    # Self-check: neither the seed nor any key value may remain.
    texto = canonico(espejo)
    assert str(semilla) not in texto, "la semilla sigue en el espejo"
    for kv in claves_vals:
        assert kv not in texto, "un valor de clave sigue en el espejo"
    return espejo


def envolver(ruta_export, payload, anterior, priv, pub_raw):
    nombre = os.path.basename(ruta_export)
    espejo = construir_espejo(payload)
    os.makedirs(ESPEJO, exist_ok=True)
    ruta_espejo = os.path.join(ESPEJO, nombre.replace(".json", ".espejo.json"))
    with open(ruta_espejo, "w", encoding="utf-8") as f:
        f.write(canonico(espejo) + "\n")
    muertes = sum(1 for e in payload["entradas"] if e.get("tipo") == "muerte")
    manifiesto = {
        "tipo": "manifiesto-export-cepa",
        "version": VERSION_MANIFIESTO,
        "genesis_hash": genesis_hash(),
        "config_sha256": sha256_fichero(os.path.join(BASE, "config.json")),
        "version_export": payload["version"],
        "n_asientos": payload["n_asientos"],
        "hash_estado": payload["hash_estado"],
        "ultimo_hash": payload["ultimo_hash"],
        "ultimo_hash_cadena_espejo": espejo["ultimo_hash"],
        "muertes": muertes,
        "dia_corrida": muertes,
        "tick_maximo": max((e.get("tick", 0) for e in payload["entradas"]),
                           default=0),
        "export_completo": nombre,
        "sha256_export_completo": sha256_fichero(ruta_export),
        "payload_espejo": os.path.basename(ruta_espejo),
        "sha256_payload_espejo": sha256_fichero(ruta_espejo),
        "proyeccion_saneada": {
            "es": ("El payload de espejo es una proyección saneada del "
                   "export completo: sin semilla y sin claves. Su cadena "
                   "de hashes es propia y fue recalculada tras el saneado."),
            "semilla": ("sustituida por la marca fija 'REDACTED' donde "
                        "apareciera (única aparición real: "
                        "entradas[seq=1].datos.semilla del génesis)"),
            "claves": ("eliminadas: el campo 'claves' de primer nivel y "
                       "cualquier aparición; los valores HMAC por asiento "
                       "se conservan como valores y no se recalculan"),
            "cadena_espejo": ("hash_prev y hash de cada asiento "
                              "recalculados con el cuerpo canónico "
                              "saneado; la cadena cierra en "
                              "ultimo_hash_cadena_espejo"),
            "vinculo_original": ("ultimo_hash y hash_estado son los del "
                                 "export completo original, cuyo sha256 "
                                 "queda atado en sha256_export_completo"),
        },
        "export_anterior": anterior,
        "fecha": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "clave_publica_ed25519": pub_raw.hex(),
        "algoritmo_firma": "Ed25519",
        "canonico": ("json sort_keys, separadores compactos, utf-8, "
                     "sin el campo firma_ed25519"),
        "verificacion_espejo": ("parcial y declarada: sha256 del payload + "
                                "cadena de hashes del espejo recalculada "
                                "desde GENESIS (sin ejecutar el runtime) + "
                                "esta firma; el HMAC por asiento no es "
                                "verificable sin las claves, que no salen; "
                                "hash_estado y ultimo_hash originales solo "
                                "se verifican contra el export completo en "
                                "réplicas de confianza"),
    }
    firma = priv.sign(canonico(manifiesto).encode("utf-8"))
    manifiesto["firma_ed25519"] = base64.b64encode(firma).decode("ascii")
    ruta_man = os.path.join(ESPEJO, "manifiesto-" + nombre)
    with open(ruta_man, "w", encoding="utf-8") as f:
        json.dump(manifiesto, f, ensure_ascii=False, indent=1)
    return ruta_man, ruta_espejo, manifiesto


def manifiesto_vigente(ruta_man):
    """A manifest is only valid if it is of the current version and carries the fields
    of the refined specification; otherwise, the chain is rebuilt whole
    (nothing has been distributed yet as this is written)."""
    try:
        with open(ruta_man, encoding="utf-8") as f:
            man = json.load(f)
    except Exception:
        return None
    if man.get("version") != VERSION_MANIFIESTO:
        return None
    if any(c not in man for c in CAMPOS_OBLIGATORIOS):
        return None
    return man


def main():
    priv, pub_raw = cargar_o_generar_clave()
    nombres = []
    if os.path.isdir(EXPORTS):
        nombres = [n for n in os.listdir(EXPORTS)
                   if n.startswith("export-") and n.endswith(".json")]
    # Chain order: by n_asientos and, at equal height, by name.
    items = []
    for n in nombres:
        ruta = os.path.join(EXPORTS, n)
        items.append((leer_payload(ruta)["n_asientos"], n, ruta))
    items.sort(key=lambda t: (t[0], t[1]))
    # If any existing manifest is obsolete or missing with its mirror half-
    # done, the complete chain is rebuilt in order.
    obsoleto = False
    for _, n, _ in items:
        ruta_man = os.path.join(ESPEJO, "manifiesto-" + n)
        ruta_esp = os.path.join(
            ESPEJO, n.replace(".json", ".espejo.json"))
        if os.path.exists(ruta_esp) and not os.path.exists(ruta_man):
            obsoleto = True
        elif os.path.exists(ruta_man) and manifiesto_vigente(ruta_man) is None:
            obsoleto = True
    if obsoleto and os.path.isdir(ESPEJO):
        shutil.rmtree(ESPEJO)
    anterior = None
    hechos = []
    for _, n, ruta in items:
        ruta_man = os.path.join(ESPEJO, "manifiesto-" + n)
        man_previo = (manifiesto_vigente(ruta_man)
                      if os.path.exists(ruta_man) else None)
        if man_previo is not None:
            anterior = {
                "nombre": n,
                "sha256_export_completo": man_previo["sha256_export_completo"],
                "sha256_manifiesto": sha256_fichero(ruta_man),
            }
            continue
        payload = leer_payload(ruta)
        rm, re_, man = envolver(ruta, payload, anterior, priv, pub_raw)
        anterior = {
            "nombre": n,
            "sha256_export_completo": man["sha256_export_completo"],
            "sha256_manifiesto": sha256_fichero(rm),
        }
        hechos.append({"export": n, "manifiesto": rm, "espejo": re_,
                       "n_asientos": man["n_asientos"],
                       "dia_corrida": man["dia_corrida"],
                       "hash_estado": man["hash_estado"]})
    print(json.dumps({"envolturas_nuevas": hechos,
                      "clave_publica_ed25519": pub_raw.hex()},
                     ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
