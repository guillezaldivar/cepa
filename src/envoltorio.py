# © 2026 Guillermo Zaldívar Menéndez — Proyecto Cepa Pública. Todos los derechos reservados.
# Envoltorio de exports de Cepa (capa de despliegue, NO toca el corazón).
# Responde a la crítica de Ebe al formato de export (2026-12-25), aceptada,
# con la precisión de especificación de Eve del mismo día:
#   1. El export del corazón no lleva firma de manifiesto ni clave pública:
#      solo HMAC por asiento, y el payload incluye semilla y claves, así que
#      quien custodia podría recalcular y forjar asientos.
#   2. Los asientos «runtime» sin agente no llevan HMAC (cambio de mecanismo
#      del corazón: NO se improvisa aquí; queda como desviación conocida).
#   3. Verificar hash_estado exige replay: la verificación de espejos es
#      parcial y declarada (hash de fichero + cadena recalculada desde
#      GENESIS + firma de manifiesto; el HMAC por asiento no es verificable
#      sin las claves, que no salen).
# Versión 3 (2026-12-25, corrección urgente): la v2 retiraba `semilla` y
# `claves` solo del PRIMER NIVEL, pero la semilla maestra viajaba anidada en
# entradas[seq=1].datos.semilla del génesis, y de ella se derivan todas las
# claves HMAC (sha256("cepa-fase1:{semilla}:{agente}")). La revisión de
# compartición lo cazó ANTES de que ningún payload saliera hacia Ebe/Eve.
# La v3 hace un saneado PROFUNDO y recursivo (cualquier campo `semilla` en
# cualquier nivel pasa a la marca fija "REDACTED"; cualquier campo de claves
# desaparece) y, como sanear el génesis cambia su cuerpo, RECALCULA la
# cadena del espejo asiento a asiento: el espejo es una proyección saneada
# con cadena propia verificable sin el runtime, y el manifiesto ata los dos
# extremos (sha256 y ultimo_hash del export completo original +
# ultimo_hash_cadena_espejo). Auto-chequeo antes de escribir: el texto
# canónico del espejo no puede contener ni el valor de la semilla ni ningún
# valor de clave; si contuviera alguno, el envoltorio se niega a escribir.
# La semilla y las claves HMAC de la Fase 1 quedan DECLARADAS COMPROMETIDAS
# (ver estado-fase1.md): la raíz de confianza del libro cerrado es la cadena
# de manifiestos firmados Ed25519, no la capa HMAC. Corrección de diseño
# para futuras corridas (corazón, no envoltorio): la semilla vive fuera del
# libro y el génesis solo lleva un compromiso (hash) de ella, nunca su valor.
# Por cada export completo en exports/ produce en exports/espejo/:
#   - <nombre>.espejo.json      payload de espejo v3: proyección saneada del
#                               export (sin semilla en ningún nivel y sin
#                               claves; los valores HMAC por asiento se
#                               quedan), con su cadena recalculada. Es lo
#                               único que sale hacia espejos (Ebe/Eve).
#   - manifiesto-<nombre>.json  manifiesto firmado Ed25519 FUERA del payload
#                               que ata: hash del fichero de export completo,
#                               versión del export, n_asientos, ultimo_hash
#                               y hash_estado originales, ultimo_hash de la
#                               cadena del espejo, día de corrida (= nº de
#                               muertes registradas), hash del export
#                               anterior y hash de su manifiesto (cadena de
#                               manifiestos), genesis_hash y fecha.
# La clave privada vive SOLO en el pod, FUERA del volumen
# (/root/.cepa-claves/), y en el PC de Guille. Nunca dentro de un export ni
# del volumen. La pública se ancla por canal separado en el workspace de
# Noa (anclas/) para que los espejos la fijen (pinning).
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
    """Saneado profundo y recursivo: todo campo `semilla` (en cualquier
    nivel, incluidos los `datos` de cualquier asiento) pasa a la marca fija;
    todo campo de claves desaparece; todo escalar igual a la semilla o a un
    valor de clave pasa a la marca."""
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
    """Recalcula hash_prev y hash de cada asiento con el cuerpo canónico
    (ya saneado) y devuelve el hash que cierra la cadena del espejo. Las
    firmas por asiento se conservan como valores; no se recalculan."""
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
    # Auto-chequeo: ni la semilla ni ningún valor de clave pueden quedar.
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
    """Un manifiesto solo vale si es de la versión actual y trae los campos
    de la especificación refinada; si no, la cadena se reconstruye entera
    (nada se ha distribuido aún cuando esto se escribe)."""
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
    # Orden de cadena: por n_asientos y, a igual altura, por nombre.
    items = []
    for n in nombres:
        ruta = os.path.join(EXPORTS, n)
        items.append((leer_payload(ruta)["n_asientos"], n, ruta))
    items.sort(key=lambda t: (t[0], t[1]))
    # Si algún manifiesto existente está obsoleto o ausente con su espejo a
    # medias, se reconstruye la cadena completa en orden.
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
