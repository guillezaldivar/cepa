# -*- coding: utf-8 -*-
"""
BATERÍA DE EQUIVALENCIA DE LA TIPIFICACIÓN HEREDADA (segundo
delta de cierre de P1a de PR-SN-10, punto D1 del fallo de Eve
sobre el primer delta). Sin ninguna llamada real y sin red: cada
caso se ejecuta DOS veces sobre el mismo escenario — una contra
la función heredada «llamar» de «jueces_sn9_comun.py» (la pieza
fijada en P1a §6, localizada por su huella y NO modificada, con
«urlopen» y la localización de la clave sustituidos en memoria)
y otra contra «llamar_sn10» de la pieza nueva — y se comprueba
que el tipo derivado por la pieza nueva coincide, caso a caso,
con el resultado de la heredada: devuelve (contenido, coste) =
COMPLETADA; levanta «SinRespuesta» = SIN_RESPUESTA; levanta
«RespuestaRecibida» = RESPUESTA_RECIBIDA. Cuando el tipo es
COMPLETADA se comprueba además que el contenido heredado y el
coste de la pieza nueva son los que la heredada devolvió.

Cinco casos del corpus (anotados «no_tipada» en la tabla:
cuerpo JSON que no es un objeto —una lista—, «content» como
lista de partes, «usage» como cadena, «content» numérico y
«content» como objeto) hacen que la función heredada levante
una excepción NO tipada (AttributeError): al leer «usage»
cuando no es un objeto, y al construir el asiento cuando el
«content» no es una cadena (la heredada lo tomaba tal cual y
«contenido.encode» revienta antes de la escritura). En esos
casos la respuesta llegó y no pudo devolverse ni asentarse
como completada: el tipo derivado es RESPUESTA_RECIBIDA,
conforme a la enumeración del fallo de Eve («la forma
choices/mensaje no permite extraer contenido textual o el
asiento no se puede escribir»). La batería registra el tipo
de la excepción no tipada y comprueba que es el anotado: la
equivalencia se demuestra sobre lo ejecutado, no se declara.

Delta de la preparación de PR-SN-11 (reparo R1 del fallo de
Eve sobre la preparación completa): el corpus gana los casos
con «fallo_asiento» sobre cada estado previo — sin clave,
fallo de transporte y HTTP no-200 (SIN_RESPUESTA, que la
heredada levanta antes de intentar asiento alguno: el fallo
de escritura no lo reclasifica) y cuerpo no JSON y coste
ilegible (RESPUESTA_RECIBIDA, que se conserva) — además del
caso ya presente de la degradación legítima: todo válido con
fallo de escritura, COMPLETADA → RESPUESTA_RECIBIDA.
"""
import hashlib
import http.client
import io
import json
import os
import sys
import tempfile
import urllib.error
import urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)

import llamada_sn10

# la pieza heredada fijada en P1a §6: se localiza en el
# expediente de SN-9 y se verifica por su huella antes de usarla
HUELLA_HEREDADA = "f10d564cf8c58b01558fa466f87fd11588b1b16318a" \
                  "17cae3845d1a00331c85c"
_ruta_heredada = None
for _rel in (os.path.join("..", "..", "..", "corrida-senal-nueva-9",
                          "preparacion", "jueces_sn9_comun.py"),
             os.path.join("..", "..", "corrida-senal-nueva-9",
                          "preparacion", "jueces_sn9_comun.py")):
    _cand = os.path.normpath(os.path.join(BASE, _rel))
    if os.path.exists(_cand):
        _ruta_heredada = _cand
        break
assert _ruta_heredada, "no se localiza jueces_sn9_comun.py"
with open(_ruta_heredada, "rb") as _f:
    assert hashlib.sha256(_f.read()).hexdigest() == \
        HUELLA_HEREDADA, "la huella de la pieza heredada no es la fijada"
sys.path.insert(0, os.path.dirname(_ruta_heredada))
import jueces_sn9_comun as heredada

IDENT = {"id": "org/modelo-x", "endpoint_tag": "prov/fp8"}
PROMPT = "prompt de prueba"
CLAVE = "sk-or-" + "x" * 24
CLAVES_CLASIFICADOR = {"transporte_error", "http_status",
                       "error_proveedor", "completada",
                       "finish_reason", "contenido", "razonamiento"}


def J(obj):
    return json.dumps(obj).encode("utf-8")


def doc_ok(**kw):
    d = {"choices": [{"message": {"content": '{"respuestas": []}'},
                      "finish_reason": "stop"}],
         "usage": {"cost": 0.001}}
    d.update(kw)
    return d


def sin_finish(**kw):
    d = {"choices": [{"message": {"content": '{"respuestas": []}'}}],
         "usage": {"cost": 0.001}}
    d.update(kw)
    return d


# escenario: (clave, transporte, status, cuerpo, fallo_asiento)
#   transporte: "ok" | "error" | "interrumpida"
#   status/cuerpo: lo que el transporte entrega en "ok"
CASOS = [
    ("sin clave localizable: la llamada no sale",
     dict(clave=False, transporte="ok", status=200,
          cuerpo=J(doc_ok()), fallo_asiento=False),
     "SIN_RESPUESTA", None),
    ("fallo de transporte antes de recibir cuerpo",
     dict(clave=True, transporte="error", status=None,
          cuerpo=b"", fallo_asiento=False),
     "SIN_RESPUESTA", None),
    ("HTTP 500 con cuerpo JSON de error",
     dict(clave=True, transporte="ok", status=500,
          cuerpo=J({"error": {"message": "boom", "code": 500}}),
          fallo_asiento=False),
     "SIN_RESPUESTA", None),
    ("HTTP 429 con cuerpo JSON de error",
     dict(clave=True, transporte="ok", status=429,
          cuerpo=J({"error": {"message": "rate", "code": 429}}),
          fallo_asiento=False),
     "SIN_RESPUESTA", None),
    ("HTTP 404 con cuerpo no JSON",
     dict(clave=True, transporte="ok", status=404,
          cuerpo=b"not found", fallo_asiento=False),
     "SIN_RESPUESTA", None),
    ("lectura del cuerpo interrumpida a mitad (HTTP 200)",
     dict(clave=True, transporte="interrumpida", status=200,
          cuerpo=J(doc_ok()), fallo_asiento=False),
     "SIN_RESPUESTA", None),
    ("HTTP 200 con cuerpo no JSON",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=b"esto no es json", fallo_asiento=False),
     "RESPUESTA_RECIBIDA", None),
    ("HTTP 200 con cuerpo JSON que no es un objeto (una lista)",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=b"[1, 2, 3]", fallo_asiento=False),
     "RESPUESTA_RECIBIDA", "AttributeError"),
    ("HTTP 200 sin «usage»",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=J({"choices": [{"message": {"content": "x"},
                                 "finish_reason": "stop"}]}),
          fallo_asiento=False),
     "RESPUESTA_RECIBIDA", None),
    ("HTTP 200 con «usage» sin «cost»",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=J(doc_ok(usage={"total_tokens": 10})),
          fallo_asiento=False),
     "RESPUESTA_RECIBIDA", None),
    ("HTTP 200 con «usage.cost» no numérico",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=J(doc_ok(usage={"cost": "abc"})),
          fallo_asiento=False),
     "RESPUESTA_RECIBIDA", None),
    ("D1.1 — contenido válido y coste ilegible (sin «usage»): "
     "la heredada levanta RespuestaRecibida",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=J({"choices": [{"message": {
              "content": '{"respuestas": []}'},
              "finish_reason": "stop"}]}), fallo_asiento=False),
     "RESPUESTA_RECIBIDA", None),
    ("HTTP 200 completada canónica (contenido, coste, "
     "finish_reason)",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=J(doc_ok()), fallo_asiento=False),
     "COMPLETADA", None),
    ("D1.2 — sin «finish_reason», contenido y coste válidos: "
     "la heredada devuelve el contenido",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=J(sin_finish()), fallo_asiento=False),
     "COMPLETADA", None),
    ("D1.2 — con campo «error», contenido y coste válidos: "
     "la heredada devuelve el contenido",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=J(doc_ok(error={"message": "aviso", "code": 0})),
          fallo_asiento=False),
     "COMPLETADA", None),
    ("con campo «error» y sin choices, coste válido",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=J({"error": {"message": "boom"},
                    "usage": {"cost": 0.001}}), fallo_asiento=False),
     "RESPUESTA_RECIBIDA", None),
    ("choices vacío, coste válido",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=J({"choices": [], "usage": {"cost": 0.001}}),
          fallo_asiento=False),
     "RESPUESTA_RECIBIDA", None),
    ("choices[0] sin «message», coste válido",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=J({"choices": [{"finish_reason": "stop"}],
                    "usage": {"cost": 0.001}}), fallo_asiento=False),
     "RESPUESTA_RECIBIDA", None),
    ("message sin «content», coste válido: la heredada "
     "devuelve la cadena vacía",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=J({"choices": [{"message": {},
                                 "finish_reason": "stop"}],
                    "usage": {"cost": 0.001}}), fallo_asiento=False),
     "COMPLETADA", None),
    ("content null, coste válido: la heredada devuelve la "
     "cadena vacía",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=J({"choices": [{"message": {"content": None},
                                 "finish_reason": "stop"}],
                    "usage": {"cost": 0.001}}), fallo_asiento=False),
     "COMPLETADA", None),
    ("content cadena vacía, coste válido",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=J({"choices": [{"message": {"content": ""},
                                 "finish_reason": "stop"}],
                    "usage": {"cost": 0.001}}), fallo_asiento=False),
     "COMPLETADA", None),
    ("D1.3 — content como lista de partes con texto, coste "
     "válido: la heredada no lo devuelve como completada",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=J({"choices": [{"message": {"content": [
              {"type": "text", "text": "hola"}]},
              "finish_reason": "stop"}], "usage": {"cost": 0.001}}),
          fallo_asiento=False),
     "RESPUESTA_RECIBIDA", "AttributeError"),
    ("content lista vacía, coste válido: la heredada devuelve "
     "la cadena vacía",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=J({"choices": [{"message": {"content": []},
                                 "finish_reason": "stop"}],
                    "usage": {"cost": 0.001}}), fallo_asiento=False),
     "COMPLETADA", None),
    ("solo razonamiento (content ausente), coste válido: la "
     "heredada devuelve la cadena vacía",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=J({"choices": [{"message": {
              "reasoning": "pienso..."}, "finish_reason": "stop"}],
              "usage": {"cost": 0.001}}), fallo_asiento=False),
     "COMPLETADA", None),
    ("finish_reason «length» con contenido y coste válidos: "
     "la heredada no mira el finish_reason",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=J({"choices": [{"message": {
              "content": '{"respuestas": []}'},
              "finish_reason": "length"}], "usage": {"cost": 0.001}}),
          fallo_asiento=False),
     "COMPLETADA", None),
    ("todo válido pero el asiento de gasto no se puede "
     "escribir: la heredada levanta RespuestaRecibida",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=J(doc_ok()), fallo_asiento=True),
     "RESPUESTA_RECIBIDA", None),
    ("R1 — fallo de escritura sin clave localizable: la "
     "heredada levanta SinRespuesta antes de asiento alguno y "
     "el fallo de escritura no reclasifica",
     dict(clave=False, transporte="ok", status=200,
          cuerpo=J(doc_ok()), fallo_asiento=True),
     "SIN_RESPUESTA", None),
    ("R1 — fallo de escritura con fallo de transporte: "
     "SIN_RESPUESTA se conserva",
     dict(clave=True, transporte="error", status=None,
          cuerpo=b"", fallo_asiento=True),
     "SIN_RESPUESTA", None),
    ("R1 — fallo de escritura con HTTP 500: SIN_RESPUESTA se "
     "conserva",
     dict(clave=True, transporte="ok", status=500,
          cuerpo=J({"error": {"message": "boom", "code": 500}}),
          fallo_asiento=True),
     "SIN_RESPUESTA", None),
    ("R1 — fallo de escritura con cuerpo no JSON (HTTP 200): "
     "RESPUESTA_RECIBIDA se conserva",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=b"esto no es json", fallo_asiento=True),
     "RESPUESTA_RECIBIDA", None),
    ("R1 — fallo de escritura con coste ilegible (HTTP 200 "
     "sin «usage»): RESPUESTA_RECIBIDA se conserva",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=J({"choices": [{"message": {
              "content": '{"respuestas": []}'},
              "finish_reason": "stop"}]}), fallo_asiento=True),
     "RESPUESTA_RECIBIDA", None),
    ("coste como cadena numérica: legible en ambas",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=J(doc_ok(usage={"cost": "0.00125"})),
          fallo_asiento=False),
     "COMPLETADA", None),
    ("coste cero: legible en ambas",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=J(doc_ok(usage={"cost": 0})), fallo_asiento=False),
     "COMPLETADA", None),
    ("message como cadena (no objeto), coste válido",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=J({"choices": [{"message": "texto",
                                 "finish_reason": "stop"}],
                    "usage": {"cost": 0.001}}), fallo_asiento=False),
     "RESPUESTA_RECIBIDA", None),
    ("«usage» como cadena (no objeto), choices válidos",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=J({"choices": [{"message": {"content": "x"},
                                 "finish_reason": "stop"}],
                    "usage": "cadena"}), fallo_asiento=False),
     "RESPUESTA_RECIBIDA", "AttributeError"),
    ("campo «error» y coste ilegible, contenido válido: el "
     "coste manda, RespuestaRecibida en ambas",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=J({"error": {"message": "boom"},
                    "choices": [{"message": {"content": "x"},
                                 "finish_reason": "stop"}]}),
          fallo_asiento=False),
     "RESPUESTA_RECIBIDA", None),
    ("HTTP 200 con cuerpo vacío",
     dict(clave=True, transporte="ok", status=200, cuerpo=b"",
          fallo_asiento=False),
     "RESPUESTA_RECIBIDA", None),
    ("content numérico (42), coste válido: la heredada no "
     "puede construir el asiento",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=J({"choices": [{"message": {"content": 42},
                                 "finish_reason": "stop"}],
                    "usage": {"cost": 0.001}}), fallo_asiento=False),
     "RESPUESTA_RECIBIDA", "AttributeError"),
    ("content como objeto, coste válido: la heredada no puede "
     "construir el asiento",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=J({"choices": [{"message": {
              "content": {"texto": "x"}}, "finish_reason": "stop"}],
              "usage": {"cost": 0.001}}), fallo_asiento=False),
     "RESPUESTA_RECIBIDA", "AttributeError"),
    ("content False, coste válido: la heredada devuelve la "
     "cadena vacía",
     dict(clave=True, transporte="ok", status=200,
          cuerpo=J({"choices": [{"message": {"content": False},
                                 "finish_reason": "stop"}],
                    "usage": {"cost": 0.001}}), fallo_asiento=False),
     "COMPLETADA", None),
]


class _Resp:
    def __init__(self, cuerpo=None, exc=None):
        self._cuerpo = cuerpo
        self._exc = exc

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def read(self):
        if self._exc is not None:
            raise self._exc
        return self._cuerpo


def _urlopen_para(esc):
    def falso(req, timeout=None):
        if esc["transporte"] == "error":
            raise urllib.error.URLError("timed out")
        if esc["transporte"] == "interrumpida":
            parcial = esc["cuerpo"][:30]
            raise_exc = http.client.IncompleteRead(
                parcial, len(esc["cuerpo"]))
            return _Resp(exc=raise_exc)
        if esc["status"] != 200:
            raise urllib.error.HTTPError(
                llamada_sn10.URL, esc["status"], "error", None,
                io.BytesIO(esc["cuerpo"]))
        return _Resp(cuerpo=esc["cuerpo"])
    return falso


def _transporte_para(esc, invocado):
    def t(req, timeout):
        invocado["si"] = True
        if esc["transporte"] == "error":
            return None, b"", "fallo de transporte: " \
                              "URLError('timed out')"
        if esc["transporte"] == "interrumpida":
            return 200, esc["cuerpo"][:30], \
                "lectura del cuerpo interrumpida: " \
                "IncompleteRead(parcial)"
        return esc["status"], esc["cuerpo"], None
    return t


def correr_heredada(esc, carpeta_buena, carpeta_mala):
    """Ejecuta la función heredada sobre el escenario. Devuelve
    (clase, contenido, coste, excepcion_no_tipada)."""
    carpeta = carpeta_mala if esc["fallo_asiento"] else carpeta_buena
    original_clave = heredada._obtener_clave
    original_urlopen = urllib.request.urlopen
    heredada._obtener_clave = \
        (lambda: CLAVE) if esc["clave"] else (lambda: None)
    urllib.request.urlopen = _urlopen_para(esc)
    try:
        contenido, coste = heredada.llamar(
            IDENT["id"], PROMPT, "equivalencia", carpeta, 30)
        return "COMPLETADA", contenido, coste, None
    except heredada.SinRespuesta:
        return "SIN_RESPUESTA", None, None, None
    except heredada.RespuestaRecibida:
        return "RESPUESTA_RECIBIDA", None, None, None
    except Exception as e:
        return "NO_TIPADA", None, None, type(e).__name__
    finally:
        heredada._obtener_clave = original_clave
        urllib.request.urlopen = original_urlopen


def correr_nueva(esc, carpeta_mala):
    """Ejecuta la pieza nueva sobre el mismo escenario. Devuelve
    el registro íntegro."""
    invocado = {}
    carpeta = carpeta_mala if esc["fallo_asiento"] else None
    rc, reg = llamada_sn10.llamar_sn10(
        IDENT, PROMPT, "equivalencia", carpeta, 30,
        _clave=CLAVE if esc["clave"] else "",
        _transporte=_transporte_para(esc, invocado))
    assert set(rc) == CLAVES_CLASIFICADOR, rc
    if not esc["clave"]:
        assert "si" not in invocado, "sin clave no debe salir"
    return reg


def main():
    tmp = tempfile.mkdtemp(prefix="equiv-sn9-")
    carpeta_mala = os.path.join(tmp, "fichero-no-carpeta")
    with open(carpeta_mala, "w") as f:
        f.write("ocupa el nombre que usaran las carpetas malas")
    carpeta_buena = os.path.join(tmp, "gasto")
    os.makedirs(carpeta_buena, exist_ok=True)
    fallos = []
    for nombre, esc, esperado, no_tipada in CASOS:
        try:
            clase_h, cont_h, coste_h, exc_h = correr_heredada(
                esc, carpeta_buena, carpeta_mala)
            if clase_h == "NO_TIPADA":
                assert no_tipada is not None and exc_h == no_tipada, \
                    ("excepcion no tipada no anotada", exc_h)
                clase_h = esperado
            else:
                assert no_tipada is None, \
                    ("se anoto no tipada y no lo fue", clase_h)
            reg = correr_nueva(esc, carpeta_mala)
            tipo_n = reg["tipo_heredado_sn9"]
            assert tipo_n == clase_h == esperado, \
                (tipo_n, clase_h, esperado)
            if esperado == "COMPLETADA":
                assert reg["contenido_heredado_sn9"] == cont_h, \
                    (reg["contenido_heredado_sn9"], cont_h)
                assert reg["coste_usd"] == coste_h, \
                    (reg["coste_usd"], coste_h)
            else:
                assert reg["contenido_heredado_sn9"] is None, reg
        except Exception as e:
            fallos.append((nombre, repr(e)))
    print("bateria_equivalencia_sn9: %d/%d casos equivalentes"
          % (len(CASOS) - len(fallos), len(CASOS)))
    for nombre, e in fallos:
        print("FALLO:", nombre, "->", e)
    return 1 if fallos else 0


if __name__ == "__main__":
    raise SystemExit(main())
