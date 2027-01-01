# -*- coding: utf-8 -*-
"""
CAPA DE LLAMADA DE PR-SN-10 (delta de cierre de P1a, reparo R1 del
fallo de Eve sobre P1a; versión del SEGUNDO delta de cierre, punto
D1 del fallo de Eve sobre el primer delta: la única diferencia
contra la versión del primer delta es la derivación del tipo
heredado para el juicio, que ahora reproduce la tipificación de
SN-9 caso a caso — ver la sección TIPIFICACIÓN al final de esta
cabecera —; todo lo demás, byte a byte lo del primer delta).
Pieza NUEVA de este ciclo, fijada por su huella en el paquete del
segundo delta. Es la capa de llamada que se usará en la
cualificación (P2) y en el juicio de PR-SN-10, idéntica en ambos,
en sustitución declarada de la función «llamar» de la pieza
heredada «jueces_sn9_comun.py»: aquella función NO se usa en este
ciclo ni se modifica — sus bytes quedan como se fijaron en P1a §6
y de ella se siguen usando, sin tocarlos, «construir_prompt»,
«parsear» y el control de presupuesto «Presupuesto» —. Lo que
esta pieza sustituye es solo el transporte y el registro, porque
la función heredada no enviaba la restricción de proveedor y no
preservaba el registro crudo que el clasificador T/V de §3.6
necesita.

Versión del delta de la preparación de PR-SN-11 (reparo R1 del
fallo de Eve sobre la preparación completa, raíz
«f5422d11081b273d21821db40f522df0a7fbfd915a543183b443b9e688e8d69e»):
la única diferencia contra la versión del segundo delta es la
degradación por fallo de escritura del registro/asiento — ahora
solo convierte «COMPLETADA» en «RESPUESTA_RECIBIDA» y conserva
el tipo de los intentos ya «SIN_RESPUESTA» o ya
«RESPUESTA_RECIBIDA», porque la heredada levantaba
«SinRespuesta» antes de intentar asiento alguno y sus
«RespuestaRecibida» anteriores tampoco pasaban por la escritura
(ver la sección TIPIFICACIÓN, corregida en el mismo punto). La
batería de equivalencia gana los casos de fallo de escritura
sobre cada estado previo. Nada más cambia: cuerpo exacto,
registro íntegro y correspondencia con el clasificador quedan
byte a byte como estaban.

CUERPO EXACTO DE CADA LLAMADA (sin excepción; lo verifica la
batería): POST https://openrouter.ai/api/v1/chat/completions, sin
streaming, con el cuerpo JSON:
    {"model": <id de catálogo fijado del candidato>,
     "messages": [{"role": "user", "content": <prompt, cadena de
                   texto y nada más que texto>}],
     "temperature": 0,
     "max_tokens": 4000,
     "usage": {"include": true},
     "provider": {"only": [<tag del endpoint fijado>],
                  "allow_fallbacks": false}}
Ningún otro campo viaja: ni herramientas, ni parámetros de
búsqueda, ni «modalities», ni partes de contenido que no sean
texto. La cabecera de autorización se construye en memoria y NUNCA
se escribe en ningún registro.

REGISTRO ÍNTEGRO POR INTENTO. Cada intento — la llamada inicial y,
si lo hay, el rescate — produce un registro completo que se anexa
como una línea JSON a «registro-llamadas-sn10.jsonl» de la carpeta
de trabajo y se devuelve al llamante. El registro conserva: el
cuerpo exacto enviado (sin la cabecera de autorización), la huella
del prompt, el estado HTTP, el error de transporte si lo hubo, el
cuerpo crudo de respuesta ÍNTEGRO (en base64, con su huella SHA-256
y su tamaño en bytes, más una vista de texto con reemplazo para
lectura), el cuerpo parseado si es JSON, el campo de error del
proveedor verbatim, el «usage» verbatim, el coste legible si lo
hay, y los campos extraídos. Ambos intentos de un rescate quedan
registrados íntegros, cada uno con su línea. Además se anexa una
línea a «gasto-sn10.jsonl» con el asiento de gasto del intento:
propósito, modelo, tag, estado HTTP, error del proveedor,
finish_reason, coste (número o null con su marca de legibilidad)
y huellas. Ningún coste se inventa: si «usage.cost» no viene o no
es numérico, el asiento lleva null y «coste_legible»: false.

CORRESPONDENCIA RESPUESTA REAL → REGISTRO DEL CLASIFICADOR.
El registro del clasificador es el dict con las siete claves que
consume «clasificar_respuesta_cruda» (§3.6, pieza fijada en P1a y
NO modificada por este delta). Se construye así, sin ambigüedad:

- «transporte_error»: None si se recibió un cuerpo completo
  (también cuando el cuerpo es el de un error HTTP: un HTTPError
  es una respuesta recibida y su cuerpo se lee entero). Es el
  texto repr de la excepción si: no hay clave localizable (la
  llamada no sale), falla la conexión o el tiempo se agota antes
  de recibir cuerpo, o la lectura del cuerpo se interrumpe a
  mitad (el cuerpo parcial, si lo hay, se conserva igualmente en
  el registro íntegro).
- «http_status»: el estado HTTP de la respuesta (el del objeto de
  respuesta o el código del HTTPError); None si no se obtuvo
  ningún objeto de respuesta.
- «error_proveedor»: si el cuerpo parsea como JSON y su campo
  superior «error» existe y no es None, ese valor verbatim; en
  cualquier otro caso, None. (Cubre el error del proveedor con
  HTTP 200 y el cuerpo de error de un HTTP no-2xx.)
- «completada»: True si y solo si el cuerpo parsea como JSON, no
  hay campo de error (ausente o None), «choices» es una lista no
  vacía y su primer elemento trae la clave «finish_reason»
  presente. False en cualquier otro caso (cuerpo no JSON, error
  presente, sin choices, sin finish_reason).
- «finish_reason»: si el cuerpo parsea como JSON y «choices» es
  una lista no vacía cuyo primer elemento es un dict, el valor de
  su «finish_reason» (puede ser None si la clave falta o vale
  null); en cualquier otro caso, None.
- «contenido»: del primer choice, su «message». Si «message» no
  es un dict, None. Si «content» es una cadena, ella verbatim
  (incluida la cadena vacía: no se convierte nada). Si «content»
  es None o la clave falta, None. Si «content» es una lista de
  partes, la concatenación de los «text» de las partes con
  «type» == "text" y «text» cadena; si ninguna parte aporta
  texto, None y la marca «contenido_no_textual»: true en el
  registro íntegro. Si «content» es de cualquier otro tipo, None
  y la misma marca.
- «razonamiento»: del mismo «message»: «reasoning» si es una
  cadena no nula; si no, «reasoning_content» si es una cadena no
  nula; si no, None. El razonamiento nunca se copia a
  «contenido».

El coste se extrae AL FINAL y por separado: nunca es condición
para extraer el contenido ni para clasificar. «coste_usd» es
float(usage.cost) si «usage» es un dict y su «cost» parsea como
número; si no, None con «coste_legible»: false.

TIPIFICACIÓN HEREDADA DE SN-9 (solo para el juicio, §10). La
regla de sustitución del juicio es la tipada de SN-9 y gobierna
por herencia; para que su aplicación no dependa de código no
fijado, esta pieza deriva del mismo registro íntegro el tipo
heredado reproduciendo CASO A CASO lo que hacía «llamar» de
«jueces_sn9_comun.py» (la correspondencia que el primer delta
declaró y no reprodujo; este segundo delta la corrige — punto D1
del fallo de Eve sobre el primer delta —). La función heredada
devolvía (contenido, coste) o levantaba una de sus dos
excepciones tipadas, en este orden exacto de comprobaciones:

- Sin clave, o cualquier excepción de «urlopen» o de la lectura
  del cuerpo — incluido el HTTPError que urllib levanta para
  cualquier estado no-200 —: «SinRespuesta». Derivación:
  «SIN_RESPUESTA» si hubo error de transporte (incluida la
  lectura interrumpida y la ausencia de clave) o el estado HTTP
  no es 200.
- Con cuerpo recibido (HTTP 200, lectura completa), cualquier
  fallo posterior es «RespuestaRecibida», en este orden: el
  cuerpo no parsea como un objeto JSON utilizable; el coste no
  es legible — la heredada extraía «float(usage.cost)» ANTES de
  mirar el contenido y levantaba «RespuestaRecibida» si no era
  legible, aunque el contenido fuera válido: una respuesta con
  contenido válido y coste ilegible NO es completada y NO se
  sustituye —; la forma choices/mensaje no permite extraer el
  contenido (sin choices, lista vacía, mensaje que no es un
  objeto, o un «content» no textual con valor — lista de partes,
  objeto, número —: la heredada lo tomaba tal cual con «or ""» y
  reventaba al construir el asiento, sin devolver contenido);
  o el asiento de gasto no se puede escribir tras recibir el
  contenido — solo cuando el caso, sin ese fallo, sería
  «COMPLETADA»: la heredada levantaba «SinRespuesta» antes de
  intentar asiento alguno, así que un fallo de escritura no
  reclasifica un «SIN_RESPUESTA», y un caso ya
  «RESPUESTA_RECIBIDA» por los motivos anteriores lo sigue
  siendo tras el fallo —. Derivación: «RESPUESTA_RECIBIDA» en
  todos esos casos.
- Solo si el coste era legible y el contenido se extraía y el
  asiento se escribía, la heredada devolvía (contenido, coste):
  «COMPLETADA». La heredada NO miraba «finish_reason» (sin él,
  con contenido y coste válidos, devolvía el contenido) ni el
  campo «error» del cuerpo (presente, con contenido y coste
  válidos, devolvía el contenido igualmente), y NO concatenaba
  partes: el «content» en cadena se devuelve verbatim y el
  «content» nulo, ausente o falso se devuelve como cadena vacía.
  Derivación: «COMPLETADA» solo en ese caso, y el registro lleva
  además «contenido_heredado_sn9» con el contenido que la
  heredada habría devuelto (la cadena verbatim, o la cadena
  vacía en los casos de arriba; None cuando el tipo no es
  COMPLETADA).

Este tipo NO es el campo «completada» del registro del
clasificador: aquel es una clave del clasificador T/V de la
cualificación (que exige «finish_reason» presente y ausencia de
error, y concatena las partes de texto), queda como está y no
se toca. La equivalencia de esta derivación con la función
heredada se demuestra ejecutando ambas sobre el mismo corpus de
casos en «bateria_equivalencia_sn9.py», no solo declarándola.

La clave de OpenRouter vive en el PC y no sale de él: se localiza
como en la familia (variable de entorno, fichero señalado por
entorno, o barrido acotado de ficheros pequeños de HOME y
Documents), se usa en memoria y no se copia a ningún fichero ni
registro de esta pieza.
"""
import base64
import hashlib
import json
import os
import re as _re
import time
import urllib.error
import urllib.request

URL = "https://openrouter.ai/api/v1/chat/completions"
MAX_TOKENS_SALIDA = 4000
TEMPERATURA = 0

_KEY_RE = _re.compile(rb"sk-or-[A-Za-z0-9_\-]{20,}")
_EXTS = (".txt", ".json", ".md", ".env", ".cfg", ".ini")
_SKIP = {"AppData", "node_modules", "__pycache__", ".git", ".ollama",
         ".cache", ".conda"}


def _obtener_clave():
    """Localiza la clave en el PC, como en la familia (la pieza
    heredada «jueces_sn9_comun.py», delta 2 Q4/Q5 de SN-9): entorno
    o barrido acotado. Solo vive en memoria."""
    for nombre in ("OPENROUTER_API_KEY", "OPENROUTER_KEY"):
        v = os.environ.get(nombre)
        if v and v.startswith("sk-or-"):
            return v.strip()
    c = os.environ.get("CEPA_OPENROUTER_KEY_FILE")
    if c and os.path.exists(c):
        with open(c, encoding="utf-8") as f:
            return f.read().strip()
    home = os.path.expanduser("~")
    raices = [home]
    docs = os.path.join(home, "Documents")
    if os.path.isdir(docs):
        raices.append(docs)
    for raiz in raices:
        for dirpath, dirnames, filenames in os.walk(raiz):
            dirnames[:] = [d for d in dirnames
                           if d not in _SKIP and not d.startswith(".")]
            if dirpath[len(raiz):].count(os.sep) > 4:
                dirnames[:] = []
                continue
            for fn in filenames:
                if os.path.splitext(fn)[1].lower() not in _EXTS:
                    continue
                p = os.path.join(dirpath, fn)
                try:
                    if os.path.getsize(p) > 2_000_000:
                        continue
                    with open(p, "rb") as f:
                        m = _KEY_RE.search(f.read())
                    if m:
                        return m.group(0).decode()
                except Exception:
                    continue
    return None


def construir_cuerpo(identidad, prompt):
    """El cuerpo exacto de la llamada. «identidad» es el registro
    de identidad operativa fijada del candidato: «id» (el id de
    catálogo fijado: lo que va en «model») y «endpoint_tag» (el
    tag del endpoint fijado: lo que va en «provider.only»)."""
    return {"model": identidad["id"],
            "messages": [{"role": "user", "content": prompt}],
            "temperature": TEMPERATURA,
            "max_tokens": MAX_TOKENS_SALIDA,
            "usage": {"include": True},
            "provider": {"only": [identidad["endpoint_tag"]],
                         "allow_fallbacks": False}}


def _transporte_real(req, timeout):
    """Transporte por defecto (urllib). Devuelve la terna
    (http_status, cuerpo_bytes, transporte_error) aplicando la
    correspondencia declarada: un HTTPError ES una respuesta
    recibida y su cuerpo se lee entero; una lectura interrumpida
    conserva el cuerpo parcial y marca el error de transporte."""
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            estado = r.status
            try:
                return estado, r.read(), None
            except Exception as e:
                parcial = getattr(e, "partial", None) or b""
                return estado, parcial, \
                    "lectura del cuerpo interrumpida: %r" % (e,)
    except urllib.error.HTTPError as e:
        try:
            return e.code, e.read(), None
        except Exception as e2:
            return e.code, b"", \
                "lectura del cuerpo de error interrumpida: %r" % (e2,)
    except Exception as e:
        return None, b"", "fallo de transporte: %r" % (e,)


def _derivar_tipo_heredado(http_status, transporte_error, doc,
                           coste_legible):
    """Reproduce, caso a caso, la tipificación de «llamar» de
    «jueces_sn9_comun.py» sobre el registro de un intento (ver la
    sección TIPIFICACIÓN de la cabecera). «doc» es el cuerpo
    parseado si es un objeto JSON, o None. Devuelve la pareja
    (tipo, contenido_heredado): el contenido que la función
    heredada habría devuelto cuando el tipo es «COMPLETADA»;
    None en cualquier otro caso."""
    if transporte_error is not None or http_status != 200:
        # sin clave, fallo de transporte o de lectura, o HTTP
        # no-200 (la heredada: SinRespuesta, vía urlopen)
        return "SIN_RESPUESTA", None
    if doc is None:
        # el cuerpo llegó pero no es un objeto JSON utilizable
        return "RESPUESTA_RECIBIDA", None
    if not coste_legible:
        # la heredada exigía float(usage.cost) ANTES de extraer
        # el contenido: coste ilegible = RespuestaRecibida
        return "RESPUESTA_RECIBIDA", None
    try:
        crudo = doc["choices"][0]["message"].get("content")
    except Exception:
        # sin la forma choices/mensaje esperada
        return "RESPUESTA_RECIBIDA", None
    if isinstance(crudo, str):
        return "COMPLETADA", crudo
    if crudo is None:
        # la heredada devolvía "" («or ""» sobre None)
        return "COMPLETADA", ""
    if crudo:
        # contenido no textual con valor (lista de partes,
        # objeto, número): la heredada no podía construir el
        # asiento con él y no devolvía contenido
        return "RESPUESTA_RECIBIDA", None
    # contenido falso no textual (0, False, lista u objeto
    # vacíos): la heredada devolvía "" por el mismo «or ""»
    return "COMPLETADA", ""


def _extraer(http_status, cuerpo_bytes, transporte_error):
    """Aplica la correspondencia declarada y devuelve el dict de
    extracción completo (del que se deriva el registro del
    clasificador y el tipo heredado)."""
    texto = cuerpo_bytes.decode("utf-8", errors="replace")
    doc = None
    parseado = None
    es_json = False
    if cuerpo_bytes:
        try:
            parseado = json.loads(texto)
            es_json = isinstance(parseado, dict)
            doc = parseado if es_json else None
        except Exception:
            parseado = None
            doc = None
    error_proveedor = None
    if es_json and doc.get("error") is not None:
        error_proveedor = doc.get("error")
    finish_reason = None
    contenido = None
    razonamiento = None
    contenido_no_textual = False
    hay_choice = False
    if es_json:
        choices = doc.get("choices")
        if isinstance(choices, list) and choices \
                and isinstance(choices[0], dict):
            hay_choice = True
            finish_reason = choices[0].get("finish_reason")
            msg = choices[0].get("message")
            if isinstance(msg, dict):
                c = msg.get("content")
                if isinstance(c, str):
                    contenido = c
                elif isinstance(c, list):
                    partes = [p.get("text") for p in c
                              if isinstance(p, dict)
                              and p.get("type") == "text"
                              and isinstance(p.get("text"), str)]
                    if partes:
                        contenido = "".join(partes)
                    else:
                        contenido_no_textual = True
                elif c is not None:
                    contenido_no_textual = True
                r = msg.get("reasoning")
                if not isinstance(r, str):
                    r = msg.get("reasoning_content")
                if isinstance(r, str):
                    razonamiento = r
    completada = bool(
        es_json and error_proveedor is None and hay_choice
        and isinstance(doc.get("choices")[0], dict)
        and "finish_reason" in doc.get("choices")[0])
    coste = None
    coste_legible = False
    usage = doc.get("usage") if es_json else None
    if isinstance(usage, dict) and usage.get("cost") is not None:
        try:
            coste = float(usage.get("cost"))
            coste_legible = True
        except (TypeError, ValueError):
            coste = None
    registro_clasificador = {
        "transporte_error": transporte_error,
        "http_status": http_status,
        "error_proveedor": error_proveedor,
        "completada": completada,
        "finish_reason": finish_reason,
        "contenido": contenido,
        "razonamiento": razonamiento}
    tipo_heredado, contenido_heredado = _derivar_tipo_heredado(
        http_status, transporte_error, doc, coste_legible)
    return {
        "http_status": http_status,
        "transporte_error": transporte_error,
        "cuerpo_crudo_b64": base64.b64encode(
            cuerpo_bytes).decode("ascii"),
        "cuerpo_crudo_bytes": len(cuerpo_bytes),
        "cuerpo_crudo_sha256": hashlib.sha256(
            cuerpo_bytes).hexdigest(),
        "cuerpo_crudo_texto": texto,
        "cuerpo_json": doc if es_json else parseado,
        "error_proveedor": error_proveedor,
        "usage": usage if isinstance(usage, dict) else None,
        "coste_usd": coste,
        "coste_legible": coste_legible,
        "completada": completada,
        "finish_reason": finish_reason,
        "contenido": contenido,
        "razonamiento": razonamiento,
        "contenido_no_textual": contenido_no_textual,
        "tipo_heredado_sn9": tipo_heredado,
        "contenido_heredado_sn9": contenido_heredado,
        "registro_clasificador": registro_clasificador}


def llamar_sn10(identidad, prompt, proposito, carpeta_registro=None,
               timeout=300, _clave=None, _transporte=None):
    """Hace UNA llamada con el cuerpo exacto y devuelve
    (registro_clasificador, registro_integro). Si «carpeta_registro»
    se da, anexa el registro íntegro a «registro-llamadas-sn10.jsonl»
    y el asiento a «gasto-sn10.jsonl» de esa carpeta. Los parámetros
    con guion bajo son el punto de inyección de la batería fuera de
    línea; en producción no se pasan."""
    cuerpo = construir_cuerpo(identidad, prompt)
    t0 = time.time()
    clave = _clave if _clave is not None else _obtener_clave()
    if not clave:
        http_status, cuerpo_bytes, transporte_error = None, b"", (
            "sin clave de OpenRouter localizable en el PC: "
            "la llamada no salio, no hubo respuesta")
    else:
        req = urllib.request.Request(
            URL, data=json.dumps(cuerpo).encode("utf-8"),
            headers={"Authorization": "Bearer " + clave,
                     "Content-Type": "application/json"})
        transporte = _transporte if _transporte is not None \
            else _transporte_real
        http_status, cuerpo_bytes, transporte_error = transporte(
            req, timeout)
    ext = _extraer(http_status, cuerpo_bytes, transporte_error)
    registro = {
        "t": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "proposito": proposito,
        "modelo": identidad["id"],
        "endpoint_tag": identidad["endpoint_tag"],
        "prompt_sha256": hashlib.sha256(
            prompt.encode("utf-8")).hexdigest(),
        "cuerpo_peticion": cuerpo,
        "segundos": round(time.time() - t0, 3)}
    registro.update(ext)
    if carpeta_registro:
        asiento = {
            "t": registro["t"], "proposito": proposito,
            "modelo": identidad["id"],
            "endpoint_tag": identidad["endpoint_tag"],
            "prompt_sha256": registro["prompt_sha256"],
            "http_status": http_status,
            "error_proveedor": ext["error_proveedor"],
            "finish_reason": ext["finish_reason"],
            "coste_usd": ext["coste_usd"],
            "coste_legible": ext["coste_legible"],
            "respuesta_sha256": ext["cuerpo_crudo_sha256"],
            "segundos": registro["segundos"]}
        try:
            with open(os.path.join(carpeta_registro,
                                   "registro-llamadas-sn10.jsonl"),
                      "a", encoding="utf-8") as f:
                f.write(json.dumps(registro, ensure_ascii=False)
                        + "\n")
            with open(os.path.join(carpeta_registro,
                                   "gasto-sn10.jsonl"),
                      "a", encoding="utf-8") as f:
                f.write(json.dumps(asiento, ensure_ascii=False)
                        + "\n")
        except Exception as e:
            # La función heredada levantaba «RespuestaRecibida»
            # si el asiento no se podía escribir tras recibir el
            # contenido: el fallo de escritura SOLO degrada un
            # caso que sin él sería COMPLETADA. Un intento ya
            # SIN_RESPUESTA (la heredada levantaba SinRespuesta
            # antes de intentar asiento alguno) o ya
            # RESPUESTA_RECIBIDA conserva su tipo: reclasificar
            # un SIN_RESPUESTA como respuesta recibida no
            # reproduce la tipificación heredada (delta de la
            # preparación de SN-11, reparo R1 de Eve). El fallo
            # queda asentado en el propio registro devuelto.
            registro["fallo_al_escribir_registro"] = "%r" % (e,)
            if registro["tipo_heredado_sn9"] == "COMPLETADA":
                registro["tipo_heredado_sn9"] = \
                    "RESPUESTA_RECIBIDA"
                registro["contenido_heredado_sn9"] = None
                ext["tipo_heredado_sn9"] = "RESPUESTA_RECIBIDA"
                ext["contenido_heredado_sn9"] = None
    return ext["registro_clasificador"], registro
