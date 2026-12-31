# © 2026 Guillermo Zaldívar Menéndez — Cepa Pública Project. All rights reserved.
# Independent verifier of Cepa export manifests, for mirrors.
# Version 3 (2026-12-25) — fixes the defect caught by the sharing
# review: v2 only checked the absence of seed and keys at the
# FIRST LEVEL of the payload, but the seed travelled nested in
# entradas[seq=1].datos.semilla of the genesis, and from it are derived all the
# agent HMAC keys (cepa-fase1:{semilla}:{agente}). This version performs a
# DEEP, RECURSIVE SWEEP of the whole payload before any other
# check, and fails loudly if forbidden material appears.
# Usage: python3 verificar_manifiesto.py <manifiesto.json> <payload-espejo.json>
#      [optional: <manifiesto-anterior.json> to check the link]
# It checks WITHOUT running the Cepa runtime:
#   (0) DEEP SWEEP: no field named *clave*/*key*/*secret* at
#       any level of the payload; no field named *semilla*/*seed* whose
#       value is not exactly the mark "REDACTED" (the sanitised seed).
#       ALL offending paths are listed and it exits with code 1.
#   (1) the manifest key is the anchored one (pinning via a separate channel);
#   (2) the sha256 of the mirror payload matches the declared one;
#   (3) n_asientos, hash_estado and ultimo_hash_original of the payload match
#       the manifest, and the ultimo_hash of the payload matches the
#       ultimo_hash_cadena_espejo (the mirror's own chain, recalculated
#       after sanitisation);
#   (4) the mirror hash CHAIN is recalculated from GENESIS entry by
#       entry (hash = sha256(hash_prev + canonical body + signature)) and
#       closes at ultimo_hash_cadena_espejo;
#   (5) the Ed25519 signature of the manifest is valid;
#   (6) if the previous manifest is passed, the export_anterior link
#       matches its file hash and its declared export sha256.
# PARTIAL, declared verification: the per-entry HMAC is not verifiable
# without the keys (which do not leave the custodian) and hash_estado is only verified
# by full replay on trusted replicas. Trust note (Phase 1):
# the Phase 1 seed and HMAC keys are declared compromised;
# the root of trust of the closed ledger is this chain of signed
# manifests, not the HMAC layer.
# Dependencies: standard library only; if `cryptography` is present it is used for
# the Ed25519 signature and, if not, the included pure implementation is used (RFC 8032).
import base64
import hashlib
import json
import sys

CLAVE_PUBLICA_HEX = "a20dcbdba504e144af14465088d86fd8c077b8c63abbfdc0322674439d931cd7"
VERSION_ESPERADA = 3
MARCA_SANEADO = "REDACTED"
CAMPOS_CUERPO = ("seq", "tick", "tipo", "agente", "linaje",
                 "marca_procedencia", "datos", "hash_prev")
# Forbidden field names at any level: key material.
PROHIBIDOS_CLAVE = ("clave", "key", "secret", "secreto", "private")
# Seed field names: only tolerated with the sanitised value.
PROHIBIDOS_SEMILLA = ("semilla", "seed")


def canonico(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False)


def sha256_fichero(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(65536), b""):
            h.update(bloque)
    return h.hexdigest()


def barrido_profundo(obj, ruta="$", hallazgos=None):
    """Walks the WHOLE payload (dicts, lists and scalars, at any
    depth, including the `datos` of each entry) looking for fields of
    unsanitised seed or key-material fields. Returns the list of
    offending paths."""
    if hallazgos is None:
        hallazgos = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            nombre = str(k).lower()
            ruta_k = f"{ruta}.{k}"
            if any(p in nombre for p in PROHIBIDOS_CLAVE):
                hallazgos.append(
                    f"{ruta_k}: campo de material de claves prohibido "
                    f"en un payload de espejo")
            elif any(p in nombre for p in PROHIBIDOS_SEMILLA):
                if v != MARCA_SANEADO:
                    hallazgos.append(
                        f"{ruta_k}: semilla SIN SANEAR en el payload "
                        f"(valor presente; debería ser '{MARCA_SANEADO}')")
            barrido_profundo(v, ruta_k, hallazgos)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            if isinstance(v, dict) and "seq" in v:
                barrido_profundo(v, f"{ruta}[seq={v['seq']}]", hallazgos)
            else:
                barrido_profundo(v, f"{ruta}[{i}]", hallazgos)
    return hallazgos


# ---------- Pure Ed25519 (RFC 8032), only if `cryptography` is missing ----------
def _verificar_puro(pub32, msg, firma64):
    q = 2**255 - 19
    l = 2**252 + 27742317777372353535851937790883648493

    def inv(x):
        return pow(x, q - 2, q)
    d = -121665 * inv(121666) % q
    I = pow(2, (q - 1) // 4, q)

    def xrecover(y):
        xx = (y * y - 1) * inv(d * y * y + 1)
        x = pow(xx, (q + 3) // 8, q)
        if (x * x - xx) % q != 0:
            x = (x * I) % q
        if x % 2 != 0:
            x = q - x
        return x

    def edwards(P, Q):
        x1, y1 = P
        x2, y2 = Q
        return [((x1 * y2 + x2 * y1) * inv(1 + d * x1 * x2 * y1 * y2)) % q,
                ((y1 * y2 + x1 * x2) * inv(1 - d * x1 * x2 * y1 * y2)) % q]

    def scalarmult(P, e):
        if e == 0:
            return [0, 1]
        Q = scalarmult(P, e // 2)
        Q = edwards(Q, Q)
        if e & 1:
            Q = edwards(Q, P)
        return Q

    def bit(h, i):
        return (h[i // 8] >> (i % 8)) & 1

    def decodepoint(s):
        y = sum(2**i * bit(s, i) for i in range(0, 255))
        x = xrecover(y)
        if x & 1 != bit(s, 255):
            x = q - x
        return [x, y]

    if len(firma64) != 64:
        return False
    R = decodepoint(firma64[0:32])
    A = decodepoint(pub32)
    S = int.from_bytes(firma64[32:64], "little")
    if S >= l:
        return False
    By = 4 * inv(5) % q
    B = [xrecover(By), By]
    h = int.from_bytes(hashlib.sha512(firma64[0:32] + pub32 + msg).digest(),
                       "little") % l
    return scalarmult(B, S) == edwards(R, scalarmult(A, h))


def verificar_firma(pub_hex, msg_bytes, firma_b64):
    firma = base64.b64decode(firma_b64)
    pub = bytes.fromhex(pub_hex)
    try:
        from cryptography.hazmat.primitives.asymmetric.ed25519 import (
            Ed25519PublicKey)
        from cryptography.exceptions import InvalidSignature
        try:
            Ed25519PublicKey.from_public_bytes(pub).verify(firma, msg_bytes)
            return True
        except InvalidSignature:
            return False
    except ImportError:
        return _verificar_puro(pub, msg_bytes, firma)


def fallar(msg):
    print(f"RECHAZADO: {msg}", file=sys.stderr)
    return 1


def main():
    ruta_man, ruta_esp = sys.argv[1], sys.argv[2]
    ruta_prev = sys.argv[3] if len(sys.argv) > 3 else None
    with open(ruta_man, encoding="utf-8") as f:
        man = json.load(f)
    with open(ruta_esp, encoding="utf-8") as f:
        esp = json.load(f)
    # (0) DEEP SWEEP — first, before anything else.
    hallazgos = barrido_profundo(esp)
    if hallazgos:
        print("RECHAZADO: el barrido profundo del payload ha encontrado "
              f"{len(hallazgos)} infracción(es):", file=sys.stderr)
        for h in hallazgos:
            print(f"  - {h}", file=sys.stderr)
        return 1
    assert man.get("version") == VERSION_ESPERADA, \
        f"versión de manifiesto no esperada: {man.get('version')}"
    assert man["clave_publica_ed25519"] == CLAVE_PUBLICA_HEX, \
        "la clave del manifiesto no es la anclada"
    assert sha256_fichero(ruta_esp) == man["sha256_payload_espejo"], \
        "sha256 del payload de espejo no coincide"
    assert esp["n_asientos"] == man["n_asientos"], "n_asientos no coincide"
    assert esp["hash_estado"] == man["hash_estado"], "hash_estado no coincide"
    assert esp["ultimo_hash_original"] == man["ultimo_hash"], \
        "ultimo_hash_original del payload no coincide con el manifiesto"
    assert esp["ultimo_hash"] == man["ultimo_hash_cadena_espejo"], \
        "ultimo_hash del payload no es el de la cadena del espejo"
    entradas = esp["entradas"]
    assert len(entradas) == man["n_asientos"], "nº de entradas no coincide"
    prev = "GENESIS"
    for e in entradas:
        cuerpo = {k: e[k] for k in CAMPOS_CUERPO}
        assert e["hash_prev"] == prev, f"hash_prev roto en seq {e['seq']}"
        esperado = hashlib.sha256(
            (prev + canonico(cuerpo) + e["firma"]).encode("utf-8")
        ).hexdigest()
        assert esperado == e["hash"], f"hash no coincide en seq {e['seq']}"
        prev = e["hash"]
    assert prev == man["ultimo_hash_cadena_espejo"], \
        "la cadena del espejo no cierra en ultimo_hash_cadena_espejo"
    sin_firma = {k: v for k, v in man.items() if k != "firma_ed25519"}
    if not verificar_firma(CLAVE_PUBLICA_HEX, canonico(sin_firma).encode("utf-8"),
                           man["firma_ed25519"]):
        return fallar("FIRMA INVÁLIDA")
    if ruta_prev:
        with open(ruta_prev, encoding="utf-8") as f:
            prev_man = json.load(f)
        ant = man["export_anterior"]
        assert ant is not None, "este manifiesto no enlaza con un anterior"
        assert ant["sha256_manifiesto"] == sha256_fichero(ruta_prev), \
            "el eslabón no coincide con el hash del manifiesto anterior"
        assert ant["sha256_export_completo"] == \
            prev_man["sha256_export_completo"], \
            "el eslabón no coincide con el export anterior declarado"
        assert ant["nombre"] == prev_man["export_completo"], \
            "el eslabón no nombra al export anterior"
    print(f"OK: manifiesto v3 válido, barrido profundo limpio y cadena del "
          f"espejo recalculada desde GENESIS — día {man['dia_corrida']}, "
          f"{man['n_asientos']} asientos, "
          f"hash_estado {man['hash_estado'][:16]}…, "
          f"genesis {man['genesis_hash'][:16]}…")
    return 0


if __name__ == "__main__":
    sys.exit(main())
