# PR-SN-10 — DELTA DE CIERRE DE LA PREPARACIÓN P1a

**Instrumento:** PR-SN-10. **Fase:** delta de cierre de P1a, exigido por el fallo de Eve sobre P1a (msg `5902a6f7`, 2027-01-01T01:23:46Z; su informe, `cepa-sn10-p1a-veredicto-eve.md`).
**Base:** paquete P1a, raíz `16c88b91e30eaa2b1234fe13ebd58722bde42cf35de111cd0acb52706860a8c1`; diseño y prerregistro con APTO sobre la raíz `bee4f487178785e514a5c4c505b4132aaa62ac9abfdfe0500c489ca3303b181a`.
**Alcance:** solo los cuatro reparos del fallo (R1 fontanería de llamada, R2 peor caso de coste, R3 ruta «:batch», R4 registro congelado) y el recálculo derivado. No se mueven mecanismo, vara, banquillo, libros, rangos, patrones, derivaciones ni envolventes. **Gasto de este delta: 0 $** — ninguna llamada de pago y ningún uso de entropía: todo el trabajo es local sobre los bytes ya congelados.

**T0 se reinicia con este delta.** Conforme al fallo, la entrega de este paquete delta es la entrega de P1a a efectos de §4: T0 = entrega de este delta + 24 horas, y la ronda calculada desde la entrega original de P1a no vale para el congelado corregido. El compromiso de S se mantiene: S no ha cambiado, sigue solo en el PC y su compromiso sigue publicado antes de E: `SHA-256(S) = c9d20e69e7eac08a247ec89089fdbf8b49f68de6ae57c594935aeaad7f72a540`.

---

## 0. Diff declarado contra el paquete P1a

| Pieza | Estado en este delta | Huella / nota |
|---|---|---|
| `catalogo-congelado.json` | **sin cambios, no se recopia** | `e7130ef8175bbad771ad86c4eff3fb717f1b00b34290467bfdc3f21098a66a24` (la de P1a) |
| `catalogo-endpoints.json` | **sin cambios, no se recopia** | `68bc44977b5be0c57a31bdb67127fc462a3ba6cc1ff4f227f618aa9b2ff7af0b` (la de P1a); su descripción se corrige en §4.1 |
| `metricas-sn9.json` y la tabla de rangos/patrones de P1a §7 | **sin cambios** | `c155da3bfd4de2942906f97ed21aa0596fe6a11ccbc4c4b93797b75170031d82` |
| `drand-cadena-info.json` y la regla de la ronda de P1a §8 | **sin cambios** | `fcf35be5d74f73c785df566af0914881d18a5c5c9c875d530407295620cbd927`; solo cambia el instante de entrega que fija T0 (el de este delta) |
| `clasificar_respuesta_cruda.py` | **sin cambios**; se incluye copia byte a byte para que el paquete sea autocontenido | `9f8f3a73c85e34f3a060305003122d57beaa700ff60ece6eec291d415e0eaefb` (idéntica a la de P1a) |
| `jueces_sn9_comun.py` (aparato heredado, P1a §6) | **sin cambios en sus bytes** | `f10d564cf8c58b01558fa466f87fd11588b1b16318a17cae3845d1a00331c85c`; cambia solo su uso: su función «llamar» no se usa en este ciclo (ver §1) |
| Resto del aparato de P1a §6 (generador, resolutor, prompt, reglas, verificadores, terreno) | **sin cambios** | las huellas de P1a §6 |
| `llamada_sn10.py` | **NUEVA** — la capa de llamada de este ciclo (§1) | `39cbf09ae329891d43c3c7f879f96e6b83b292074df78ef9674f62494d1ace02` |
| `bateria_llamada_sn10.py` | **NUEVA** — su batería fuera de línea | `e47128c632df6f91f8c77f3a36573b60d60c4d38d22b54be2407b450a026853c` |
| `elegibilidad_sn10_delta.py` | **NUEVA** — elegibilidad con los cierres de este delta (§§2–4) | `2aa5a3d8eb0edda68c28675acc8691d47f22d8dcdd81fd0dfabc98704c2a89c2` |
| `elegibilidad-delta-resultado.json` | **NUEVO** — el recálculo derivado completo | en el manifiesto |
| `elegibilidad-resultado.json` y `elegibilidad_sn10.py` de P1a | quedan como registro histórico de P1a; el resultado vigente es el del delta | — |
| `P1A-CONGELADO.md` | queda como registro histórico; lo que este delta corrige de él se declara punto por punto en §§2–5 | — |
| `generar_doc_delta.py`, `construir_delta_p1a.py` | NUEVAS — construcción de este paquete | en el manifiesto |

La carta y el manifiesto de este delta quedan fuera de la raíz, como en P1a.

---

## 1. R1 — Capa de llamada y correspondencia al registro crudo

La pieza heredada `jueces_sn9_comun.py` queda intacta, pero su función `llamar` **no se usa en PR-SN-10** ni en la cualificación ni en el juicio: no enviaba la restricción de proveedor y convertía cualquier excepción en «sin respuesta» perdiendo el estado HTTP y el cuerpo de error, exigía `usage.cost` antes de extraer el contenido y no conservaba el registro crudo que el clasificador necesita. La capa de llamada de este ciclo es la pieza nueva **`llamada_sn10.py`** (huella arriba), fijada aquí por huella e idéntica en cualificación y juicio. De la pieza heredada se siguen usando, sin tocarlos, `construir_prompt`, `parsear` y el control de presupuesto `Presupuesto`.

**Cuerpo exacto de cada llamada** (lo verifica la batería sobre el cuerpo capturado): POST a la ruta de chat completions, sin streaming, con `model` = el id de catálogo fijado, `messages` con un único mensaje de usuario cuyo contenido es el prompt como cadena de texto, `temperature` = 0, `max_tokens` = 4000, `usage.include` = true y `provider` = {"only": [tag del endpoint fijado], "allow_fallbacks": false}. Ningún otro campo viaja: ni herramientas, ni parámetros de búsqueda, ni modalidades, ni partes de contenido que no sean texto.

**Registro íntegro por intento.** Cada intento — el inicial y, si lo hay, el único rescate de §3.6 — deja un registro completo en `registro-llamadas-sn10.jsonl`: cuerpo exacto enviado (sin la cabecera de autorización, que nunca se escribe), huella del prompt, estado HTTP, error de transporte, cuerpo crudo de respuesta íntegro en base64 con su huella y su tamaño, cuerpo parseado si es JSON, campo de error del proveedor verbatim, `usage` verbatim, coste legible o su marca de ilegibilidad, y los campos extraídos. El asiento de gasto de cada intento va a `gasto-sn10.jsonl` con estado HTTP, error del proveedor, `finish_reason` y coste (número o null con `coste_legible`: false; ningún coste se inventa). Ambos intentos de un rescate quedan registrados íntegros, cada uno con su línea.

**Correspondencia respuesta real → registro del clasificador** (las siete claves que consume `clasificar_respuesta_cruda`, pieza sin modificar):

| Campo | Regla exacta |
|---|---|
| `transporte_error` | None si se recibió un cuerpo completo — también el de un error HTTP, que es una respuesta recibida y su cuerpo se lee entero —. El texto de la excepción si no hay clave (la llamada no sale), si la conexión falla o el tiempo se agota antes del cuerpo, o si la lectura se interrumpe a mitad (el parcial se conserva en el registro íntegro). |
| `http_status` | El estado de la respuesta (del objeto de respuesta o del error HTTP); None si no se obtuvo respuesta. |
| `error_proveedor` | Si el cuerpo parsea como JSON y su campo superior `error` existe y no es null, ese valor verbatim (cubre el error con HTTP 200 y el cuerpo de error de un HTTP no-2xx); si no, None. |
| `completada` | True si y solo si el cuerpo parsea como JSON, no hay campo de error, `choices` es una lista no vacía y su primer elemento trae la clave `finish_reason` presente. |
| `finish_reason` | El del primer choice si la estructura existe; si no, None. Se conserva tal cual, incluido el de truncamiento. |
| `contenido` | El `content` del mensaje del primer choice: cadena verbatim si es cadena (la vacía no se convierte en None); None si falta o es null; si es una lista de partes, la concatenación de los textos de las partes de tipo texto, y None con la marca `contenido_no_textual` si ninguna parte aporta texto o el contenido es de otro tipo. El razonamiento nunca se copia aquí. |
| `razonamiento` | `reasoning` del mensaje si es cadena; si no, `reasoning_content` si es cadena; si no, None. |

El coste se extrae al final y por separado: nunca es condición para extraer el contenido ni para clasificar. Si `usage.cost` falta o no es numérico, el registro lleva `coste_usd`: null y `coste_legible`: false, y la llamada se clasifica y se puntúa igual.

**Tipificación heredada de SN-9 (solo el juicio, §10).** La regla de sustitución del juicio es la tipada heredada; la pieza deriva del mismo registro el tipo heredado con la correspondencia que aplicaba la función heredada: `SIN_RESPUESTA` si hubo error de transporte (incluida la lectura interrumpida y la ausencia de clave) o el estado HTTP no es 200; `RESPUESTA_RECIBIDA` si llegó un cuerpo con HTTP 200 pero la respuesta no quedó completada; `COMPLETADA` si quedó completada. La clasificación T/V de la cualificación no usa este tipo: es solo la del clasificador congelado.

**Batería fuera de línea** (`bateria_llamada_sn10.py`, sin ninguna llamada real: transportes inyectados y dos casos sobre el transporte real con `urlopen` sustituido en memoria): **22/22 casos correctos**; cubre el cuerpo exacto, el error del proveedor con HTTP 200 con y sin choices, los HTTP 429/500/400 con cuerpo preservado, el cuerpo no JSON, la ausencia de `usage.cost`, el coste como cadena, el contenido en lista con y sin texto, el solo razonamiento en sus dos canales, el truncamiento con JSON completo e incompleto, el contenido vacío, la ausencia de `finish_reason`, el fallo de transporte, la lectura interrumpida con parcial preservado, el HTTPError auténtico y la ausencia de clave. La batería del clasificador, sin modificar, sigue en **22/22 casos correctos**.

---

## 2. R2 — Peor caso de coste completo

**Tarifa aplicable, asentada.** §3.2.6 habla de las tarifas del catálogo y P1a usó las del endpoint; en 62 elegibles de P1a diferían en alguna componente. Este delta asienta: para cada componente de precio, la tarifa del peor caso es el **máximo de todas las cifras que precian ese componente para ese modelo en el registro congelado** — base y overrides del endpoint fijado y base y overrides del catálogo —. Ninguna cifra congelada que precie el componente queda por encima de la usada, mande una fuente o la otra; por eso es la del peor caso. Los overrides entran por su máximo sin importar su condición (umbral de tokens, ventana UTC o días): el máximo cubre cualquier hora de llamada y cualquier tamaño hasta la cota, incluido el contraejemplo de `minimax/minimax-m3.1-flash` (su ventana UTC 01:00–15:00 duplica precios: el máximo toma la tarifa de la ventana cara, sin fijar horario). Si un override trajera una clave desconocida o un precio no numérico, el candidato quedaría excluido por `PEOR_CASO_NO_CERRABLE_OVERRIDE`: en los bytes de P1a no se da el caso (0 exclusiones por este motivo), y la regla queda fijada.

**Cierre campo a campo** (censo del fallo sobre los endpoints fijados de los elegibles de P1a):

| Campo | En cuántos | Cierre |
|---|---|---|
| `prompt`, `completion` | 202 | Dentro de la cota, a la tarifa aplicable de arriba. |
| `input_cache_read` | 146 | Dentro de la cota por sustitución: cada token del prompt se cobra una sola vez, a una de las tarifas de prompt/lectura/escritura de caché; la tarifa de token del prompt es el máximo de las cuatro. |
| `input_cache_write` / `input_cache_write_1h` | 22 / 4 | Ídem (hay escrituras a 1,25× y a 2× el precio de prompt: el máximo las absorbe; la caché implícita queda cubierta igual, porque el cargo, si se dispara, es a una de esas tarifas). |
| `internal_reasoning` | 12 | Dentro de la cota, aditivo: la salida tiene como máximo los 4000 tokens del `max_tokens` fijado en el cuerpo — que todo endpoint elegible declara soportar — y cada token de salida se cobra como máximo a completion + razonamiento interno. |
| `overrides` | 18 | Dentro de la cota por máximo (arriba). |
| `web_search` | 27 | **Exclusión mecánica** (`PEOR_CASO_NO_CERRABLE_BUSQUEDA`, 27 candidatos): el número de búsquedas por llamada no lo fija el cuerpo congelado — hay rutas de búsqueda nativa que buscan sin que el cuerpo lo pida — y no es acotable desde los bytes congelados. |
| `discount` | 16 | **Exclusión mecánica** (`PEOR_CASO_NO_CERRABLE_DESCUENTO`, 15 candidatos por este motivo; el decimosexto ya había salido por búsqueda): los bytes congelados no fijan la semántica del descuento. Evidencia sobre el prompt de los 16 casos: en 10 la tarifa del catálogo es la del endpoint (descuento ya reflejado o inexistente en la práctica), en 3 es la del endpoint sin descuento (endpoint/(1−d)), y en 3 no es ninguna de las dos. Sin una relación consistente no hay tarifa congelada que acote demostrablemente el precio sin descuento. El detalle por candidato va en el resultado JSON. |
| `image`, `audio`, `input_audio_cache` | 11 / 11 / 11 | No disparables con el cuerpo fijado: el cuerpo solo lleva mensajes de texto en cadena, sin partes de imagen o audio, sin herramientas y sin parámetros de modalidad (demostrable sobre `llamada_sn10.py`): cero unidades, cero cargo. |
| `request` (por llamada) | 0 | Ningún endpoint fijado ni catálogo de elegible lo declara no nulo en los bytes congelados: cero. |

**Peor caso completo por llamada:** 28215 × tarifa de token de prompt (el máximo de prompt/lectura/escritura de caché según la tarifa aplicable) + 4000 × (tarifa de completion + tarifa de razonamiento interno si la hay). Por candidato, la aritmética heredada: (2 llamadas + 1 rescate) × ese coste. El desglose por candidato, con la fuente de cada tarifa, va en `elegibilidad-delta-resultado.json`.

**Recálculo.** Con los cierres de §§2–3: **159 elegibles en 89 dominios** (P1a: 202 en 105). §3.5.1 sigue cumplida con margen (159 ≥ 18). §3.5.2 **sigue sin declararse cumplida**: su verificación es en P1b, sobre la escalera real y ahora con esta cota completa, antes de la primera llamada; si supera 0,55 $, el instrumento cierra NO_EVALUADA por puerta de panel sin llamadas. Como referencia sin efecto de puerta, sobre el conjunto final: la suma de los 20 peores casos con la cota completa es **5.525735 $** (con la fórmula de P1a sobre el mismo conjunto sería 5.358963 $) y la suma de los 159 es **11.249986 $** (fórmula de P1a: 10.116542 $). El peor caso completo sube frente al de P1a en 67 de los 159 elegibles; el mayor factor es `qwen/qwen3.7-flash` (×7.5: 0.004099 $ → 0.030761 $), porque su tarifa de catálogo y su override superior precian el prompt muy por encima de la base de su endpoint fijado — la cota toma el máximo, que es lo que la hace cota —.

---

## 3. R3 — La ruta «:batch» queda excluida

Regla mecánica nueva, previa a construir la escalera: tras la deduplicación, si la entrada conservada de un grupo lleva sufijo de variante en su id, queda excluida con el motivo **`VARIANTE_NO_CERRADA`** — una ruta con sufijo no cerrada como identidad operativa síncrona e idéntica no entra en el congelado —. Aplicada a los bytes de P1a excluye exactamente un candidato: `thinkingmachines/inkling-small:batch` (1 por este motivo), cuyo grupo canónico no tiene entrada sin sufijo y cuyo endpoint fijado (tag `deepinfra/fp8`, nombre con «:batch» pero sin codificarlo en el tag, `service_tier` nulo) no demuestra que la ruta sea la misma clase de ruta síncrona de chat completions que el resto ni que quede fijada sin ambigüedad entre cualificación y juicio. Las rutas `flex`/`priority`/`zdr` cuyo tag sí las identifica no se tocan, conforme al fallo.

---

## 4. R4 — Correcciones del registro congelado

### 4.1. El marcador de 404 de `openai/gpt-5.6-cyber`

P1a y su carta describían 292 respuestas de endpoints conservadas y leídas, con solo JSON completos parseados. No es exacto. La regla de lectura de P1a (función `leer_endpoints` de `elegibilidad_sn10.py`) cacheaba un 404 persistente como documento vacío `{}`. El documento congelado `catalogo-endpoints.json` — cuyos bytes no cambian — contiene **291 documentos de endpoints y 1 marcador `{}` de 404 persistente**, el de `openai/gpt-5.6-cyber`. Ese marcador no es un documento de endpoints: es el registro de que el proveedor no publica endpoints para ese modelo. Se clasificó SIN_ENDPOINT_ACTIVO en P1a (es uno de sus 9 casos) y se sigue clasificando igual; el delta lo asienta así, con la regla de 404 explícita, y el código del delta la nombra: una entrada `{}` se clasifica SIN_ENDPOINT_ACTIVO con el detalle `marcador_404_persistente`. El resultado mecánico no cambia; su descripción queda corregida.

### 4.2. Nomenclatura: id, slug, tag y nombre

P1a §3 decía que la versión servida es «la nombrada en el nombre del endpoint fijado (columna «endpoint fijado»)», pero esa columna contenía el tag, no el nombre. Queda asentado sin ambigüedad:

| Término | Qué es | Dónde va / consta |
|---|---|
| **id de catálogo** (id canónico fijado) | El `id` de la entrada conservada del catálogo congelado. | Es el valor del campo **`model`** del cuerpo de la llamada. |
| **`canonical_slug`** | El `canonical_slug` que el catálogo declara para la entrada: la identidad del modelo subyacente (su snapshot). En muchos casos no coincide con el id. | Consta por candidato en el resultado JSON; manda en la deduplicación (§3.3). **No** va en el cuerpo. |
| **tag del endpoint** | El `tag` del endpoint fijado (p. ej. `deepinfra/fp8`): identifica proveedor y variante de ruta. | Es el único elemento de **`provider.only`** en el cuerpo. |
| **nombre del endpoint** | El `name` del endpoint fijado: nombra el snapshot que sirve ese endpoint. | Consta por candidato en el resultado JSON (`endpoint_nombre`). No va en el cuerpo ni es el tag. |

### 4.3. Tablas legibles

Los dominios con forma «organización\|proveedor» van con el separador escapado en todas las tablas de este delta, y los nombres de endpoint que contienen «|» también: las tablas se parsean sin columnas extra. El JSON manda y recomputa igual.

---

## 5. Recálculo derivado: elegibles, exclusiones y dominios

Las cifras de las tablas van redondeadas a 6 decimales; las exactas están en `elegibilidad-delta-resultado.json`. La reproducción es comprobable: el código del delta reproduce primero el conjunto de P1a id a id (202) y sus exclusiones de endpoint motivo a motivo, y solo después aplica los predicados nuevos; si la reproducción no coincide, el código se detiene. Los diez modelos de la escalera de SN-9 siguen elegibles tras el delta.

### 5.1. Exclusiones nuevas (43)

| # | Modelo | Motivo | Detalle |
|---|---|---|---|
| 1 | `anthropic/claude-haiku-4.5` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.01 en el pricing del endpoint fijado |
| 2 | `anthropic/claude-opus-4.5` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.01 en el pricing del endpoint fijado |
| 3 | `anthropic/claude-opus-4.6` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.01 en el pricing del endpoint fijado |
| 4 | `anthropic/claude-sonnet-4.6` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.01 en el pricing del endpoint fijado |
| 5 | `deepseek/deepseek-chat` | PEOR_CASO_NO_CERRABLE_DESCUENTO | discount=0.1 en el pricing del endpoint fijado |
| 6 | `deepseek/deepseek-v4-pro-0813` | PEOR_CASO_NO_CERRABLE_DESCUENTO | discount=0.561 en el pricing del endpoint fijado |
| 7 | `deepseek/deepseek-v4.1-flash-1214` | PEOR_CASO_NO_CERRABLE_DESCUENTO | discount=0.85 en el pricing del endpoint fijado |
| 8 | `google/gemini-2.5-flash-lite` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.014 en el pricing del endpoint fijado |
| 9 | `google/gemini-3-flash-preview` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.014 en el pricing del endpoint fijado |
| 10 | `google/gemini-3.1-flash-lite` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.014 en el pricing del endpoint fijado |
| 11 | `google/gemini-3.1-pro-preview` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.014 en el pricing del endpoint fijado |
| 12 | `google/gemini-3.1-pro-preview-customtools` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.014 en el pricing del endpoint fijado |
| 13 | `google/gemini-3.5-flash` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.014 en el pricing del endpoint fijado |
| 14 | `google/gemini-3.8-flash` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.014 en el pricing del endpoint fijado |
| 15 | `google/gemini-4-carbon` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.014 en el pricing del endpoint fijado |
| 16 | `google/gemini-4-hydrogen` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.014 en el pricing del endpoint fijado |
| 17 | `google/gemini-4-neon` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.014 en el pricing del endpoint fijado |
| 18 | `google/gemini-helium` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.014 en el pricing del endpoint fijado |
| 19 | `meta/muse-spark-1.1` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.0025 en el pricing del endpoint fijado |
| 20 | `meta/muse-spark-1.2` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.0025 en el pricing del endpoint fijado |
| 21 | `perplexity/sonar` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.005 en el pricing del endpoint fijado |
| 22 | `perplexity/sonar-deep-research` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.005 en el pricing del endpoint fijado |
| 23 | `perplexity/sonar-pro` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.005 en el pricing del endpoint fijado |
| 24 | `perplexity/sonar-pro-search` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.018 en el pricing del endpoint fijado |
| 25 | `perplexity/sonar-reasoning-pro` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.005 en el pricing del endpoint fijado |
| 26 | `qwen/qwen3.6-flash` | PEOR_CASO_NO_CERRABLE_DESCUENTO | discount=0.25 en el pricing del endpoint fijado |
| 27 | `qwen/qwen4-35b-a3b` | PEOR_CASO_NO_CERRABLE_DESCUENTO | discount=0.5 en el pricing del endpoint fijado |
| 28 | `qwen/qwen4-max` | PEOR_CASO_NO_CERRABLE_DESCUENTO | discount=0.05 en el pricing del endpoint fijado |
| 29 | `tencent/hy4` | PEOR_CASO_NO_CERRABLE_DESCUENTO | discount=0.5 en el pricing del endpoint fijado |
| 30 | `tencent/hy4.1-flash` | PEOR_CASO_NO_CERRABLE_DESCUENTO | discount=0.5 en el pricing del endpoint fijado |
| 31 | `thinkingmachines/inkling-small:batch` | VARIANTE_NO_CERRADA | la entrada conservada de su grupo lleva sufijo de variante y no queda cerrada como identidad operativa sincrona e identica |
| 32 | `upstage/solar-mini-4-5` | PEOR_CASO_NO_CERRABLE_DESCUENTO | discount=0.7 en el pricing del endpoint fijado |
| 33 | `upstage/solar-pro-4-contributor` | PEOR_CASO_NO_CERRABLE_DESCUENTO | discount=0.7 en el pricing del endpoint fijado |
| 34 | `upstage/solar-pro4` | PEOR_CASO_NO_CERRABLE_DESCUENTO | discount=0.5 en el pricing del endpoint fijado |
| 35 | `x-ai/grok-4.20` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.005 en el pricing del endpoint fijado |
| 36 | `x-ai/grok-4.20-multi-agent` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.005 en el pricing del endpoint fijado |
| 37 | `x-ai/grok-4.3` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.005 en el pricing del endpoint fijado |
| 38 | `x-ai/grok-4.5` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.005 en el pricing del endpoint fijado |
| 39 | `x-ai/grok-4.6` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.005 en el pricing del endpoint fijado |
| 40 | `xiaomi/mimo-v2.6-flash` | PEOR_CASO_NO_CERRABLE_DESCUENTO | discount=0.5 en el pricing del endpoint fijado |
| 41 | `xiaomi/mimo-v2.6-pro` | PEOR_CASO_NO_CERRABLE_DESCUENTO | discount=0.15 en el pricing del endpoint fijado |
| 42 | `z-ai/glm-5` | PEOR_CASO_NO_CERRABLE_DESCUENTO | discount=0.4 en el pricing del endpoint fijado |
| 43 | `z-ai/glm-5.1` | PEOR_CASO_NO_CERRABLE_DESCUENTO | discount=0.31 en el pricing del endpoint fijado |

### 5.2. Elegibles finales (159)

| # | Modelo (id canónico) | Canonical slug | Proveedor que sirve | Endpoint fijado (tag) | Nombre del endpoint | Contexto | Tarifa prompt/tok ($) | Tarifa salida/tok ($) | Coste máx. llamada completo ($) | Coste máx. candidato completo ($) | Dominio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `aion-labs/aion-2.0` | `aion-labs/aion-2.0-20260223` | AionLabs | `aion-labs` | AionLabs \| aion-labs/aion-2.0-20260223 | 131072 | 8e-07 | 1.6e-06 | 0.028972 | 0.086916 | aion-labs |
| 2 | `aion-labs/aion-3.0` | `aion-labs/aion-3.0-20260707` | AionLabs | `aion-labs` | AionLabs \| aion-labs/aion-3.0-20260707 | 131072 | 3e-06 | 6e-06 | 0.108645 | 0.325935 | aion-labs |
| 3 | `aion-labs/aion-3.0-mini` | `aion-labs/aion-3.0-mini-20260707` | AionLabs | `aion-labs` | AionLabs \| aion-labs/aion-3.0-mini-20260707 | 131072 | 7e-07 | 1.4e-06 | 0.025351 | 0.076052 | aion-labs |
| 4 | `aion-labs/aion-3.5` | `aion-labs/aion-3.5-20260923` | AionLabs | `aion-labs` | AionLabs \| aion-labs/aion-3.5-20260923 | 262144 | 3e-06 | 6e-06 | 0.108645 | 0.325935 | aion-labs |
| 5 | `aion-labs/aion-3.5-mini` | `aion-labs/aion-3.5-mini-20260923` | AionLabs | `aion-labs` | AionLabs \| aion-labs/aion-3.5-mini-20260923 | 262144 | 7e-07 | 1.4e-06 | 0.025351 | 0.076052 | aion-labs |
| 6 | `amazon/ergo-1.0` | `amazon/ergo-1.0-20261201` | Doubleword | `doubleword/mxfp4/eu` | Doubleword \| amazon/ergo-1.0-20261201 | 1048576 | 1e-06 | 3e-06 | 0.040215 | 0.120645 | amazon\|Doubleword |
| 7 | `amazon/nova-2-lite-v1` | `amazon/nova-2-lite-v1` | Amazon Bedrock | `amazon-bedrock` | Amazon Bedrock \| amazon/nova-2-lite-v1 | 1000000 | 3.3e-07 | 2.75e-06 | 0.020311 | 0.060933 | amazon\|Amazon Bedrock |
| 8 | `amazon/nova-lite-v1` | `amazon/nova-lite-v1` | Amazon Bedrock | `amazon-bedrock` | Amazon Bedrock \| amazon/nova-lite-v1 | 300000 | 6e-08 | 2.4e-07 | 0.002653 | 0.007959 | amazon\|Amazon Bedrock |
| 9 | `amazon/nova-micro-v1` | `amazon/nova-micro-v1` | Amazon Bedrock | `amazon-bedrock` | Amazon Bedrock \| amazon/nova-micro-v1 | 128000 | 3.5e-08 | 1.4e-07 | 0.001548 | 0.004643 | amazon\|Amazon Bedrock |
| 10 | `amazon/nova-pro-v1` | `amazon/nova-pro-v1` | Amazon Bedrock | `amazon-bedrock` | Amazon Bedrock \| amazon/nova-pro-v1 | 300000 | 8e-07 | 3.2e-06 | 0.035372 | 0.106116 | amazon\|Amazon Bedrock |
| 11 | `baidu/ernie-5.5-flash-preview` | `baidu/ernie-5.5-flash-preview-20261110` | Baidu | `baidu` | Baidu \| baidu/ernie-5.5-flash-preview-20261110 | 1024000 | 2.8e-07 | 1.13e-06 | 0.01242 | 0.037261 | baidu |
| 12 | `baidu/ernie-light-dt-1.0-intl` | `baidu/ernie-light-dt-1.0-intl-20261110` | Baidu | `baidu` | Baidu \| baidu/ernie-light-dt-1.0-intl-20261110 | 1024000 | 1.13e-06 | 3.94e-06 | 0.047643 | 0.142929 | baidu |
| 13 | `bytedance-seed/seed-2-1-turbo` | `bytedance-seed/seed-2-1-turbo-20260810` | Seed | `seed/fp8` | Seed \| bytedance-seed/seed-2-1-turbo-20260810 | 262144 | 5e-07 | 2.5e-06 | 0.024107 | 0.072322 | bytedance-seed\|Seed |
| 14 | `bytedance-seed/seed-2.0-lite` | `bytedance-seed/seed-2.0-lite-20260309` | Seed | `seed/fp8` | Seed \| bytedance-seed/seed-2.0-lite-20260309 | 262144 | 5e-07 | 4e-06 | 0.030107 | 0.090323 | bytedance-seed\|Seed |
| 15 | `bytedance-seed/seed-2.0-mini` | `bytedance-seed/seed-2.0-mini-20260224` | Seed | `seed/fp8` | Seed \| bytedance-seed/seed-2.0-mini-20260224 | 262144 | 2e-07 | 8e-07 | 0.008843 | 0.026529 | bytedance-seed\|Seed |
| 16 | `cognitivecomputations/dolphin-mistral-24b-venice-edition` | `venice/uncensored` | Venice | `venice/fp16` | Venice \| venice/uncensored | 128000 | 1e-07 | 4.5e-07 | 0.004621 | 0.013864 | cognitivecomputations\|Venice |
| 17 | `cohere/command-a` | `cohere/command-a-03-2025` | Cohere | `cohere` | Cohere \| cohere/command-a-03-2025 | 256000 | 2.5e-06 | 1e-05 | 0.110538 | 0.331613 | cohere |
| 18 | `cohere/command-a-plus` | `cohere/command-a-plus-05-2026` | Cohere | `cohere/fp8` | Cohere \| cohere/command-a-plus-05-2026 | 192000 | 3e-07 | 1.5e-06 | 0.014464 | 0.043394 | cohere |
| 19 | `cohere/command-r-plus-08-2024` | `cohere/command-r-plus-08-2024` | Cohere | `cohere` | Cohere \| cohere/command-r-plus-08-2024 | 128000 | 2.5e-06 | 1e-05 | 0.110538 | 0.331613 | cohere |
| 20 | `cohere/command-r7b-12-2024` | `cohere/command-r7b-12-2024` | Cohere | `cohere` | Cohere \| cohere/command-r7b-12-2024 | 128000 | 3.75e-08 | 1.5e-07 | 0.001658 | 0.004974 | cohere |
| 21 | `deepseek/deepseek-chat-v3-0324` | `deepseek/deepseek-chat-v3-0324` | SiliconFlow | `siliconflow/fp8` | SiliconFlow \| deepseek/deepseek-chat-v3-0324 | 163840 | 2.5e-07 | 1e-06 | 0.011054 | 0.033161 | deepseek\|SiliconFlow |
| 22 | `deepseek/deepseek-chat-v3.1` | `deepseek/deepseek-chat-v3.1` | DeepInfra | `deepinfra/fp4` | DeepInfra \| deepseek/deepseek-chat-v3.1 | 163840 | 2.5e-07 | 9.5e-07 | 0.010854 | 0.032561 | deepseek\|DeepInfra |
| 23 | `deepseek/deepseek-r1-0528` | `deepseek/deepseek-r1-0528` | DeepInfra | `deepinfra/fp4/flex` | DeepInfra \| deepseek/deepseek-r1-0528 | 163840 | 5e-07 | 2.15e-06 | 0.022707 | 0.068123 | deepseek\|DeepInfra |
| 24 | `deepseek/deepseek-v3.1-terminus` | `deepseek/deepseek-v3.1-terminus` | SiliconFlow | `siliconflow/fp8` | SiliconFlow \| deepseek/deepseek-v3.1-terminus | 163840 | 2.7e-07 | 1e-06 | 0.011618 | 0.034854 | deepseek\|SiliconFlow |
| 25 | `deepseek/deepseek-v3.2` | `deepseek/deepseek-v3.2-20251201` | SiliconFlow | `siliconflow/fp8` | SiliconFlow \| deepseek/deepseek-v3.2-20251201 | 163840 | 2.6e-07 | 8e-07 | 0.010536 | 0.031608 | deepseek\|SiliconFlow |
| 26 | `deepseek/deepseek-v3.2-exp` | `deepseek/deepseek-v3.2-exp` | SiliconFlow | `siliconflow/fp8` | SiliconFlow \| deepseek/deepseek-v3.2-exp | 163840 | 2.7e-07 | 4.1e-07 | 0.009258 | 0.027774 | deepseek\|SiliconFlow |
| 27 | `deepseek/deepseek-v4-flash` | `deepseek/deepseek-v4-flash-20260423` | Cohere | `cohere/fp8` | Cohere \| deepseek/deepseek-v4-flash-20260423 | 1048576 | 9e-08 | 1.8e-07 | 0.003259 | 0.009778 | deepseek\|Cohere |
| 28 | `deepseek/deepseek-v4-flash-0731` | `deepseek/deepseek-v4-flash-20260731` | Wafer | `wafer/us` | Wafer \| deepseek/deepseek-v4-flash-20260731 | 1048576 | 6e-08 | 2.7e-07 | 0.002773 | 0.008319 | deepseek\|Wafer |
| 29 | `deepseek/deepseek-v4-flash-vision-exp` | `deepseek/deepseek-v4-flash-vision-exp-20260821` | DeepInfra | `deepinfra/fp8/flex` | DeepInfra \| deepseek/deepseek-v4-flash-vision-exp-20260821 | 1048576 | 2.156e-07 | 6.468e-07 | 0.00867 | 0.026011 | deepseek\|DeepInfra |
| 30 | `deepseek/deepseek-v4-pro` | `deepseek/deepseek-v4-pro-20260423` | SiliconFlow | `siliconflow/fp8` | SiliconFlow \| deepseek/deepseek-v4-pro-20260423 | 1048576 | 1.3e-06 | 2.6e-06 | 0.04708 | 0.141239 | deepseek\|SiliconFlow |
| 31 | `deepseek/deepseek-v4.1-flash` | `deepseek/deepseek-v4.1-flash-20260910` | Wafer | `wafer/us` | Wafer \| deepseek/deepseek-v4.1-flash-20260910 | 1048576 | 5e-08 | 2.4e-07 | 0.002371 | 0.007112 | deepseek\|Wafer |
| 32 | `deepseek/deepseek-v4.1-flash-1017` | `deepseek/deepseek-v4.1-flash-20261017` | Wafer | `wafer/us` | Wafer \| deepseek/deepseek-v4.1-flash-20261017 | 1048576 | 4e-08 | 3e-07 | 0.002329 | 0.006986 | deepseek\|Wafer |
| 33 | `elorian/glimpse` | `elorian/glimpse-20261016` | Together | `together` | Together \| elorian/glimpse-20261016 | 262144 | 6e-07 | 3e-06 | 0.028929 | 0.086787 | elorian\|Together |
| 34 | `google/gemma-3-12b-it` | `google/gemma-3-12b-it` | DeepInfra | `deepinfra/bf16` | DeepInfra \| google/gemma-3-12b-it | 131072 | 5e-08 | 1.5e-07 | 0.002011 | 0.006032 | google\|DeepInfra |
| 35 | `google/gemma-3-27b-it` | `google/gemma-3-27b-it` | DeepInfra | `deepinfra/fp8/flex` | DeepInfra \| google/gemma-3-27b-it | 131072 | 8e-08 | 4.5e-07 | 0.004057 | 0.012172 | google\|DeepInfra |
| 36 | `google/gemma-3-4b-it` | `google/gemma-3-4b-it` | Parasail | `parasail/bf16` | Parasail \| google/gemma-3-4b-it | 131072 | 4e-08 | 5e-08 | 0.001329 | 0.003986 | google\|Parasail |
| 37 | `google/gemma-4-26b-a4b-it` | `google/gemma-4-26b-a4b-it-20260403` | Darkbloom | `darkbloom/int4` | Darkbloom \| google/gemma-4-26b-a4b-it-20260403 | 262144 | 4.55e-08 | 2.21e-07 | 0.002168 | 0.006503 | google\|Darkbloom |
| 38 | `google/gemma-4-31b-it` | `google/gemma-4-31b-it-20260402` | PrimeIntellect | `primeintellect/fp8` | PrimeIntellect \| google/gemma-4-31b-it-20260402 | 262144 | 7.9e-08 | 1.32e-07 | 0.002757 | 0.008271 | google\|PrimeIntellect |
| 39 | `ibm-granite/granite-4.2-8b` | `ibm-granite/granite-4.2-8b-20260831` | CoreWeave | `coreweave/bf16` | CoreWeave \| ibm-granite/granite-4.2-8b-20260831 | 131072 | 6e-08 | 1.5e-07 | 0.002293 | 0.006879 | ibm-granite\|CoreWeave |
| 40 | `inclusionai/ling-3.1-flash` | `inclusionai/ling-3.1-flash-20261002` | Ant Digital | `antdigital/fp8` | Ant Digital \| inclusionai/ling-3.1-flash-20261002 | 1048576 | 4e-07 | 1.2e-06 | 0.016086 | 0.048258 | inclusionai\|Ant Digital |
| 41 | `inclusionai/ling-3.2-air` | `inclusionai/ling-3.2-air-20261125` | Featherless | `featherless/fp8` | Featherless \| inclusionai/ling-3.2-air-20261125 | 262144 | 5e-07 | 1e-06 | 0.018107 | 0.054322 | inclusionai\|Featherless |
| 42 | `inference-net/schematron-v2-small` | `inference-net/schematron-v2-small-20260902` | InferenceNet | `inference-net/us` | InferenceNet \| inference-net/schematron-v2-small-20260902 | 128000 | 5e-08 | 2.3e-07 | 0.002331 | 0.006992 | inference-net |
| 43 | `inference-net/schematron-v2-turbo` | `inference-net/schematron-v2-turbo-20260902` | InferenceNet | `inference-net/us` | InferenceNet \| inference-net/schematron-v2-turbo-20260902 | 128000 | 3e-08 | 1.5e-07 | 0.001446 | 0.004339 | inference-net |
| 44 | `kt/midm-k-3.0-pro` | `kt/midm-k-3.0-pro` | KT | `kt/nvfp4` | KT \| kt/midm-k-3.0-pro | 261795 | 2e-07 | 8e-07 | 0.008843 | 0.026529 | kt |
| 45 | `liquid/lfm-2.5-24b-a2b` | `liquid/lfm-2.5-24b-a2b-20261012` | Liquid | `liquid` | Liquid \| liquid/lfm-2.5-24b-a2b-20261012 | 128000 | 5e-08 | 7e-07 | 0.004211 | 0.012632 | liquid |
| 46 | `liquid/lfm-3-1.7b` | `liquid/lfm-3-1.7b-20261106` | Liquid | `liquid` | Liquid \| liquid/lfm-3-1.7b-20261106 | 262144 | 8e-08 | 2e-07 | 0.003057 | 0.009172 | liquid |
| 47 | `meta-llama/llama-3.1-70b-instruct` | `meta-llama/llama-3.1-70b-instruct` | Amazon Bedrock | `amazon-bedrock` | Amazon Bedrock \| meta-llama/llama-3.1-70b-instruct | 131072 | 7.2e-07 | 7.2e-07 | 0.023195 | 0.069584 | meta-llama\|Amazon Bedrock |
| 48 | `meta-llama/llama-3.1-8b-instruct` | `meta-llama/llama-3.1-8b-instruct` | DeepInfra | `deepinfra/fp8` | DeepInfra \| meta-llama/llama-3.1-8b-instruct | 131072 | 5e-08 | 8e-08 | 0.001731 | 0.005192 | meta-llama\|DeepInfra |
| 49 | `meta-llama/llama-3.2-3b-instruct` | `meta-llama/llama-3.2-3b-instruct` | Parasail | `parasail/bf16` | Parasail \| meta-llama/llama-3.2-3b-instruct | 131072 | 5e-08 | 3.3e-07 | 0.002731 | 0.008192 | meta-llama\|Parasail |
| 50 | `meta-llama/llama-3.3-70b-instruct` | `meta-llama/llama-3.3-70b-instruct` | DeepInfra | `deepinfra/turbo` | DeepInfra \| meta-llama/llama-3.3-70b-instruct | 131072 | 5.9e-07 | 7.9e-07 | 0.019807 | 0.059421 | meta-llama\|DeepInfra |
| 51 | `meta-llama/llama-4-maverick` | `meta-llama/llama-4-maverick-17b-128e-instruct` | Parasail | `parasail/fp8` | Parasail \| meta-llama/llama-4-maverick-17b-128e-instruct | 524288 | 3.5e-07 | 1e-06 | 0.013875 | 0.041626 | meta-llama\|Parasail |
| 52 | `meta-llama/llama-4-scout` | `meta-llama/llama-4-scout-17b-16e-instruct` | DeepInfra | `deepinfra/fp8/flex` | DeepInfra \| meta-llama/llama-4-scout-17b-16e-instruct | 327680 | 1e-07 | 3e-07 | 0.004021 | 0.012064 | meta-llama\|DeepInfra |
| 53 | `meta-llama/llama-guard-4-12b` | `meta-llama/llama-guard-4-12b` | DeepInfra | `deepinfra/bf16/flex` | DeepInfra \| meta-llama/llama-guard-4-12b | 163840 | 1.8e-07 | 1.8e-07 | 0.005799 | 0.017396 | meta-llama\|DeepInfra |
| 54 | `meta/muse-ember` | `meta/muse-ember-20261109` | Google | `google-vertex/global` | Google \| meta/muse-ember-20261109 | 1048576 | 1e-07 | 5e-07 | 0.004821 | 0.014464 | meta\|Google |
| 55 | `meta/muse-ember-1.1` | `meta/muse-ember-1.1-20261208` | Meta | `meta` | Meta \| meta/muse-ember-1.1-20261208 | 1048576 | 7e-08 | 3.5e-07 | 0.003375 | 0.010125 | meta |
| 56 | `meta/muse-glimmer-1.5` | `meta/muse-glimmer-1.5-20261218` | Io Net | `io-net/fp4` | Io Net \| meta/muse-glimmer-1.5-20261218 | 524288 | 3e-07 | 1.2e-06 | 0.013264 | 0.039793 | meta\|Io Net |
| 57 | `meta/muse-glimmer-30b` | `meta/muse-glimmer-30b-20260810` | DeepInfra | `deepinfra/bf16` | DeepInfra \| meta/muse-glimmer-30b-20260810 | 131072 | 3e-07 | 1.2e-06 | 0.013264 | 0.039793 | meta\|DeepInfra |
| 58 | `meta/muse-spark-1.3` | `meta/muse-spark-1.3-20260902` | Azure | `azure` | Azure \| meta/muse-spark-1.3-20260902 | 1048576 | 1.25e-06 | 4.25e-06 | 0.052269 | 0.156806 | meta\|Azure |
| 59 | `meta/muse-spark-open` | `meta/muse-spark-open-20261015` | Modal | `modal` | Modal \| meta/muse-spark-open-20261015 | 1000000 | 1.25e-06 | 4.25e-06 | 0.052269 | 0.156806 | meta\|Modal |
| 60 | `meta/muse-wonder` | `meta/muse-wonder-20261012` | Azure | `azure` | Azure \| meta/muse-wonder-20261012 | 1048576 | 4e-06 | 2e-05 | 0.19286 | 0.57858 | meta\|Azure |
| 61 | `minimax/minimax-m2.5` | `minimax/minimax-m2.5-20260211` | DigitalOcean | `digitalocean` | DigitalOcean \| minimax/minimax-m2.5-20260211 | 65536 | 3e-07 | 1.2e-06 | 0.013264 | 0.039793 | minimax\|DigitalOcean |
| 62 | `minimax/minimax-m2.7` | `minimax/minimax-m2.7-20260318` | Groq | `groq` | Groq \| minimax/minimax-m2.7-20260318 | 196608 | 6e-07 | 1.8e-06 | 0.024129 | 0.072387 | minimax\|Groq |
| 63 | `minimax/minimax-m3` | `minimax/minimax-m3-20260531` | DeepInfra | `deepinfra/fp8/flex` | DeepInfra \| minimax/minimax-m3-20260531 | 524288 | 3e-07 | 1.2e-06 | 0.013264 | 0.039793 | minimax\|DeepInfra |
| 64 | `minimax/minimax-m3.1-flash` | `minimax/minimax-m3.1-flash-20261019` | Minimax | `minimax` | Minimax \| minimax/minimax-m3.1-flash-20261019 | 1048576 | 1.5e-07 | 6e-07 | 0.006632 | 0.019897 | minimax |
| 65 | `minimax/minimax-m4` | `minimax/minimax-m4-20261203` | Modal | `modal/nvfp4` | Modal \| minimax/minimax-m4-20261203 | 1048576 | 8e-07 | 3.1e-06 | 0.034972 | 0.104916 | minimax\|Modal |
| 66 | `mistralai/ministral-14b-2512` | `mistralai/ministral-14b-2512` | Mistral | `mistral/zdr` | Mistral \| mistralai/ministral-14b-2512 | 262144 | 2e-07 | 2e-07 | 0.006443 | 0.019329 | mistralai\|Mistral |
| 67 | `mistralai/ministral-3b-2512` | `mistralai/ministral-3b-2512` | Mistral | `mistral/zdr` | Mistral \| mistralai/ministral-3b-2512 | 131072 | 1e-07 | 1e-07 | 0.003221 | 0.009664 | mistralai\|Mistral |
| 68 | `mistralai/ministral-8b-2512` | `mistralai/ministral-8b-2512` | Mistral | `mistral/zdr` | Mistral \| mistralai/ministral-8b-2512 | 262144 | 1.5e-07 | 1.5e-07 | 0.004832 | 0.014497 | mistralai\|Mistral |
| 69 | `mistralai/mistral-large-2512` | `mistralai/mistral-large-2512` | Amazon Bedrock | `amazon-bedrock/us-east-2` | Amazon Bedrock \| mistralai/mistral-large-2512 | 262144 | 5e-07 | 1.5e-06 | 0.020108 | 0.060323 | mistralai\|Amazon Bedrock |
| 70 | `mistralai/mistral-large-4-0` | `mistralai/mistral-large-4-0-20261006` | Mistral | `mistral/zdr` | Mistral \| mistralai/mistral-large-4-0-20261006 | 1048576 | 7e-07 | 2.1e-06 | 0.028151 | 0.084452 | mistralai\|Mistral |
| 71 | `mistralai/mistral-medium-3-5` | `mistralai/mistral-medium-3.5-20260430` | Mistral | `mistral/zdr` | Mistral \| mistralai/mistral-medium-3.5-20260430 | 262144 | 1.5e-06 | 7.5e-06 | 0.072322 | 0.216967 | mistralai\|Mistral |
| 72 | `mistralai/mistral-nemo` | `mistralai/mistral-nemo` | DeepInfra | `deepinfra/fp8/flex` | DeepInfra \| mistralai/mistral-nemo | 131072 | 2.9e-08 | 3e-08 | 0.000938 | 0.002815 | mistralai\|DeepInfra |
| 73 | `mistralai/mistral-small-2603` | `mistralai/mistral-small-2603` | Mistral | `mistral/zdr` | Mistral \| mistralai/mistral-small-2603 | 262144 | 1.5e-07 | 6e-07 | 0.006632 | 0.019897 | mistralai\|Mistral |
| 74 | `mistralai/mistral-small-3.1-24b-instruct` | `mistralai/mistral-small-3.1-24b-instruct-2503` | Cloudflare | `cloudflare` | Cloudflare \| mistralai/mistral-small-3.1-24b-instruct-2503 | 128000 | 3.51e-07 | 5.55e-07 | 0.012123 | 0.03637 | mistralai\|Cloudflare |
| 75 | `mistralai/mistral-small-3.2-24b-instruct` | `mistralai/mistral-small-3.2-24b-instruct-2506` | DeepInfra | `deepinfra/fp8/flex` | DeepInfra \| mistralai/mistral-small-3.2-24b-instruct-2506 | 128000 | 7.5e-08 | 2e-07 | 0.002916 | 0.008748 | mistralai\|DeepInfra |
| 76 | `mistralai/pixtral-large-2502` | `mistralai/pixtral-large-2502` | Amazon Bedrock | `amazon-bedrock` | Amazon Bedrock \| mistralai/pixtral-large-2502 | 128000 | 2e-06 | 6e-06 | 0.08043 | 0.24129 | mistralai\|Amazon Bedrock |
| 77 | `moonshotai/kimi-k2.6` | `moonshotai/kimi-k2.6-20260420` | DigitalOcean | `digitalocean` | DigitalOcean \| moonshotai/kimi-k2.6-20260420 | 262144 | 6.5e-07 | 3.41e-06 | 0.03198 | 0.095939 | moonshotai\|DigitalOcean |
| 78 | `moonshotai/kimi-k2.7-code` | `moonshotai/kimi-k2.7-code-20260612` | CoreWeave | `coreweave/int4` | CoreWeave \| moonshotai/kimi-k2.7-code-20260612 | 262144 | 6.3e-07 | 3.5e-06 | 0.031775 | 0.095326 | moonshotai\|CoreWeave |
| 79 | `moonshotai/kimi-k3` | `moonshotai/kimi-k3-20260715` | Wafer | `wafer/fast` | Wafer \| moonshotai/kimi-k3-20260715 | 1048576 | 1.92e-07 | 1.6e-05 | 0.069417 | 0.208252 | moonshotai\|Wafer |
| 80 | `moonshotai/kimi-k3.1-pro` | `moonshotai/kimi-k3.1-pro-20261023` | KT | `kt/mxfp4` | KT \| moonshotai/kimi-k3.1-pro-20261023 | 1048576 | 3e-07 | 8e-06 | 0.040465 | 0.121394 | moonshotai\|KT |
| 81 | `moonshotai/kimi-k3.2-flash` | `moonshotai/kimi-k3.2-flash-20261221` | Fireworks | `fireworks` | Fireworks \| moonshotai/kimi-k3.2-flash-20261221 | 1048576 | 3e-07 | 1.2e-06 | 0.013264 | 0.039793 | moonshotai\|Fireworks |
| 82 | `morph/morph-v3-fast` | `morph/morph-v3-fast` | Morph | `morph/fp8` | Morph \| morph/morph-v3-fast | 262144 | 8e-07 | 1.2e-06 | 0.027372 | 0.082116 | morph |
| 83 | `morph/morph-v3-large` | `morph/morph-v3-large` | Morph | `morph/fp8` | Morph \| morph/morph-v3-large | 262144 | 9e-07 | 1.9e-06 | 0.032994 | 0.09898 | morph |
| 84 | `motif-technologies/motif-3` | `motif-technologies/motif-3` | KT | `kt/nvfp4` | KT \| motif-technologies/motif-3 | 262144 | 3e-07 | 1.2e-06 | 0.013264 | 0.039793 | motif-technologies\|KT |
| 85 | `nex-agi/nex-ic` | `nex-agi/nex-ic-20261217` | Nex AGI | `nex-agi/fp8` | Nex AGI \| nex-agi/nex-ic-20261217 | 262144 | 6e-07 | 2.4e-06 | 0.026529 | 0.079587 | nex-agi |
| 86 | `nvidia/nemotron-3-super-120b-a12b` | `nvidia/nemotron-3-super-120b-a12b-20230311` | DeepInfra | `deepinfra/bf16/flex` | DeepInfra \| nvidia/nemotron-3-super-120b-a12b-20230311 | 262144 | 7.5e-08 | 4e-07 | 0.003716 | 0.011148 | nvidia\|DeepInfra |
| 87 | `nvidia/nemotron-3-ultra-550b-a55b` | `nvidia/nemotron-3-ultra-550b-a55b-20260604` | KT | `kt/nvfp4` | KT \| nvidia/nemotron-3-ultra-550b-a55b-20260604 | 262144 | 3e-07 | 2e-06 | 0.016464 | 0.049393 | nvidia\|KT |
| 88 | `nvidia/nemotron-3.5-lightning` | `nvidia/nemotron-3.5-lightning-20260807` | Darkbloom | `darkbloom/int4` | Darkbloom \| nvidia/nemotron-3.5-lightning-20260807 | 262144 | 5e-08 | 1.6e-07 | 0.002051 | 0.006152 | nvidia\|Darkbloom |
| 89 | `nvidia/nemotron-3.5-super-vl` | `nvidia/nemotron-3.5-super-vl-20261015` | Darkbloom | `darkbloom/nvfp4` | Darkbloom \| nvidia/nemotron-3.5-super-vl-20261015 | 262144 | 1.5e-07 | 4.7e-07 | 0.006112 | 0.018337 | nvidia\|Darkbloom |
| 90 | `openai/gpt-4o-2024-11-20` | `openai/gpt-4o-2024-11-20` | OpenAI | `openai` | OpenAI \| openai/gpt-4o-2024-11-20 | 128000 | 2.5e-06 | 1e-05 | 0.110538 | 0.331613 | openai |
| 91 | `openai/gpt-4o-mini-2024-07-18` | `openai/gpt-4o-mini-2024-07-18` | OpenAI | `openai` | OpenAI \| openai/gpt-4o-mini-2024-07-18 | 128000 | 1.5e-07 | 6e-07 | 0.006632 | 0.019897 | openai |
| 92 | `openai/gpt-oss-120b` | `openai/gpt-oss-120b` | Near AI | `near-ai/fp4` | Near AI \| openai/gpt-oss-120b | 131072 | 9e-08 | 3.6e-07 | 0.003979 | 0.011938 | openai\|Near AI |
| 93 | `openai/gpt-oss-20b` | `openai/gpt-oss-20b` | Darkbloom | `darkbloom/fp4` | Darkbloom \| openai/gpt-oss-20b | 131072 | 3e-08 | 1.3e-07 | 0.001366 | 0.004099 | openai\|Darkbloom |
| 94 | `openai/gpt-oss-safeguard-20b` | `openai/gpt-oss-safeguard-20b` | Amazon Bedrock | `amazon-bedrock/us-east-2` | Amazon Bedrock \| openai/gpt-oss-safeguard-20b | 131072 | 1.7e-07 | 3.6e-07 | 0.006237 | 0.01871 | openai\|Amazon Bedrock |
| 95 | `particle-ai/particle-1` | `particle-ai/particle-1-20261027` | Particle AI | `particle-ai/fp8` | Particle AI \| particle-ai/particle-1-20261027 | 1048576 | 7e-08 | 5e-07 | 0.003975 | 0.011925 | particle-ai |
| 96 | `prime-intellect/intellect-4` | `prime-intellect/intellect-4-20261218` | PrimeIntellect | `primeintellect/mxfp8` | PrimeIntellect \| prime-intellect/intellect-4-20261218 | 1048576 | 1e-07 | 4e-07 | 0.004422 | 0.013265 | prime-intellect |
| 97 | `prism-ml/ternary-bonsai-2-27b` | `prism-ml/ternary-bonsai-2-27b-20260918` | Darkbloom | `darkbloom/int4` | Darkbloom \| prism-ml/ternary-bonsai-2-27b-20260918 | 262144 | 7.5e-08 | 5e-07 | 0.004116 | 0.012348 | prism-ml\|Darkbloom |
| 98 | `prism-ml/ternary-bonsai-2-9b` | `prism-ml/ternary-bonsai-2-9b-20261015` | Darkbloom | `darkbloom/int4` | Darkbloom \| prism-ml/ternary-bonsai-2-9b-20261015 | 262144 | 8e-08 | 1.3e-07 | 0.002777 | 0.008332 | prism-ml\|Darkbloom |
| 99 | `qwen/qwen-plus` | `qwen/qwen-plus-2025-01-25` | Alibaba | `alibaba` | Alibaba \| qwen/qwen-plus-2025-01-25 | 1000000 | 9.75e-07 | 2.34e-06 | 0.03687 | 0.110609 | qwen\|Alibaba |
| 100 | `qwen/qwen2.5-vl-72b-instruct` | `qwen/qwen2.5-vl-72b-instruct` | Parasail | `parasail/fp8` | Parasail \| qwen/qwen2.5-vl-72b-instruct | 128000 | 8e-07 | 1e-06 | 0.026572 | 0.079716 | qwen\|Parasail |
| 101 | `qwen/qwen3-235b-a22b-2507` | `qwen/qwen3-235b-a22b-07-25` | DeepInfra | `deepinfra/fp8/flex` | DeepInfra \| qwen/qwen3-235b-a22b-07-25 | 262144 | 9e-08 | 5.5e-07 | 0.004739 | 0.014218 | qwen\|DeepInfra |
| 102 | `qwen/qwen3-30b-a3b-instruct-2507` | `qwen/qwen3-30b-a3b-instruct-2507` | SiliconFlow | `siliconflow/fp8` | SiliconFlow \| qwen/qwen3-30b-a3b-instruct-2507 | 262144 | 1e-07 | 3.2e-07 | 0.004102 | 0.012304 | qwen\|SiliconFlow |
| 103 | `qwen/qwen3-coder` | `qwen/qwen3-coder-480b-a35b-07-25` | DeepInfra | `deepinfra/turbo` | DeepInfra \| qwen/qwen3-coder-480b-a35b-07-25 | 262144 | 3e-07 | 1e-06 | 0.012464 | 0.037393 | qwen\|DeepInfra |
| 104 | `qwen/qwen3-coder-30b-a3b-instruct` | `qwen/qwen3-coder-30b-a3b-instruct` | SiliconFlow | `siliconflow/fp8` | SiliconFlow \| qwen/qwen3-coder-30b-a3b-instruct | 262144 | 7e-08 | 2.8e-07 | 0.003095 | 0.009285 | qwen\|SiliconFlow |
| 105 | `qwen/qwen3-coder-flash` | `qwen/qwen3-coder-flash` | Alibaba | `alibaba` | Alibaba \| qwen/qwen3-coder-flash | 1000000 | 6.5e-07 | 2.6e-06 | 0.02874 | 0.086219 | qwen\|Alibaba |
| 106 | `qwen/qwen3-coder-next` | `qwen/qwen3-coder-next-2025-02-03` | Chutes | `chutes/fp4` | Chutes \| qwen/qwen3-coder-next-2025-02-03 | 262144 | 1.2e-07 | 8e-07 | 0.006586 | 0.019757 | qwen\|Chutes |
| 107 | `qwen/qwen3-next-80b-a3b-instruct` | `qwen/qwen3-next-80b-a3b-instruct-2509` | DeepInfra | `deepinfra/fp8/flex` | DeepInfra \| qwen/qwen3-next-80b-a3b-instruct-2509 | 262144 | 9e-08 | 1.1e-06 | 0.006939 | 0.020818 | qwen\|DeepInfra |
| 108 | `qwen/qwen3-vl-235b-a22b-instruct` | `qwen/qwen3-vl-235b-a22b-instruct` | DeepInfra | `deepinfra/fp8` | DeepInfra \| qwen/qwen3-vl-235b-a22b-instruct | 262144 | 2.1e-07 | 1.9e-06 | 0.013525 | 0.040575 | qwen\|DeepInfra |
| 109 | `qwen/qwen3-vl-30b-a3b-instruct` | `qwen/qwen3-vl-30b-a3b-instruct` | DeepInfra | `deepinfra/fp8` | DeepInfra \| qwen/qwen3-vl-30b-a3b-instruct | 262144 | 1.5e-07 | 6e-07 | 0.006632 | 0.019897 | qwen\|DeepInfra |
| 110 | `qwen/qwen3-vl-8b-instruct` | `qwen/qwen3-vl-8b-instruct` | Parasail | `parasail/bf16` | Parasail \| qwen/qwen3-vl-8b-instruct | 262144 | 2.5e-07 | 7.5e-07 | 0.010054 | 0.030161 | qwen\|Parasail |
| 111 | `qwen/qwen3.5-122b-a10b` | `qwen/qwen3.5-122b-a10b-20260224` | Alibaba | `alibaba` | Alibaba \| qwen/qwen3.5-122b-a10b-20260224 | 262144 | 2.6e-07 | 2.08e-06 | 0.015656 | 0.046968 | qwen\|Alibaba |
| 112 | `qwen/qwen3.5-27b` | `qwen/qwen3.5-27b-20260224` | Alibaba | `alibaba` | Alibaba \| qwen/qwen3.5-27b-20260224 | 262144 | 2.6e-07 | 2.6e-06 | 0.017736 | 0.053208 | qwen\|Alibaba |
| 113 | `qwen/qwen3.5-35b-a3b` | `qwen/qwen3.5-35b-a3b-20260224` | Darkbloom | `darkbloom/fp4` | Darkbloom \| qwen/qwen3.5-35b-a3b-20260224 | 262144 | 1.4e-07 | 1e-06 | 0.00795 | 0.02385 | qwen\|Darkbloom |
| 114 | `qwen/qwen3.5-397b-a17b` | `qwen/qwen3.5-397b-a17b-20260216` | DeepInfra | `deepinfra/fp8/flex` | DeepInfra \| qwen/qwen3.5-397b-a17b-20260216 | 262144 | 5e-07 | 3.6e-06 | 0.028507 | 0.085523 | qwen\|DeepInfra |
| 115 | `qwen/qwen3.5-9b` | `qwen/qwen3.5-9b-20260310` | PrimeIntellect | `primeintellect/flex` | PrimeIntellect \| qwen/qwen3.5-9b-20260310 | 262144 | 8.5e-08 | 1.25e-07 | 0.002898 | 0.008695 | qwen\|PrimeIntellect |
| 116 | `qwen/qwen3.5-flash-02-23` | `qwen/qwen3.5-flash-20260224` | Alibaba | `alibaba` | Alibaba \| qwen/qwen3.5-flash-20260224 | 1000000 | 6.5e-08 | 2.6e-07 | 0.002874 | 0.008622 | qwen\|Alibaba |
| 117 | `qwen/qwen3.5-plus-02-15` | `qwen/qwen3.5-plus-20260216` | Alibaba | `alibaba` | Alibaba \| qwen/qwen3.5-plus-20260216 | 1000000 | 3.25e-07 | 1.95e-06 | 0.01697 | 0.05091 | qwen\|Alibaba |
| 118 | `qwen/qwen3.5-plus-20260420` | `qwen/qwen3.5-plus-20260420` | Alibaba | `alibaba` | Alibaba \| qwen/qwen3.5-plus-20260420 | 1000000 | 4.6875e-07 | 2.25e-06 | 0.022226 | 0.066677 | qwen\|Alibaba |
| 119 | `qwen/qwen3.6-27b` | `qwen/qwen3.6-27b-20260422` | DeepInfra | `deepinfra/fp8/flex` | DeepInfra \| qwen/qwen3.6-27b-20260422 | 262144 | 3.2e-07 | 3.2e-06 | 0.021829 | 0.065486 | qwen\|DeepInfra |
| 120 | `qwen/qwen3.6-35b-a3b` | `qwen/qwen3.6-35b-a3b-20260415` | Darkbloom | `darkbloom/fp4` | Darkbloom \| qwen/qwen3.6-35b-a3b-20260415 | 262144 | 1.2e-07 | 9e-07 | 0.006986 | 0.020957 | qwen\|Darkbloom |
| 121 | `qwen/qwen3.6-plus` | `qwen/qwen3.6-plus-04-02` | Alibaba | `alibaba` | Alibaba \| qwen/qwen3.6-plus-04-02 | 1000000 | 1.625e-06 | 3.9e-06 | 0.061449 | 0.184348 | qwen\|Alibaba |
| 122 | `qwen/qwen3.7-flash` | `qwen/qwen3.7-flash-20260727` | Alibaba | `alibaba` | Alibaba \| qwen/qwen3.7-flash-20260727 | 1000000 | 2.5e-07 | 8e-07 | 0.010254 | 0.030761 | qwen\|Alibaba |
| 123 | `qwen/qwen3.7-max` | `qwen/qwen3.7-max-20260520` | Alibaba | `alibaba` | Alibaba \| qwen/qwen3.7-max-20260520 | 1000000 | 1.84375e-06 | 4.425e-06 | 0.069721 | 0.209164 | qwen\|Alibaba |
| 124 | `qwen/qwen3.7-plus` | `qwen/qwen3.7-plus-20260602` | Alibaba | `alibaba/us-east-1` | Alibaba \| qwen/qwen3.7-plus-20260602 | 1000000 | 1.2e-06 | 3.84e-06 | 0.049218 | 0.147654 | qwen\|Alibaba |
| 125 | `qwen/qwen3.8-27b` | `qwen/qwen3.8-27b-20260814` | PrimeIntellect | `primeintellect/flex` | PrimeIntellect \| qwen/qwen3.8-27b-20260814 | 262144 | 6e-08 | 1.96e-06 | 0.009533 | 0.028599 | qwen\|PrimeIntellect |
| 126 | `qwen/qwen3.8-flash` | `qwen/qwen3.8-flash-20260826` | Alibaba | `alibaba/us-east-1` | Alibaba \| qwen/qwen3.8-flash-20260826 | 1000000 | 2e-07 | 4.7e-07 | 0.007523 | 0.022569 | qwen\|Alibaba |
| 127 | `qwen/qwen3.8-max-0902` | `qwen/qwen3.8-max-20260902` | Alibaba | `alibaba/us-east-1` | Alibaba \| qwen/qwen3.8-max-20260902 | 1000000 | 2.5e-06 | 6e-06 | 0.094537 | 0.283612 | qwen\|Alibaba |
| 128 | `qwen/qwen3.8-max-prime` | `qwen/qwen3.8-max-prime-20260923` | Alibaba | `alibaba` | Alibaba \| qwen/qwen3.8-max-prime-20260923 | 1000000 | 4e-06 | 1.2e-05 | 0.16086 | 0.48258 | qwen\|Alibaba |
| 129 | `qwen/qwen3.8-omni-flash` | `qwen/qwen3.8-omni-flash-20260918` | Alibaba | `alibaba` | Alibaba \| qwen/qwen3.8-omni-flash-20260918 | 1000000 | 1.5e-07 | 4.7e-07 | 0.006112 | 0.018337 | qwen\|Alibaba |
| 130 | `radixark/daisyrose-27b` | `radixark/daisyrose-27b-20261120` | DeepInfra | `deepinfra/fp8` | DeepInfra \| radixark/daisyrose-27b-20261120 | 262144 | 2e-07 | 2.5e-06 | 0.015643 | 0.046929 | radixark\|DeepInfra |
| 131 | `reflection/beam-1.0-501b-a23b` | `reflection/beam-1.0-501b-a23b-20261016` | Reflection | `reflection` | Reflection \| reflection/beam-1.0-501b-a23b-20261016 | 1048576 | 2.6e-07 | 1e-06 | 0.011336 | 0.034008 | reflection |
| 132 | `rekaai/reka-flash-3` | `rekaai/reka-flash-3` | Reka | `reka` | Reka \| rekaai/reka-flash-3 | 65536 | 1e-07 | 2e-07 | 0.003621 | 0.010864 | rekaai\|Reka |
| 133 | `relace/relace-search` | `relace/relace-search-20251208` | Relace | `relace/bf16` | Relace \| relace/relace-search-20251208 | 256000 | 1e-06 | 3e-06 | 0.040215 | 0.120645 | relace |
| 134 | `ricursiveai/ripple-65b-preview` | `ricursiveai/ripple-65b-preview-20261104` | Together | `together` | Together \| ricursiveai/ripple-65b-preview-20261104 | 131072 | 2e-07 | 6e-07 | 0.008043 | 0.024129 | ricursiveai\|Together |
| 135 | `stepfun/step-3.7-flash` | `stepfun/step-3.7-flash-20260528` | StepFun | `stepfun/fp8` | StepFun \| stepfun/step-3.7-flash-20260528 | 256000 | 2e-07 | 1.15e-06 | 0.010243 | 0.030729 | stepfun |
| 136 | `stepfun/step-5` | `stepfun/step-5-20261130` | Together | `together` | Together \| stepfun/step-5-20261130 | 1048576 | 1e-06 | 2.7e-06 | 0.039015 | 0.117045 | stepfun\|Together |
| 137 | `tencent/hy4-flash` | `tencent/hy4-flash-20261116` | Fireworks | `fireworks/spot` | Fireworks \| tencent/hy4-flash-20261116 | 524288 | 5e-08 | 2e-07 | 0.002211 | 0.006632 | tencent\|Fireworks |
| 138 | `thedrummer/cydonia-24b-v4.1` | `thedrummer/cydonia-24b-v4.1` | Parasail | `parasail/bf16` | Parasail \| thedrummer/cydonia-24b-v4.1 | 131072 | 3e-07 | 5e-07 | 0.010464 | 0.031393 | thedrummer\|Parasail |
| 139 | `thedrummer/unslopnemo-12b` | `thedrummer/unslopnemo-12b` | Parasail | `parasail/bf16` | Parasail \| thedrummer/unslopnemo-12b | 1024000 | 4e-07 | 4e-07 | 0.012886 | 0.038658 | thedrummer\|Parasail |
| 140 | `thinkingmachines/inkling` | `thinkingmachines/inkling-20260715` | Modal | `modal/nvfp4` | Modal \| thinkingmachines/inkling-20260715 | 1048576 | 1.2e-06 | 5e-06 | 0.053858 | 0.161574 | thinkingmachines\|Modal |
| 141 | `thinkingmachines/inkling-2-mini` | `thinkingmachines/inkling-2-mini-20261120` | Darkbloom | `darkbloom/nvfp4` | Darkbloom \| thinkingmachines/inkling-2-mini-20261120 | 1048576 | 2.475e-08 | 9.9e-08 | 0.001094 | 0.003283 | thinkingmachines\|Darkbloom |
| 142 | `thinkingmachines/inkling-2-small` | `thinkingmachines/inkling-2-small-20261107` | PrimeIntellect | `primeintellect/flex` | PrimeIntellect \| thinkingmachines/inkling-2-small-20261107 | 1048576 | 1.9e-07 | 1.5e-06 | 0.011361 | 0.034083 | thinkingmachines\|PrimeIntellect |
| 143 | `tngtech/deepseek-r1t2-chimera` | `tngtech/deepseek-r1t2-chimera` | Featherless | `featherless/fp4` | Featherless \| tngtech/deepseek-r1t2-chimera | 131072 | 1e-06 | 2.625e-06 | 0.038715 | 0.116145 | tngtech\|Featherless |
| 144 | `writer/palmyra-x5` | `writer/palmyra-x5-20250428` | Amazon Bedrock | `amazon-bedrock` | Amazon Bedrock \| writer/palmyra-x5-20250428 | 1040000 | 6e-07 | 6e-06 | 0.040929 | 0.122787 | writer\|Amazon Bedrock |
| 145 | `xiaomi/mimo-v2.6-flash-mopd` | `xiaomi/mimo-v2.6-flash-mopd-20260927` | Featherless | `featherless/fp8` | Featherless \| xiaomi/mimo-v2.6-flash-mopd-20260927 | 1048576 | 5e-07 | 1e-06 | 0.018107 | 0.054322 | xiaomi\|Featherless |
| 146 | `xiaomi/mimo-v2.6-pro-ultraspeed` | `xiaomi/mimo-v2.6-pro-ultraspeed-20260921` | Xiaomi | `xiaomi/fp8` | Xiaomi \| xiaomi/mimo-v2.6-pro-ultraspeed-20260921 | 1048576 | 4.35e-06 | 8.7e-06 | 0.157535 | 0.472606 | xiaomi |
| 147 | `z-ai/glm-4.5-air` | `z-ai/glm-4.5-air` | SiliconFlow | `siliconflow/fp8` | SiliconFlow \| z-ai/glm-4.5-air | 131072 | 2e-07 | 1.1e-06 | 0.010043 | 0.030129 | z-ai\|SiliconFlow |
| 148 | `z-ai/glm-4.6` | `z-ai/glm-4.6` | DeepInfra | `deepinfra/fp4/flex` | DeepInfra \| z-ai/glm-4.6 | 202752 | 5e-07 | 2e-06 | 0.022107 | 0.066322 | z-ai\|DeepInfra |
| 149 | `z-ai/glm-4.6v` | `z-ai/glm-4.6-20251208` | Z.AI | `z-ai/fp8` | Z.AI \| z-ai/glm-4.6-20251208 | 131072 | 3e-07 | 9e-07 | 0.012064 | 0.036193 | z-ai\|Z.AI |
| 150 | `z-ai/glm-4.7` | `z-ai/glm-4.7-20251222` | DeepInfra | `deepinfra/fp4/flex` | DeepInfra \| z-ai/glm-4.7-20251222 | 202752 | 4e-07 | 1.75e-06 | 0.018286 | 0.054858 | z-ai\|DeepInfra |
| 151 | `z-ai/glm-4.7-flash` | `z-ai/glm-4.7-flash-20260119` | Cloudflare | `cloudflare` | Cloudflare \| z-ai/glm-4.7-flash-20260119 | 131072 | 6.05e-08 | 4e-07 | 0.003307 | 0.009921 | z-ai\|Cloudflare |
| 152 | `z-ai/glm-5.2` | `z-ai/glm-5.2-20260616` | Wafer | `wafer/us` | Wafer \| z-ai/glm-5.2-20260616 | 1048576 | 6.5e-08 | 5.2e-06 | 0.022634 | 0.067902 | z-ai\|Wafer |
| 153 | `z-ai/glm-5.3` | `z-ai/glm-5.3-20260816` | Wafer | `wafer/us` | Wafer \| z-ai/glm-5.3-20260816 | 1048576 | 7.74e-08 | 1.554e-06 | 0.0084 | 0.0252 | z-ai\|Wafer |
| 154 | `z-ai/glm-5.3-flash` | `z-ai/glm-5.3-flash-20260826` | Fireworks | `fireworks/spot/flex` | Fireworks \| z-ai/glm-5.3-flash-20260826 | 1048576 | 7.5e-08 | 2.5e-07 | 0.003116 | 0.009348 | z-ai\|Fireworks |
| 155 | `z-ai/glm-5.3-flashx` | `z-ai/glm-5.3-flashx-20260918` | Z.AI | `z-ai/fp8` | Z.AI \| z-ai/glm-5.3-flashx-20260918 | 1048576 | 3.7e-07 | 1.25e-06 | 0.01544 | 0.046319 | z-ai\|Z.AI |
| 156 | `z-ai/glm-5.3-flashx-legal` | `z-ai/glm-5.3-flashx-legal-20261102` | Z.AI | `z-ai/fp8` | Z.AI \| z-ai/glm-5.3-flashx-legal-20261102 | 1048576 | 3.7e-07 | 1.25e-06 | 0.01544 | 0.046319 | z-ai\|Z.AI |
| 157 | `z-ai/glm-5.3-prime` | `z-ai/glm-5.3-prime-20260921` | Alibaba | `alibaba` | Alibaba \| z-ai/glm-5.3-prime-20260921 | 1000000 | 1.68e-06 | 5.28e-06 | 0.068521 | 0.205564 | z-ai\|Alibaba |
| 158 | `z-ai/glm-5.4` | `z-ai/glm-5.4-20261202` | Thinking Machines | `thinkingmachines/fp4` | Thinking Machines \| z-ai/glm-5.4-20261202 | 1048576 | 1.4e-06 | 4.4e-06 | 0.057101 | 0.171303 | z-ai\|Thinking Machines |
| 159 | `z-ai/glm-5v-turbo` | `z-ai/glm-5v-turbo-20260401` | Z.AI | `z-ai/fp8` | Z.AI \| z-ai/glm-5v-turbo-20260401 | 202752 | 1.2e-06 | 4e-06 | 0.049858 | 0.149574 | z-ai\|Z.AI |

### 5.3. Dominios finales (89)

| Dominio | Candidatos elegibles |
|---|---|
| aion-labs | 5 |
| amazon\|Amazon Bedrock | 4 |
| amazon\|Doubleword | 1 |
| baidu | 2 |
| bytedance-seed\|Seed | 3 |
| cognitivecomputations\|Venice | 1 |
| cohere | 4 |
| deepseek\|Cohere | 1 |
| deepseek\|DeepInfra | 3 |
| deepseek\|SiliconFlow | 5 |
| deepseek\|Wafer | 3 |
| elorian\|Together | 1 |
| google\|Darkbloom | 1 |
| google\|DeepInfra | 2 |
| google\|Parasail | 1 |
| google\|PrimeIntellect | 1 |
| ibm-granite\|CoreWeave | 1 |
| inclusionai\|Ant Digital | 1 |
| inclusionai\|Featherless | 1 |
| inference-net | 2 |
| kt | 1 |
| liquid | 2 |
| meta | 1 |
| meta-llama\|Amazon Bedrock | 1 |
| meta-llama\|DeepInfra | 4 |
| meta-llama\|Parasail | 2 |
| meta\|Azure | 2 |
| meta\|DeepInfra | 1 |
| meta\|Google | 1 |
| meta\|Io Net | 1 |
| meta\|Modal | 1 |
| minimax | 1 |
| minimax\|DeepInfra | 1 |
| minimax\|DigitalOcean | 1 |
| minimax\|Groq | 1 |
| minimax\|Modal | 1 |
| mistralai\|Amazon Bedrock | 2 |
| mistralai\|Cloudflare | 1 |
| mistralai\|DeepInfra | 2 |
| mistralai\|Mistral | 6 |
| moonshotai\|CoreWeave | 1 |
| moonshotai\|DigitalOcean | 1 |
| moonshotai\|Fireworks | 1 |
| moonshotai\|KT | 1 |
| moonshotai\|Wafer | 1 |
| morph | 2 |
| motif-technologies\|KT | 1 |
| nex-agi | 1 |
| nvidia\|Darkbloom | 2 |
| nvidia\|DeepInfra | 1 |
| nvidia\|KT | 1 |
| openai | 2 |
| openai\|Amazon Bedrock | 1 |
| openai\|Darkbloom | 1 |
| openai\|Near AI | 1 |
| particle-ai | 1 |
| prime-intellect | 1 |
| prism-ml\|Darkbloom | 2 |
| qwen\|Alibaba | 15 |
| qwen\|Chutes | 1 |
| qwen\|Darkbloom | 2 |
| qwen\|DeepInfra | 7 |
| qwen\|Parasail | 2 |
| qwen\|PrimeIntellect | 2 |
| qwen\|SiliconFlow | 2 |
| radixark\|DeepInfra | 1 |
| reflection | 1 |
| rekaai\|Reka | 1 |
| relace | 1 |
| ricursiveai\|Together | 1 |
| stepfun | 1 |
| stepfun\|Together | 1 |
| tencent\|Fireworks | 1 |
| thedrummer\|Parasail | 2 |
| thinkingmachines\|Darkbloom | 1 |
| thinkingmachines\|Modal | 1 |
| thinkingmachines\|PrimeIntellect | 1 |
| tngtech\|Featherless | 1 |
| writer\|Amazon Bedrock | 1 |
| xiaomi | 1 |
| xiaomi\|Featherless | 1 |
| z-ai\|Alibaba | 1 |
| z-ai\|Cloudflare | 1 |
| z-ai\|DeepInfra | 2 |
| z-ai\|Fireworks | 1 |
| z-ai\|SiliconFlow | 1 |
| z-ai\|Thinking Machines | 1 |
| z-ai\|Wafer | 2 |
| z-ai\|Z.AI | 4 |

---

## 6. Qué no cambia

- El mecanismo, la vara, la geometría, la política de puntuación y la regla determinista de PR-SN-10: intactos (el diseño con APTO no se toca).
- Los bytes del catálogo y de los endpoints congelados: las mismas huellas de P1a; este delta corrige su descripción, no sus bytes.
- El aparato de libros, los rangos de equivalencia y los patrones de P1a §§6–7: intactos.
- El clasificador T/V: byte a byte el de P1a.
- La cadena drand, la regla de la ronda, las derivaciones y el compromiso de S: intactos; solo se reinicia T0 con la entrega de este delta, conforme al fallo.
- Las envolventes (§6) y el suelo de 2,00 $: intactos. §3.5.2 se verificará en P1b con la cota completa de §2.
- El orden de llamada, el rescate único por candidato y la parada de §§3.6–3.7: intactos; este delta solo fija la capa que los ejecuta.

## 7. Qué sigue

La revisión expresa de Eve sobre este delta (P1a corregido). Hasta ella y hasta la llegada del nuevo T0 (entrega de este delta + 24 h) no se abre P1b. P1b seguirá requiriendo su revisión expresa antes de la primera llamada de cualificación, con la verificación de §3.5.2 hecha sobre la escalera real y la cota completa de este delta.

**Gasto de este delta: 0 $** (ninguna llamada de pago, ningún uso de entropía; solo trabajo local sobre los bytes congelados).
