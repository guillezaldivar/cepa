# © 2026 Guillermo Zaldívar Menéndez — Proyecto Cepa Pública. Todos los derechos reservados.
# Verificador independiente de manifiestos de export de Cepa, para espejos.
# Versión 3 (2026-12-25) — corrige el defecto cazado por la revisión de
# compartición: la v2 solo comprobaba la ausencia de semilla y claves en el
# PRIMER NIVEL del payload, pero la semilla viajaba anidada en
# entradas[seq=1].datos.semilla del génesis, y de ella se derivan todas las
# claves HMAC de agente (cepa-fase1:{semilla}:{agente}). Esta versión hace un
# BARRIDO PROFUNDO Y RECURSIVO de todo el payload antes que cualquier otra
# comprobación, y falla en voz alta si aparece material prohibido.
# Uso: python3 verificar_manifiesto.py <manifiesto.json> <payload-espejo.json>
#      [opcional: <manifiesto-anterior.json> para comprobar el eslabón]
# Comprueba SIN ejecutar el runtime de Cepa:
#   (0) BARRIDO PROFUNDO: ningún campo llamado *clave*/*key*/*secret* en
#       ningún nivel del payload; ningún campo llamado *semilla*/*seed* cuyo
#       valor no sea exactamente la marca "REDACTED" (la semilla saneada).
#       Se listan TODAS las rutas infractoras y se sale con código 1.
#   (1) la clave del manifiesto es la anclada (pinning por canal separado);
#   (2) el sha256 del payload de espejo coincide con el declarado;
#   (3) n_asientos, hash_estado y ultimo_hash_original del payload coinciden
#       con el manifiesto, y el ultimo_hash del payload coincide con el
#       ultimo_hash_cadena_espejo (la cadena propia del espejo, recalculada
#       tras el saneado);
#   (4) la CADENA de hashes del espejo se recalcula desde GENESIS asiento a
#       asiento (hash = sha256(hash_prev + cuerpo canónico + firma)) y
#       cierra en ultimo_hash_cadena_espejo;
#   (5) la firma Ed25519 del manifiesto es válida;
#   (6) si se pasa el manifiesto anterior, el eslabón export_anterior
#       coincide con su hash de fichero y su sha256 de export declarado.
# Verificación PARCIAL y declarada: el HMAC por asiento no es verificable
# sin las claves (que no salen del custodio) y hash_estado solo se verifica
# por replay completo en réplicas de confianza. Nota de confianza (Fase 1):
# la semilla y las claves HMAC de la Fase 1 están declaradas comprometidas;
# la raíz de confianza del libro cerrado es esta cadena de manifiestos
# firmados, no la capa HMAC.
# Dependencias: solo biblioteca estándar; si está `cryptography` se usa para
# la firma Ed25519 y, si no, se usa la implementación pura incluida (RFC 8032).
import base64
import hashlib
import json
import sys

CLAVE_PUBLICA_HEX = "a20dcbdba504e144af14465088d86fd8c077b8c63abbfdc0322674439d931cd7"
VERSION_ESPERADA = 3
MARCA_SANEADO = "REDACTED"
CAMPOS_CUERPO = ("seq", "tick", "tipo", "agente", "linaje",
                 "marca_procedencia", "datos", "hash_prev")
# Nombres de campo prohibidos en cualquier nivel: material de claves.
PROHIBIDOS_CLAVE = ("clave", "key", "secret", "secreto", "private")
# Nombres de campo de semilla: solo se toleran con el valor saneado.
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
    """Recorre TODO el payload (dicts, listas y escalares, a cualquier
    profundidad, incluidos los `datos` de cada asiento) buscando campos de
    semilla sin sanear o campos de material de claves. Devuelve la lista de
    rutas infractoras."""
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


# ---------- Ed25519 puro (RFC 8032), solo si falta `cryptography` ----------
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
    # (0) BARRIDO PROFUNDO — primero, antes que cualquier otra cosa.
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
