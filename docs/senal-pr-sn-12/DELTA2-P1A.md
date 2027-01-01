# PR-SN-10 — SEGUNDO DELTA DE CIERRE DE LA PREPARACIÓN P1a (D1 y D2)

**Instrumento:** PR-SN-10. **Fase:** segundo delta de cierre de P1a, exigido por el fallo de Eve sobre el primer delta (su informe, `cepa-sn10-delta-p1a-veredicto-eve.md`).
**Base:** primer delta, raíz `21bdd7608b66a7131632447bdd139fde3c801e2b37033445337dae079955929b`; paquete P1a, raíz `16c88b91e30eaa2b1234fe13ebd58722bde42cf35de111cd0acb52706860a8c1`; diseño y prerregistro con APTO sobre la raíz `bee4f487178785e514a5c4c505b4132aaa62ac9abfdfe0500c489ca3303b181a`.
**Alcance:** solo los dos puntos del fallo (D1 tipificación heredada, D2 completitud de fuentes en búsqueda y descuento) y el recálculo derivado de D2. Los reparos R1–R4 quedaron cerrados en sustancia por el fallo y no se reabren. No se mueven mecanismo, vara, banquillo, libros, rangos, patrones, derivaciones ni envolventes. **Gasto de este delta: 0 $** — ninguna llamada de pago y ningún uso de entropía: todo el trabajo es local sobre los bytes ya congelados.

**Destino de este paquete (decisión del fundador, 2027-01-01).** Este paquete no se entrega a Eve como delta de SN-10: por decisión expresa del fundador, SN-10 se cierra NO_EVALUADA — el error fue su espera de entropía de 24 horas, contraria a su norma de ritmo: ningún diseño nuevo incluye esperas fijadas por reloj de muchas horas — y el mismo instrumento se relanza como SN-11 cambiando solo la entropía (primera ronda pública tras el APTO expreso de Eve a la preparación; la garantía aprobación→entropía se conserva). Este paquete pasa, tal cual, como **herencia verificada de la preparación de SN-11**: los cierres D1 y D2, con sus baterías ejecutadas, son los que SN-11 hereda. El compromiso de S se mantiene: S no ha cambiado, sigue solo en el PC y su compromiso sigue publicado antes de E: `SHA-256(S) = c9d20e69e7eac08a247ec89089fdbf8b49f68de6ae57c594935aeaad7f72a540`.

---

## 0. Diff declarado contra el primer delta (raíz `21bdd7608b66a7131632447bdd139fde3c801e2b37033445337dae079955929b`)

| Pieza | Estado en este segundo delta | Huella / nota |
|---|---|---|
| `llamada_sn10.py` | **CAMBIA solo en la derivación del tipo heredado (D1, §1)**: función de derivación nueva que reproduce la tipificación de SN-9 caso a caso, campo nuevo `contenido_heredado_sn9` en el registro íntegro y el fallo al escribir el registro tipado como RESPUESTA_RECIBIDA. El cuerpo de la llamada, el registro íntegro, el asiento de gasto y el registro del clasificador (incluido su campo `completada`) no cambian. | `c473533dfae78e7f6ac8397993459881dc7cbe55d070143f0f968446d4a5fd07` |
| `bateria_equivalencia_sn9.py` | **NUEVA** — la batería de equivalencia de D1 contra la pieza heredada (§1) | `93f3e8addb21eb0b6513c833e1e96a7e2aa3ce14e5d370bc28c622be4e7ea675` |
| `elegibilidad_sn10_delta2.py` | **NUEVA** — sustituye a `elegibilidad_sn10_delta.py` solo en las dos reglas de D2 (§2); el resto es, función a función, el mismo código, y reproduce y comprueba primero P1a (202) y después el primer delta (159, con sus 43 exclusiones id y motivo a motivo) antes de aplicar D2. | `2c999b3e6be5758100488e85a672d32d131ec3ec0e5a56c922381a5140930ecb` |
| `elegibilidad-delta2-resultado.json` | **NUEVO** — el recálculo derivado completo (§3) | en el manifiesto |
| `bateria_llamada_sn10.py` | **sin cambios**; copia byte a byte de la del primer delta (comprobado por huella contra su paquete al generar este documento) | `e47128c632df6f91f8c77f3a36573b60d60c4d38d22b54be2407b450a026853c` |
| `clasificar_respuesta_cruda.py` | **sin cambios**; copia byte a byte de la de P1a y del primer delta (comprobado igual) | `9f8f3a73c85e34f3a060305003122d57beaa700ff60ece6eec291d415e0eaefb` |
| `DELTA-P1A.md` | **sin cambios en sus bytes**, con una corrección expresa: su §1 declaraba la derivación del tipo heredado como «la correspondencia que aplicaba la función heredada» con tres reglas que no la reproducían; esa declaración queda corregida por el §1 de este documento, que es el que manda sobre la tipificación. | — |
| `jueces_sn9_comun.py` (aparato heredado, P1a §6) | **sin cambios** | `f10d564cf8c58b01558fa466f87fd11588b1b16318a17cae3845d1a00331c85c`; es la referencia ejecutada de la batería de equivalencia |
| `catalogo-congelado.json`, `catalogo-endpoints.json`, `metricas-sn9.json`, `drand-cadena-info.json` | **sin cambios, no se recopian** | `e7130ef8175bbad771ad86c4eff3fb717f1b00b34290467bfdc3f21098a66a24`, `68bc44977b5be0c57a31bdb67127fc462a3ba6cc1ff4f227f618aa9b2ff7af0b`, `c155da3bfd4de2942906f97ed21aa0596fe6a11ccbc4c4b93797b75170031d82`, `fcf35be5d74f73c785df566af0914881d18a5c5c9c875d530407295620cbd927` (las de P1a) |
| Resto del aparato de P1a §6 y del primer delta | **sin cambios** | las huellas de P1a §6 y del manifiesto del primer delta |
| `generar_doc_delta2.py`, `construir_delta2_p1a.py` | NUEVAS — construcción de este paquete | en el manifiesto |

La carta y el manifiesto de este delta quedan fuera de la raíz, como en P1a y en el primer delta.

---

## 1. D1 — La derivación del tipo reproduce la tipificación heredada de SN-9

**La discrepancia.** El primer delta declaraba que la derivación del tipo heredado de `llamada_sn10.py` era «la correspondencia que aplicaba la función heredada», pero derivaba de la marca `completada` del clasificador, que no es la tipificación de SN-9. Los casos del fallo: (a) con HTTP 200, contenido válido y coste ilegible, la heredada levantaba `RespuestaRecibida` (exige el coste antes de mirar el contenido) y la nueva derivaba COMPLETADA; (b) sin `finish_reason`, o con campo `error` pero contenido y coste válidos, la heredada devolvía el contenido (COMPLETADA) y la nueva derivaba RESPUESTA_RECIBIDA, porque la marca del clasificador exige `finish_reason` y ausencia de error. La revisión sobre bytes encontró un tercer caso de la misma clase: (c) con el contenido en lista de partes, la heredada no extrae texto — el contenido pasa tal cual y la construcción del asiento revienta fuera de todo tipo (ver el párrafo de honestidad) — mientras la nueva extraía el texto y derivaba COMPLETADA.

**El cierre.** Se corrige SOLO la derivación del tipo para el juicio: la pieza deriva ahora el tipo reproduciendo, decisión a decisión y en el mismo orden, lo que la función `llamar` de `jueces_sn9_comun.py` hacía con la misma respuesta. No se declara ninguna versión estricta como delta de diseño. La correspondencia corregida:

| Caso (en el orden en que la heredada decide) | Tipo derivado |
|---|---|
| Sin clave, error de transporte o de lectura (incluida la lectura interrumpida), o estado HTTP distinto de 200 | SIN_RESPUESTA |
| Con 200: el cuerpo no es un objeto JSON utilizable (no parsea, o parsea a algo que no es objeto) | RESPUESTA_RECIBIDA |
| Con 200 y objeto: `usage.cost` no es legible como número (ausente, null o no numérico) — la heredada lo exige ANTES de mirar el contenido | RESPUESTA_RECIBIDA |
| Con 200, objeto y coste legible: la forma choices/mensaje no permite extraer el campo `content` (sin choices, choices vacío o no lista, primer elemento no objeto, sin clave `message`, mensaje no objeto) | RESPUESTA_RECIBIDA |
| El contenido extraído es una cadena (también la vacía) o un valor falso no cadena (null, false, 0, lista o dict vacíos: la heredada lo trataba como cadena vacía) | COMPLETADA, con ese contenido (la cadena, o la vacía) |
| El contenido extraído es un valor veraz que no es cadena (lista de partes, número, objeto) | RESPUESTA_RECIBIDA (ver el párrafo de honestidad) |
| El registro de la llamada o el asiento de gasto no se pueden escribir | RESPUESTA_RECIBIDA |

La heredada no mira `finish_reason` ni el campo `error`: con contenido y coste válidos devuelve el contenido aunque falte el primero o conste el segundo, y la derivación corregida hace lo mismo. El registro íntegro lleva además el campo `contenido_heredado_sn9`: el contenido que la heredada habría devuelto cuando el tipo es COMPLETADA, y null en los demás casos.

**Honestidad sobre los casos sin tipo heredado.** Hay respuestas ante las que la función heredada no devuelve ningún tipo: revienta con una excepción no tipada fuera de su correspondencia (el cuerpo que parsea a una lista; el `usage` presente pero no objeto; el contenido veraz no cadena, que revienta al construir el asiento). En SN-9 esos casos no se dieron; si se dieran, la corrida heredada se habría detenido ahí, sin tipo que heredar. La derivación de este delta devuelve RESPUESTA_RECIBIDA en esos casos — el tipo que la regla de sustitución del juicio puede consumir para una respuesta recibida que no completó — y la batería los lista como lo que son: casos en los que la heredada no tipa y la derivación asienta RESPUESTA_RECIBIDA. No se declara equivalencia donde la heredada no produce resultado.

**Batería de equivalencia ejecutada** (`bateria_equivalencia_sn9.py`): ejecuta cada caso contra la pieza heredada real — importada por ruta, con su huella comprobada al arrancar contra la fijada en P1a §6 (`f10d564cf8c58b01558fa466f87fd11588b1b16318a17cae3845d1a00331c85c`), con el transporte y la clave sustituidos en memoria, sin ninguna llamada real — y contra `llamar_sn10` con el transporte inyectado, y comprueba que el tipo derivado, el tipo heredado y el esperado coinciden, y en COMPLETADA también el contenido y el coste: **35/35 casos equivalentes**. Cubre los tres casos del fallo y de la revisión (coste ilegible con contenido válido; sin `finish_reason`; error con contenido y coste válidos; contenido en lista de partes), la ausencia de clave, el fallo de transporte, los HTTP 500/429/404, la lectura interrumpida, el cuerpo no JSON y el JSON no objeto, el coste ausente/null/cadena no numérica/cadena numérica/cero, las formas rotas de choices y mensaje, el contenido ausente/null/vacío/numérico/objeto, el `usage` no objeto, el fallo al escribir el asiento en ambas piezas y el camino feliz. Las baterías del primer delta, sin tocar lo que no es D1, siguen en **22/22 casos correctos** (capa de llamada) y **22/22 casos correctos** (clasificador).

**La T/V de cualificación no se toca:** es la del clasificador congelado sobre el registro del clasificador, que este delta no modifica; el tipo derivado es solo para el juicio.

---

## 2. D2 — Búsqueda y descuento miran todas las fuentes congeladas

**La discrepancia.** Las exclusiones por `web_search` y por `discount` del primer delta miraban solo el `pricing` del endpoint fijado. Con el principio de la tarifa aplicable del propio primer delta — el máximo de todas las cifras congeladas, porque ninguna fuente manda sobre la otra —, una cifra de búsqueda o de descuento no nula en cualquier fuente congelada del modelo queda fuera de la cota igual que si constara en el endpoint fijado.

**La regla completada.** Para cada uno de los dos campos, la exclusión mira: la base y cada override del `pricing` del endpoint fijado, y la base y cada override del `pricing` de catálogo. Aplicada sobre el conjunto final del primer delta (159), excluye exactamente dos candidatos, ambos por búsqueda declarada en el pricing de catálogo (§3.1). La misma completitud vale para `discount`: en el conjunto de 159 no sobrevive ningún `discount` en ninguna fuente (el censo de §3.2 lo comprueba sobre el conjunto final), así que no excluye a nadie más. `web_search` era, como señaló el fallo, el único campo de cargo no cerrado que sobrevivía en alguna fuente congelada del conjunto.

---

## 3. Recálculo derivado

La reproducción es comprobable por etapas: el código del segundo delta reproduce primero el conjunto de P1a id a id (202) y sus exclusiones de endpoint motivo a motivo, después el conjunto del primer delta (159) con sus 43 exclusiones nuevas id y motivo a motivo, y solo entonces aplica D2; si alguna reproducción no coincide, el código se detiene. Resultado: **157 elegibles en 88 dominios** (P1a: 202 en 105; primer delta: 159 en 89). §3.5.1 sigue cumplida con margen (157 ≥ 18). §3.5.2 sigue sin declararse cumplida: su verificación corresponde a la fase siguiente de la preparación (P1b en SN-10; su equivalente en la preparación de SN-11), sobre la escalera real y con la cota completa, antes de la primera llamada. Como referencia sin efecto de puerta, sobre el conjunto final: la suma de los 20 peores casos con la cota completa es **5.094809 $**, la de los 20 mejores **0.119361 $** y la de los 157 **10.550761 $**. Los diez modelos de la escalera de SN-9 siguen elegibles.

### 3.1. Exclusiones de D2 (2)

| # | Modelo | Motivo | Detalle |
|---|---|---|---|
| 1 | `amazon/ergo-1.0` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.012 en el pricing de catalogo (base) |
| 2 | `meta/muse-wonder` | PEOR_CASO_NO_CERRABLE_BUSQUEDA | web_search=0.0025 en el pricing de catalogo (base) |

### 3.2. Censo de campos de cargo sobre el conjunto final

Para cada campo fuera de la tarifa de token, en cuántos de los 157 elegibles finales sobrevive un valor no nulo y no cero en alguna fuente congelada (endpoint fijado o catálogo, base u overrides):

| Campo | Elegibles con valor en alguna fuente |
|---|---|
| `web_search` | 0 |
| `discount` | 0 |
| `image` | 0 |
| `audio` | 0 |
| `input_audio_cache` | 0 |
| `request` | 0 |
| `internal_reasoning` | 0 |

Los campos de caché (`input_cache_read`, `input_cache_write`, `input_cache_write_1h`) sí constan en elegibles finales y quedan cerrados por sustitución dentro de la tarifa, como asentó R2 del primer delta, que no se reabre. La evidencia del descuento sobre el prompt se recomputa igual que en el primer delta: en 10 casos la tarifa de catálogo es la del endpoint, en 3 la del endpoint sin descuento y en 3 ninguna de las dos.

### 3.3. Elegibles finales (157)

Las cifras van redondeadas a 6 decimales; las exactas están en `elegibilidad-delta2-resultado.json`. Los registros son los del primer delta, sin recalcular: D2 solo filtra el conjunto.

| # | Modelo (id canónico) | Canonical slug | Proveedor que sirve | Endpoint fijado (tag) | Nombre del endpoint | Contexto | Tarifa prompt/tok ($) | Tarifa salida/tok ($) | Coste máx. llamada completo ($) | Coste máx. candidato completo ($) | Dominio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `aion-labs/aion-2.0` | `aion-labs/aion-2.0-20260223` | AionLabs | `aion-labs` | AionLabs \| aion-labs/aion-2.0-20260223 | 131072 | 8e-07 | 1.6e-06 | 0.028972 | 0.086916 | aion-labs |
| 2 | `aion-labs/aion-3.0` | `aion-labs/aion-3.0-20260707` | AionLabs | `aion-labs` | AionLabs \| aion-labs/aion-3.0-20260707 | 131072 | 3e-06 | 6e-06 | 0.108645 | 0.325935 | aion-labs |
| 3 | `aion-labs/aion-3.0-mini` | `aion-labs/aion-3.0-mini-20260707` | AionLabs | `aion-labs` | AionLabs \| aion-labs/aion-3.0-mini-20260707 | 131072 | 7e-07 | 1.4e-06 | 0.025351 | 0.076052 | aion-labs |
| 4 | `aion-labs/aion-3.5` | `aion-labs/aion-3.5-20260923` | AionLabs | `aion-labs` | AionLabs \| aion-labs/aion-3.5-20260923 | 262144 | 3e-06 | 6e-06 | 0.108645 | 0.325935 | aion-labs |
| 5 | `aion-labs/aion-3.5-mini` | `aion-labs/aion-3.5-mini-20260923` | AionLabs | `aion-labs` | AionLabs \| aion-labs/aion-3.5-mini-20260923 | 262144 | 7e-07 | 1.4e-06 | 0.025351 | 0.076052 | aion-labs |
| 6 | `amazon/nova-2-lite-v1` | `amazon/nova-2-lite-v1` | Amazon Bedrock | `amazon-bedrock` | Amazon Bedrock \| amazon/nova-2-lite-v1 | 1000000 | 3.3e-07 | 2.75e-06 | 0.020311 | 0.060933 | amazon\|Amazon Bedrock |
| 7 | `amazon/nova-lite-v1` | `amazon/nova-lite-v1` | Amazon Bedrock | `amazon-bedrock` | Amazon Bedrock \| amazon/nova-lite-v1 | 300000 | 6e-08 | 2.4e-07 | 0.002653 | 0.007959 | amazon\|Amazon Bedrock |
| 8 | `amazon/nova-micro-v1` | `amazon/nova-micro-v1` | Amazon Bedrock | `amazon-bedrock` | Amazon Bedrock \| amazon/nova-micro-v1 | 128000 | 3.5e-08 | 1.4e-07 | 0.001548 | 0.004643 | amazon\|Amazon Bedrock |
| 9 | `amazon/nova-pro-v1` | `amazon/nova-pro-v1` | Amazon Bedrock | `amazon-bedrock` | Amazon Bedrock \| amazon/nova-pro-v1 | 300000 | 8e-07 | 3.2e-06 | 0.035372 | 0.106116 | amazon\|Amazon Bedrock |
| 10 | `baidu/ernie-5.5-flash-preview` | `baidu/ernie-5.5-flash-preview-20261110` | Baidu | `baidu` | Baidu \| baidu/ernie-5.5-flash-preview-20261110 | 1024000 | 2.8e-07 | 1.13e-06 | 0.01242 | 0.037261 | baidu |
| 11 | `baidu/ernie-light-dt-1.0-intl` | `baidu/ernie-light-dt-1.0-intl-20261110` | Baidu | `baidu` | Baidu \| baidu/ernie-light-dt-1.0-intl-20261110 | 1024000 | 1.13e-06 | 3.94e-06 | 0.047643 | 0.142929 | baidu |
| 12 | `bytedance-seed/seed-2-1-turbo` | `bytedance-seed/seed-2-1-turbo-20260810` | Seed | `seed/fp8` | Seed \| bytedance-seed/seed-2-1-turbo-20260810 | 262144 | 5e-07 | 2.5e-06 | 0.024107 | 0.072322 | bytedance-seed\|Seed |
| 13 | `bytedance-seed/seed-2.0-lite` | `bytedance-seed/seed-2.0-lite-20260309` | Seed | `seed/fp8` | Seed \| bytedance-seed/seed-2.0-lite-20260309 | 262144 | 5e-07 | 4e-06 | 0.030107 | 0.090323 | bytedance-seed\|Seed |
| 14 | `bytedance-seed/seed-2.0-mini` | `bytedance-seed/seed-2.0-mini-20260224` | Seed | `seed/fp8` | Seed \| bytedance-seed/seed-2.0-mini-20260224 | 262144 | 2e-07 | 8e-07 | 0.008843 | 0.026529 | bytedance-seed\|Seed |
| 15 | `cognitivecomputations/dolphin-mistral-24b-venice-edition` | `venice/uncensored` | Venice | `venice/fp16` | Venice \| venice/uncensored | 128000 | 1e-07 | 4.5e-07 | 0.004621 | 0.013864 | cognitivecomputations\|Venice |
| 16 | `cohere/command-a` | `cohere/command-a-03-2025` | Cohere | `cohere` | Cohere \| cohere/command-a-03-2025 | 256000 | 2.5e-06 | 1e-05 | 0.110538 | 0.331613 | cohere |
| 17 | `cohere/command-a-plus` | `cohere/command-a-plus-05-2026` | Cohere | `cohere/fp8` | Cohere \| cohere/command-a-plus-05-2026 | 192000 | 3e-07 | 1.5e-06 | 0.014464 | 0.043394 | cohere |
| 18 | `cohere/command-r-plus-08-2024` | `cohere/command-r-plus-08-2024` | Cohere | `cohere` | Cohere \| cohere/command-r-plus-08-2024 | 128000 | 2.5e-06 | 1e-05 | 0.110538 | 0.331613 | cohere |
| 19 | `cohere/command-r7b-12-2024` | `cohere/command-r7b-12-2024` | Cohere | `cohere` | Cohere \| cohere/command-r7b-12-2024 | 128000 | 3.75e-08 | 1.5e-07 | 0.001658 | 0.004974 | cohere |
| 20 | `deepseek/deepseek-chat-v3-0324` | `deepseek/deepseek-chat-v3-0324` | SiliconFlow | `siliconflow/fp8` | SiliconFlow \| deepseek/deepseek-chat-v3-0324 | 163840 | 2.5e-07 | 1e-06 | 0.011054 | 0.033161 | deepseek\|SiliconFlow |
| 21 | `deepseek/deepseek-chat-v3.1` | `deepseek/deepseek-chat-v3.1` | DeepInfra | `deepinfra/fp4` | DeepInfra \| deepseek/deepseek-chat-v3.1 | 163840 | 2.5e-07 | 9.5e-07 | 0.010854 | 0.032561 | deepseek\|DeepInfra |
| 22 | `deepseek/deepseek-r1-0528` | `deepseek/deepseek-r1-0528` | DeepInfra | `deepinfra/fp4/flex` | DeepInfra \| deepseek/deepseek-r1-0528 | 163840 | 5e-07 | 2.15e-06 | 0.022707 | 0.068123 | deepseek\|DeepInfra |
| 23 | `deepseek/deepseek-v3.1-terminus` | `deepseek/deepseek-v3.1-terminus` | SiliconFlow | `siliconflow/fp8` | SiliconFlow \| deepseek/deepseek-v3.1-terminus | 163840 | 2.7e-07 | 1e-06 | 0.011618 | 0.034854 | deepseek\|SiliconFlow |
| 24 | `deepseek/deepseek-v3.2` | `deepseek/deepseek-v3.2-20251201` | SiliconFlow | `siliconflow/fp8` | SiliconFlow \| deepseek/deepseek-v3.2-20251201 | 163840 | 2.6e-07 | 8e-07 | 0.010536 | 0.031608 | deepseek\|SiliconFlow |
| 25 | `deepseek/deepseek-v3.2-exp` | `deepseek/deepseek-v3.2-exp` | SiliconFlow | `siliconflow/fp8` | SiliconFlow \| deepseek/deepseek-v3.2-exp | 163840 | 2.7e-07 | 4.1e-07 | 0.009258 | 0.027774 | deepseek\|SiliconFlow |
| 26 | `deepseek/deepseek-v4-flash` | `deepseek/deepseek-v4-flash-20260423` | Cohere | `cohere/fp8` | Cohere \| deepseek/deepseek-v4-flash-20260423 | 1048576 | 9e-08 | 1.8e-07 | 0.003259 | 0.009778 | deepseek\|Cohere |
| 27 | `deepseek/deepseek-v4-flash-0731` | `deepseek/deepseek-v4-flash-20260731` | Wafer | `wafer/us` | Wafer \| deepseek/deepseek-v4-flash-20260731 | 1048576 | 6e-08 | 2.7e-07 | 0.002773 | 0.008319 | deepseek\|Wafer |
| 28 | `deepseek/deepseek-v4-flash-vision-exp` | `deepseek/deepseek-v4-flash-vision-exp-20260821` | DeepInfra | `deepinfra/fp8/flex` | DeepInfra \| deepseek/deepseek-v4-flash-vision-exp-20260821 | 1048576 | 2.156e-07 | 6.468e-07 | 0.00867 | 0.026011 | deepseek\|DeepInfra |
| 29 | `deepseek/deepseek-v4-pro` | `deepseek/deepseek-v4-pro-20260423` | SiliconFlow | `siliconflow/fp8` | SiliconFlow \| deepseek/deepseek-v4-pro-20260423 | 1048576 | 1.3e-06 | 2.6e-06 | 0.04708 | 0.141239 | deepseek\|SiliconFlow |
| 30 | `deepseek/deepseek-v4.1-flash` | `deepseek/deepseek-v4.1-flash-20260910` | Wafer | `wafer/us` | Wafer \| deepseek/deepseek-v4.1-flash-20260910 | 1048576 | 5e-08 | 2.4e-07 | 0.002371 | 0.007112 | deepseek\|Wafer |
| 31 | `deepseek/deepseek-v4.1-flash-1017` | `deepseek/deepseek-v4.1-flash-20261017` | Wafer | `wafer/us` | Wafer \| deepseek/deepseek-v4.1-flash-20261017 | 1048576 | 4e-08 | 3e-07 | 0.002329 | 0.006986 | deepseek\|Wafer |
| 32 | `elorian/glimpse` | `elorian/glimpse-20261016` | Together | `together` | Together \| elorian/glimpse-20261016 | 262144 | 6e-07 | 3e-06 | 0.028929 | 0.086787 | elorian\|Together |
| 33 | `google/gemma-3-12b-it` | `google/gemma-3-12b-it` | DeepInfra | `deepinfra/bf16` | DeepInfra \| google/gemma-3-12b-it | 131072 | 5e-08 | 1.5e-07 | 0.002011 | 0.006032 | google\|DeepInfra |
| 34 | `google/gemma-3-27b-it` | `google/gemma-3-27b-it` | DeepInfra | `deepinfra/fp8/flex` | DeepInfra \| google/gemma-3-27b-it | 131072 | 8e-08 | 4.5e-07 | 0.004057 | 0.012172 | google\|DeepInfra |
| 35 | `google/gemma-3-4b-it` | `google/gemma-3-4b-it` | Parasail | `parasail/bf16` | Parasail \| google/gemma-3-4b-it | 131072 | 4e-08 | 5e-08 | 0.001329 | 0.003986 | google\|Parasail |
| 36 | `google/gemma-4-26b-a4b-it` | `google/gemma-4-26b-a4b-it-20260403` | Darkbloom | `darkbloom/int4` | Darkbloom \| google/gemma-4-26b-a4b-it-20260403 | 262144 | 4.55e-08 | 2.21e-07 | 0.002168 | 0.006503 | google\|Darkbloom |
| 37 | `google/gemma-4-31b-it` | `google/gemma-4-31b-it-20260402` | PrimeIntellect | `primeintellect/fp8` | PrimeIntellect \| google/gemma-4-31b-it-20260402 | 262144 | 7.9e-08 | 1.32e-07 | 0.002757 | 0.008271 | google\|PrimeIntellect |
| 38 | `ibm-granite/granite-4.2-8b` | `ibm-granite/granite-4.2-8b-20260831` | CoreWeave | `coreweave/bf16` | CoreWeave \| ibm-granite/granite-4.2-8b-20260831 | 131072 | 6e-08 | 1.5e-07 | 0.002293 | 0.006879 | ibm-granite\|CoreWeave |
| 39 | `inclusionai/ling-3.1-flash` | `inclusionai/ling-3.1-flash-20261002` | Ant Digital | `antdigital/fp8` | Ant Digital \| inclusionai/ling-3.1-flash-20261002 | 1048576 | 4e-07 | 1.2e-06 | 0.016086 | 0.048258 | inclusionai\|Ant Digital |
| 40 | `inclusionai/ling-3.2-air` | `inclusionai/ling-3.2-air-20261125` | Featherless | `featherless/fp8` | Featherless \| inclusionai/ling-3.2-air-20261125 | 262144 | 5e-07 | 1e-06 | 0.018107 | 0.054322 | inclusionai\|Featherless |
| 41 | `inference-net/schematron-v2-small` | `inference-net/schematron-v2-small-20260902` | InferenceNet | `inference-net/us` | InferenceNet \| inference-net/schematron-v2-small-20260902 | 128000 | 5e-08 | 2.3e-07 | 0.002331 | 0.006992 | inference-net |
| 42 | `inference-net/schematron-v2-turbo` | `inference-net/schematron-v2-turbo-20260902` | InferenceNet | `inference-net/us` | InferenceNet \| inference-net/schematron-v2-turbo-20260902 | 128000 | 3e-08 | 1.5e-07 | 0.001446 | 0.004339 | inference-net |
| 43 | `kt/midm-k-3.0-pro` | `kt/midm-k-3.0-pro` | KT | `kt/nvfp4` | KT \| kt/midm-k-3.0-pro | 261795 | 2e-07 | 8e-07 | 0.008843 | 0.026529 | kt |
| 44 | `liquid/lfm-2.5-24b-a2b` | `liquid/lfm-2.5-24b-a2b-20261012` | Liquid | `liquid` | Liquid \| liquid/lfm-2.5-24b-a2b-20261012 | 128000 | 5e-08 | 7e-07 | 0.004211 | 0.012632 | liquid |
| 45 | `liquid/lfm-3-1.7b` | `liquid/lfm-3-1.7b-20261106` | Liquid | `liquid` | Liquid \| liquid/lfm-3-1.7b-20261106 | 262144 | 8e-08 | 2e-07 | 0.003057 | 0.009172 | liquid |
| 46 | `meta-llama/llama-3.1-70b-instruct` | `meta-llama/llama-3.1-70b-instruct` | Amazon Bedrock | `amazon-bedrock` | Amazon Bedrock \| meta-llama/llama-3.1-70b-instruct | 131072 | 7.2e-07 | 7.2e-07 | 0.023195 | 0.069584 | meta-llama\|Amazon Bedrock |
| 47 | `meta-llama/llama-3.1-8b-instruct` | `meta-llama/llama-3.1-8b-instruct` | DeepInfra | `deepinfra/fp8` | DeepInfra \| meta-llama/llama-3.1-8b-instruct | 131072 | 5e-08 | 8e-08 | 0.001731 | 0.005192 | meta-llama\|DeepInfra |
| 48 | `meta-llama/llama-3.2-3b-instruct` | `meta-llama/llama-3.2-3b-instruct` | Parasail | `parasail/bf16` | Parasail \| meta-llama/llama-3.2-3b-instruct | 131072 | 5e-08 | 3.3e-07 | 0.002731 | 0.008192 | meta-llama\|Parasail |
| 49 | `meta-llama/llama-3.3-70b-instruct` | `meta-llama/llama-3.3-70b-instruct` | DeepInfra | `deepinfra/turbo` | DeepInfra \| meta-llama/llama-3.3-70b-instruct | 131072 | 5.9e-07 | 7.9e-07 | 0.019807 | 0.059421 | meta-llama\|DeepInfra |
| 50 | `meta-llama/llama-4-maverick` | `meta-llama/llama-4-maverick-17b-128e-instruct` | Parasail | `parasail/fp8` | Parasail \| meta-llama/llama-4-maverick-17b-128e-instruct | 524288 | 3.5e-07 | 1e-06 | 0.013875 | 0.041626 | meta-llama\|Parasail |
| 51 | `meta-llama/llama-4-scout` | `meta-llama/llama-4-scout-17b-16e-instruct` | DeepInfra | `deepinfra/fp8/flex` | DeepInfra \| meta-llama/llama-4-scout-17b-16e-instruct | 327680 | 1e-07 | 3e-07 | 0.004021 | 0.012064 | meta-llama\|DeepInfra |
| 52 | `meta-llama/llama-guard-4-12b` | `meta-llama/llama-guard-4-12b` | DeepInfra | `deepinfra/bf16/flex` | DeepInfra \| meta-llama/llama-guard-4-12b | 163840 | 1.8e-07 | 1.8e-07 | 0.005799 | 0.017396 | meta-llama\|DeepInfra |
| 53 | `meta/muse-ember` | `meta/muse-ember-20261109` | Google | `google-vertex/global` | Google \| meta/muse-ember-20261109 | 1048576 | 1e-07 | 5e-07 | 0.004821 | 0.014464 | meta\|Google |
| 54 | `meta/muse-ember-1.1` | `meta/muse-ember-1.1-20261208` | Meta | `meta` | Meta \| meta/muse-ember-1.1-20261208 | 1048576 | 7e-08 | 3.5e-07 | 0.003375 | 0.010125 | meta |
| 55 | `meta/muse-glimmer-1.5` | `meta/muse-glimmer-1.5-20261218` | Io Net | `io-net/fp4` | Io Net \| meta/muse-glimmer-1.5-20261218 | 524288 | 3e-07 | 1.2e-06 | 0.013264 | 0.039793 | meta\|Io Net |
| 56 | `meta/muse-glimmer-30b` | `meta/muse-glimmer-30b-20260810` | DeepInfra | `deepinfra/bf16` | DeepInfra \| meta/muse-glimmer-30b-20260810 | 131072 | 3e-07 | 1.2e-06 | 0.013264 | 0.039793 | meta\|DeepInfra |
| 57 | `meta/muse-spark-1.3` | `meta/muse-spark-1.3-20260902` | Azure | `azure` | Azure \| meta/muse-spark-1.3-20260902 | 1048576 | 1.25e-06 | 4.25e-06 | 0.052269 | 0.156806 | meta\|Azure |
| 58 | `meta/muse-spark-open` | `meta/muse-spark-open-20261015` | Modal | `modal` | Modal \| meta/muse-spark-open-20261015 | 1000000 | 1.25e-06 | 4.25e-06 | 0.052269 | 0.156806 | meta\|Modal |
| 59 | `minimax/minimax-m2.5` | `minimax/minimax-m2.5-20260211` | DigitalOcean | `digitalocean` | DigitalOcean \| minimax/minimax-m2.5-20260211 | 65536 | 3e-07 | 1.2e-06 | 0.013264 | 0.039793 | minimax\|DigitalOcean |
| 60 | `minimax/minimax-m2.7` | `minimax/minimax-m2.7-20260318` | Groq | `groq` | Groq \| minimax/minimax-m2.7-20260318 | 196608 | 6e-07 | 1.8e-06 | 0.024129 | 0.072387 | minimax\|Groq |
| 61 | `minimax/minimax-m3` | `minimax/minimax-m3-20260531` | DeepInfra | `deepinfra/fp8/flex` | DeepInfra \| minimax/minimax-m3-20260531 | 524288 | 3e-07 | 1.2e-06 | 0.013264 | 0.039793 | minimax\|DeepInfra |
| 62 | `minimax/minimax-m3.1-flash` | `minimax/minimax-m3.1-flash-20261019` | Minimax | `minimax` | Minimax \| minimax/minimax-m3.1-flash-20261019 | 1048576 | 1.5e-07 | 6e-07 | 0.006632 | 0.019897 | minimax |
| 63 | `minimax/minimax-m4` | `minimax/minimax-m4-20261203` | Modal | `modal/nvfp4` | Modal \| minimax/minimax-m4-20261203 | 1048576 | 8e-07 | 3.1e-06 | 0.034972 | 0.104916 | minimax\|Modal |
| 64 | `mistralai/ministral-14b-2512` | `mistralai/ministral-14b-2512` | Mistral | `mistral/zdr` | Mistral \| mistralai/ministral-14b-2512 | 262144 | 2e-07 | 2e-07 | 0.006443 | 0.019329 | mistralai\|Mistral |
| 65 | `mistralai/ministral-3b-2512` | `mistralai/ministral-3b-2512` | Mistral | `mistral/zdr` | Mistral \| mistralai/ministral-3b-2512 | 131072 | 1e-07 | 1e-07 | 0.003221 | 0.009664 | mistralai\|Mistral |
| 66 | `mistralai/ministral-8b-2512` | `mistralai/ministral-8b-2512` | Mistral | `mistral/zdr` | Mistral \| mistralai/ministral-8b-2512 | 262144 | 1.5e-07 | 1.5e-07 | 0.004832 | 0.014497 | mistralai\|Mistral |
| 67 | `mistralai/mistral-large-2512` | `mistralai/mistral-large-2512` | Amazon Bedrock | `amazon-bedrock/us-east-2` | Amazon Bedrock \| mistralai/mistral-large-2512 | 262144 | 5e-07 | 1.5e-06 | 0.020108 | 0.060323 | mistralai\|Amazon Bedrock |
| 68 | `mistralai/mistral-large-4-0` | `mistralai/mistral-large-4-0-20261006` | Mistral | `mistral/zdr` | Mistral \| mistralai/mistral-large-4-0-20261006 | 1048576 | 7e-07 | 2.1e-06 | 0.028151 | 0.084452 | mistralai\|Mistral |
| 69 | `mistralai/mistral-medium-3-5` | `mistralai/mistral-medium-3.5-20260430` | Mistral | `mistral/zdr` | Mistral \| mistralai/mistral-medium-3.5-20260430 | 262144 | 1.5e-06 | 7.5e-06 | 0.072322 | 0.216967 | mistralai\|Mistral |
| 70 | `mistralai/mistral-nemo` | `mistralai/mistral-nemo` | DeepInfra | `deepinfra/fp8/flex` | DeepInfra \| mistralai/mistral-nemo | 131072 | 2.9e-08 | 3e-08 | 0.000938 | 0.002815 | mistralai\|DeepInfra |
| 71 | `mistralai/mistral-small-2603` | `mistralai/mistral-small-2603` | Mistral | `mistral/zdr` | Mistral \| mistralai/mistral-small-2603 | 262144 | 1.5e-07 | 6e-07 | 0.006632 | 0.019897 | mistralai\|Mistral |
| 72 | `mistralai/mistral-small-3.1-24b-instruct` | `mistralai/mistral-small-3.1-24b-instruct-2503` | Cloudflare | `cloudflare` | Cloudflare \| mistralai/mistral-small-3.1-24b-instruct-2503 | 128000 | 3.51e-07 | 5.55e-07 | 0.012123 | 0.03637 | mistralai\|Cloudflare |
| 73 | `mistralai/mistral-small-3.2-24b-instruct` | `mistralai/mistral-small-3.2-24b-instruct-2506` | DeepInfra | `deepinfra/fp8/flex` | DeepInfra \| mistralai/mistral-small-3.2-24b-instruct-2506 | 128000 | 7.5e-08 | 2e-07 | 0.002916 | 0.008748 | mistralai\|DeepInfra |
| 74 | `mistralai/pixtral-large-2502` | `mistralai/pixtral-large-2502` | Amazon Bedrock | `amazon-bedrock` | Amazon Bedrock \| mistralai/pixtral-large-2502 | 128000 | 2e-06 | 6e-06 | 0.08043 | 0.24129 | mistralai\|Amazon Bedrock |
| 75 | `moonshotai/kimi-k2.6` | `moonshotai/kimi-k2.6-20260420` | DigitalOcean | `digitalocean` | DigitalOcean \| moonshotai/kimi-k2.6-20260420 | 262144 | 6.5e-07 | 3.41e-06 | 0.03198 | 0.095939 | moonshotai\|DigitalOcean |
| 76 | `moonshotai/kimi-k2.7-code` | `moonshotai/kimi-k2.7-code-20260612` | CoreWeave | `coreweave/int4` | CoreWeave \| moonshotai/kimi-k2.7-code-20260612 | 262144 | 6.3e-07 | 3.5e-06 | 0.031775 | 0.095326 | moonshotai\|CoreWeave |
| 77 | `moonshotai/kimi-k3` | `moonshotai/kimi-k3-20260715` | Wafer | `wafer/fast` | Wafer \| moonshotai/kimi-k3-20260715 | 1048576 | 1.92e-07 | 1.6e-05 | 0.069417 | 0.208252 | moonshotai\|Wafer |
| 78 | `moonshotai/kimi-k3.1-pro` | `moonshotai/kimi-k3.1-pro-20261023` | KT | `kt/mxfp4` | KT \| moonshotai/kimi-k3.1-pro-20261023 | 1048576 | 3e-07 | 8e-06 | 0.040465 | 0.121394 | moonshotai\|KT |
| 79 | `moonshotai/kimi-k3.2-flash` | `moonshotai/kimi-k3.2-flash-20261221` | Fireworks | `fireworks` | Fireworks \| moonshotai/kimi-k3.2-flash-20261221 | 1048576 | 3e-07 | 1.2e-06 | 0.013264 | 0.039793 | moonshotai\|Fireworks |
| 80 | `morph/morph-v3-fast` | `morph/morph-v3-fast` | Morph | `morph/fp8` | Morph \| morph/morph-v3-fast | 262144 | 8e-07 | 1.2e-06 | 0.027372 | 0.082116 | morph |
| 81 | `morph/morph-v3-large` | `morph/morph-v3-large` | Morph | `morph/fp8` | Morph \| morph/morph-v3-large | 262144 | 9e-07 | 1.9e-06 | 0.032994 | 0.09898 | morph |
| 82 | `motif-technologies/motif-3` | `motif-technologies/motif-3` | KT | `kt/nvfp4` | KT \| motif-technologies/motif-3 | 262144 | 3e-07 | 1.2e-06 | 0.013264 | 0.039793 | motif-technologies\|KT |
| 83 | `nex-agi/nex-ic` | `nex-agi/nex-ic-20261217` | Nex AGI | `nex-agi/fp8` | Nex AGI \| nex-agi/nex-ic-20261217 | 262144 | 6e-07 | 2.4e-06 | 0.026529 | 0.079587 | nex-agi |
| 84 | `nvidia/nemotron-3-super-120b-a12b` | `nvidia/nemotron-3-super-120b-a12b-20230311` | DeepInfra | `deepinfra/bf16/flex` | DeepInfra \| nvidia/nemotron-3-super-120b-a12b-20230311 | 262144 | 7.5e-08 | 4e-07 | 0.003716 | 0.011148 | nvidia\|DeepInfra |
| 85 | `nvidia/nemotron-3-ultra-550b-a55b` | `nvidia/nemotron-3-ultra-550b-a55b-20260604` | KT | `kt/nvfp4` | KT \| nvidia/nemotron-3-ultra-550b-a55b-20260604 | 262144 | 3e-07 | 2e-06 | 0.016464 | 0.049393 | nvidia\|KT |
| 86 | `nvidia/nemotron-3.5-lightning` | `nvidia/nemotron-3.5-lightning-20260807` | Darkbloom | `darkbloom/int4` | Darkbloom \| nvidia/nemotron-3.5-lightning-20260807 | 262144 | 5e-08 | 1.6e-07 | 0.002051 | 0.006152 | nvidia\|Darkbloom |
| 87 | `nvidia/nemotron-3.5-super-vl` | `nvidia/nemotron-3.5-super-vl-20261015` | Darkbloom | `darkbloom/nvfp4` | Darkbloom \| nvidia/nemotron-3.5-super-vl-20261015 | 262144 | 1.5e-07 | 4.7e-07 | 0.006112 | 0.018337 | nvidia\|Darkbloom |
| 88 | `openai/gpt-4o-2024-11-20` | `openai/gpt-4o-2024-11-20` | OpenAI | `openai` | OpenAI \| openai/gpt-4o-2024-11-20 | 128000 | 2.5e-06 | 1e-05 | 0.110538 | 0.331613 | openai |
| 89 | `openai/gpt-4o-mini-2024-07-18` | `openai/gpt-4o-mini-2024-07-18` | OpenAI | `openai` | OpenAI \| openai/gpt-4o-mini-2024-07-18 | 128000 | 1.5e-07 | 6e-07 | 0.006632 | 0.019897 | openai |
| 90 | `openai/gpt-oss-120b` | `openai/gpt-oss-120b` | Near AI | `near-ai/fp4` | Near AI \| openai/gpt-oss-120b | 131072 | 9e-08 | 3.6e-07 | 0.003979 | 0.011938 | openai\|Near AI |
| 91 | `openai/gpt-oss-20b` | `openai/gpt-oss-20b` | Darkbloom | `darkbloom/fp4` | Darkbloom \| openai/gpt-oss-20b | 131072 | 3e-08 | 1.3e-07 | 0.001366 | 0.004099 | openai\|Darkbloom |
| 92 | `openai/gpt-oss-safeguard-20b` | `openai/gpt-oss-safeguard-20b` | Amazon Bedrock | `amazon-bedrock/us-east-2` | Amazon Bedrock \| openai/gpt-oss-safeguard-20b | 131072 | 1.7e-07 | 3.6e-07 | 0.006237 | 0.01871 | openai\|Amazon Bedrock |
| 93 | `particle-ai/particle-1` | `particle-ai/particle-1-20261027` | Particle AI | `particle-ai/fp8` | Particle AI \| particle-ai/particle-1-20261027 | 1048576 | 7e-08 | 5e-07 | 0.003975 | 0.011925 | particle-ai |
| 94 | `prime-intellect/intellect-4` | `prime-intellect/intellect-4-20261218` | PrimeIntellect | `primeintellect/mxfp8` | PrimeIntellect \| prime-intellect/intellect-4-20261218 | 1048576 | 1e-07 | 4e-07 | 0.004422 | 0.013265 | prime-intellect |
| 95 | `prism-ml/ternary-bonsai-2-27b` | `prism-ml/ternary-bonsai-2-27b-20260918` | Darkbloom | `darkbloom/int4` | Darkbloom \| prism-ml/ternary-bonsai-2-27b-20260918 | 262144 | 7.5e-08 | 5e-07 | 0.004116 | 0.012348 | prism-ml\|Darkbloom |
| 96 | `prism-ml/ternary-bonsai-2-9b` | `prism-ml/ternary-bonsai-2-9b-20261015` | Darkbloom | `darkbloom/int4` | Darkbloom \| prism-ml/ternary-bonsai-2-9b-20261015 | 262144 | 8e-08 | 1.3e-07 | 0.002777 | 0.008332 | prism-ml\|Darkbloom |
| 97 | `qwen/qwen-plus` | `qwen/qwen-plus-2025-01-25` | Alibaba | `alibaba` | Alibaba \| qwen/qwen-plus-2025-01-25 | 1000000 | 9.75e-07 | 2.34e-06 | 0.03687 | 0.110609 | qwen\|Alibaba |
| 98 | `qwen/qwen2.5-vl-72b-instruct` | `qwen/qwen2.5-vl-72b-instruct` | Parasail | `parasail/fp8` | Parasail \| qwen/qwen2.5-vl-72b-instruct | 128000 | 8e-07 | 1e-06 | 0.026572 | 0.079716 | qwen\|Parasail |
| 99 | `qwen/qwen3-235b-a22b-2507` | `qwen/qwen3-235b-a22b-07-25` | DeepInfra | `deepinfra/fp8/flex` | DeepInfra \| qwen/qwen3-235b-a22b-07-25 | 262144 | 9e-08 | 5.5e-07 | 0.004739 | 0.014218 | qwen\|DeepInfra |
| 100 | `qwen/qwen3-30b-a3b-instruct-2507` | `qwen/qwen3-30b-a3b-instruct-2507` | SiliconFlow | `siliconflow/fp8` | SiliconFlow \| qwen/qwen3-30b-a3b-instruct-2507 | 262144 | 1e-07 | 3.2e-07 | 0.004102 | 0.012304 | qwen\|SiliconFlow |
| 101 | `qwen/qwen3-coder` | `qwen/qwen3-coder-480b-a35b-07-25` | DeepInfra | `deepinfra/turbo` | DeepInfra \| qwen/qwen3-coder-480b-a35b-07-25 | 262144 | 3e-07 | 1e-06 | 0.012464 | 0.037393 | qwen\|DeepInfra |
| 102 | `qwen/qwen3-coder-30b-a3b-instruct` | `qwen/qwen3-coder-30b-a3b-instruct` | SiliconFlow | `siliconflow/fp8` | SiliconFlow \| qwen/qwen3-coder-30b-a3b-instruct | 262144 | 7e-08 | 2.8e-07 | 0.003095 | 0.009285 | qwen\|SiliconFlow |
| 103 | `qwen/qwen3-coder-flash` | `qwen/qwen3-coder-flash` | Alibaba | `alibaba` | Alibaba \| qwen/qwen3-coder-flash | 1000000 | 6.5e-07 | 2.6e-06 | 0.02874 | 0.086219 | qwen\|Alibaba |
| 104 | `qwen/qwen3-coder-next` | `qwen/qwen3-coder-next-2025-02-03` | Chutes | `chutes/fp4` | Chutes \| qwen/qwen3-coder-next-2025-02-03 | 262144 | 1.2e-07 | 8e-07 | 0.006586 | 0.019757 | qwen\|Chutes |
| 105 | `qwen/qwen3-next-80b-a3b-instruct` | `qwen/qwen3-next-80b-a3b-instruct-2509` | DeepInfra | `deepinfra/fp8/flex` | DeepInfra \| qwen/qwen3-next-80b-a3b-instruct-2509 | 262144 | 9e-08 | 1.1e-06 | 0.006939 | 0.020818 | qwen\|DeepInfra |
| 106 | `qwen/qwen3-vl-235b-a22b-instruct` | `qwen/qwen3-vl-235b-a22b-instruct` | DeepInfra | `deepinfra/fp8` | DeepInfra \| qwen/qwen3-vl-235b-a22b-instruct | 262144 | 2.1e-07 | 1.9e-06 | 0.013525 | 0.040575 | qwen\|DeepInfra |
| 107 | `qwen/qwen3-vl-30b-a3b-instruct` | `qwen/qwen3-vl-30b-a3b-instruct` | DeepInfra | `deepinfra/fp8` | DeepInfra \| qwen/qwen3-vl-30b-a3b-instruct | 262144 | 1.5e-07 | 6e-07 | 0.006632 | 0.019897 | qwen\|DeepInfra |
| 108 | `qwen/qwen3-vl-8b-instruct` | `qwen/qwen3-vl-8b-instruct` | Parasail | `parasail/bf16` | Parasail \| qwen/qwen3-vl-8b-instruct | 262144 | 2.5e-07 | 7.5e-07 | 0.010054 | 0.030161 | qwen\|Parasail |
| 109 | `qwen/qwen3.5-122b-a10b` | `qwen/qwen3.5-122b-a10b-20260224` | Alibaba | `alibaba` | Alibaba \| qwen/qwen3.5-122b-a10b-20260224 | 262144 | 2.6e-07 | 2.08e-06 | 0.015656 | 0.046968 | qwen\|Alibaba |
| 110 | `qwen/qwen3.5-27b` | `qwen/qwen3.5-27b-20260224` | Alibaba | `alibaba` | Alibaba \| qwen/qwen3.5-27b-20260224 | 262144 | 2.6e-07 | 2.6e-06 | 0.017736 | 0.053208 | qwen\|Alibaba |
| 111 | `qwen/qwen3.5-35b-a3b` | `qwen/qwen3.5-35b-a3b-20260224` | Darkbloom | `darkbloom/fp4` | Darkbloom \| qwen/qwen3.5-35b-a3b-20260224 | 262144 | 1.4e-07 | 1e-06 | 0.00795 | 0.02385 | qwen\|Darkbloom |
| 112 | `qwen/qwen3.5-397b-a17b` | `qwen/qwen3.5-397b-a17b-20260216` | DeepInfra | `deepinfra/fp8/flex` | DeepInfra \| qwen/qwen3.5-397b-a17b-20260216 | 262144 | 5e-07 | 3.6e-06 | 0.028507 | 0.085523 | qwen\|DeepInfra |
| 113 | `qwen/qwen3.5-9b` | `qwen/qwen3.5-9b-20260310` | PrimeIntellect | `primeintellect/flex` | PrimeIntellect \| qwen/qwen3.5-9b-20260310 | 262144 | 8.5e-08 | 1.25e-07 | 0.002898 | 0.008695 | qwen\|PrimeIntellect |
| 114 | `qwen/qwen3.5-flash-02-23` | `qwen/qwen3.5-flash-20260224` | Alibaba | `alibaba` | Alibaba \| qwen/qwen3.5-flash-20260224 | 1000000 | 6.5e-08 | 2.6e-07 | 0.002874 | 0.008622 | qwen\|Alibaba |
| 115 | `qwen/qwen3.5-plus-02-15` | `qwen/qwen3.5-plus-20260216` | Alibaba | `alibaba` | Alibaba \| qwen/qwen3.5-plus-20260216 | 1000000 | 3.25e-07 | 1.95e-06 | 0.01697 | 0.05091 | qwen\|Alibaba |
| 116 | `qwen/qwen3.5-plus-20260420` | `qwen/qwen3.5-plus-20260420` | Alibaba | `alibaba` | Alibaba \| qwen/qwen3.5-plus-20260420 | 1000000 | 4.6875e-07 | 2.25e-06 | 0.022226 | 0.066677 | qwen\|Alibaba |
| 117 | `qwen/qwen3.6-27b` | `qwen/qwen3.6-27b-20260422` | DeepInfra | `deepinfra/fp8/flex` | DeepInfra \| qwen/qwen3.6-27b-20260422 | 262144 | 3.2e-07 | 3.2e-06 | 0.021829 | 0.065486 | qwen\|DeepInfra |
| 118 | `qwen/qwen3.6-35b-a3b` | `qwen/qwen3.6-35b-a3b-20260415` | Darkbloom | `darkbloom/fp4` | Darkbloom \| qwen/qwen3.6-35b-a3b-20260415 | 262144 | 1.2e-07 | 9e-07 | 0.006986 | 0.020957 | qwen\|Darkbloom |
| 119 | `qwen/qwen3.6-plus` | `qwen/qwen3.6-plus-04-02` | Alibaba | `alibaba` | Alibaba \| qwen/qwen3.6-plus-04-02 | 1000000 | 1.625e-06 | 3.9e-06 | 0.061449 | 0.184348 | qwen\|Alibaba |
| 120 | `qwen/qwen3.7-flash` | `qwen/qwen3.7-flash-20260727` | Alibaba | `alibaba` | Alibaba \| qwen/qwen3.7-flash-20260727 | 1000000 | 2.5e-07 | 8e-07 | 0.010254 | 0.030761 | qwen\|Alibaba |
| 121 | `qwen/qwen3.7-max` | `qwen/qwen3.7-max-20260520` | Alibaba | `alibaba` | Alibaba \| qwen/qwen3.7-max-20260520 | 1000000 | 1.84375e-06 | 4.425e-06 | 0.069721 | 0.209164 | qwen\|Alibaba |
| 122 | `qwen/qwen3.7-plus` | `qwen/qwen3.7-plus-20260602` | Alibaba | `alibaba/us-east-1` | Alibaba \| qwen/qwen3.7-plus-20260602 | 1000000 | 1.2e-06 | 3.84e-06 | 0.049218 | 0.147654 | qwen\|Alibaba |
| 123 | `qwen/qwen3.8-27b` | `qwen/qwen3.8-27b-20260814` | PrimeIntellect | `primeintellect/flex` | PrimeIntellect \| qwen/qwen3.8-27b-20260814 | 262144 | 6e-08 | 1.96e-06 | 0.009533 | 0.028599 | qwen\|PrimeIntellect |
| 124 | `qwen/qwen3.8-flash` | `qwen/qwen3.8-flash-20260826` | Alibaba | `alibaba/us-east-1` | Alibaba \| qwen/qwen3.8-flash-20260826 | 1000000 | 2e-07 | 4.7e-07 | 0.007523 | 0.022569 | qwen\|Alibaba |
| 125 | `qwen/qwen3.8-max-0902` | `qwen/qwen3.8-max-20260902` | Alibaba | `alibaba/us-east-1` | Alibaba \| qwen/qwen3.8-max-20260902 | 1000000 | 2.5e-06 | 6e-06 | 0.094537 | 0.283612 | qwen\|Alibaba |
| 126 | `qwen/qwen3.8-max-prime` | `qwen/qwen3.8-max-prime-20260923` | Alibaba | `alibaba` | Alibaba \| qwen/qwen3.8-max-prime-20260923 | 1000000 | 4e-06 | 1.2e-05 | 0.16086 | 0.48258 | qwen\|Alibaba |
| 127 | `qwen/qwen3.8-omni-flash` | `qwen/qwen3.8-omni-flash-20260918` | Alibaba | `alibaba` | Alibaba \| qwen/qwen3.8-omni-flash-20260918 | 1000000 | 1.5e-07 | 4.7e-07 | 0.006112 | 0.018337 | qwen\|Alibaba |
| 128 | `radixark/daisyrose-27b` | `radixark/daisyrose-27b-20261120` | DeepInfra | `deepinfra/fp8` | DeepInfra \| radixark/daisyrose-27b-20261120 | 262144 | 2e-07 | 2.5e-06 | 0.015643 | 0.046929 | radixark\|DeepInfra |
| 129 | `reflection/beam-1.0-501b-a23b` | `reflection/beam-1.0-501b-a23b-20261016` | Reflection | `reflection` | Reflection \| reflection/beam-1.0-501b-a23b-20261016 | 1048576 | 2.6e-07 | 1e-06 | 0.011336 | 0.034008 | reflection |
| 130 | `rekaai/reka-flash-3` | `rekaai/reka-flash-3` | Reka | `reka` | Reka \| rekaai/reka-flash-3 | 65536 | 1e-07 | 2e-07 | 0.003621 | 0.010864 | rekaai\|Reka |
| 131 | `relace/relace-search` | `relace/relace-search-20251208` | Relace | `relace/bf16` | Relace \| relace/relace-search-20251208 | 256000 | 1e-06 | 3e-06 | 0.040215 | 0.120645 | relace |
| 132 | `ricursiveai/ripple-65b-preview` | `ricursiveai/ripple-65b-preview-20261104` | Together | `together` | Together \| ricursiveai/ripple-65b-preview-20261104 | 131072 | 2e-07 | 6e-07 | 0.008043 | 0.024129 | ricursiveai\|Together |
| 133 | `stepfun/step-3.7-flash` | `stepfun/step-3.7-flash-20260528` | StepFun | `stepfun/fp8` | StepFun \| stepfun/step-3.7-flash-20260528 | 256000 | 2e-07 | 1.15e-06 | 0.010243 | 0.030729 | stepfun |
| 134 | `stepfun/step-5` | `stepfun/step-5-20261130` | Together | `together` | Together \| stepfun/step-5-20261130 | 1048576 | 1e-06 | 2.7e-06 | 0.039015 | 0.117045 | stepfun\|Together |
| 135 | `tencent/hy4-flash` | `tencent/hy4-flash-20261116` | Fireworks | `fireworks/spot` | Fireworks \| tencent/hy4-flash-20261116 | 524288 | 5e-08 | 2e-07 | 0.002211 | 0.006632 | tencent\|Fireworks |
| 136 | `thedrummer/cydonia-24b-v4.1` | `thedrummer/cydonia-24b-v4.1` | Parasail | `parasail/bf16` | Parasail \| thedrummer/cydonia-24b-v4.1 | 131072 | 3e-07 | 5e-07 | 0.010464 | 0.031393 | thedrummer\|Parasail |
| 137 | `thedrummer/unslopnemo-12b` | `thedrummer/unslopnemo-12b` | Parasail | `parasail/bf16` | Parasail \| thedrummer/unslopnemo-12b | 1024000 | 4e-07 | 4e-07 | 0.012886 | 0.038658 | thedrummer\|Parasail |
| 138 | `thinkingmachines/inkling` | `thinkingmachines/inkling-20260715` | Modal | `modal/nvfp4` | Modal \| thinkingmachines/inkling-20260715 | 1048576 | 1.2e-06 | 5e-06 | 0.053858 | 0.161574 | thinkingmachines\|Modal |
| 139 | `thinkingmachines/inkling-2-mini` | `thinkingmachines/inkling-2-mini-20261120` | Darkbloom | `darkbloom/nvfp4` | Darkbloom \| thinkingmachines/inkling-2-mini-20261120 | 1048576 | 2.475e-08 | 9.9e-08 | 0.001094 | 0.003283 | thinkingmachines\|Darkbloom |
| 140 | `thinkingmachines/inkling-2-small` | `thinkingmachines/inkling-2-small-20261107` | PrimeIntellect | `primeintellect/flex` | PrimeIntellect \| thinkingmachines/inkling-2-small-20261107 | 1048576 | 1.9e-07 | 1.5e-06 | 0.011361 | 0.034083 | thinkingmachines\|PrimeIntellect |
| 141 | `tngtech/deepseek-r1t2-chimera` | `tngtech/deepseek-r1t2-chimera` | Featherless | `featherless/fp4` | Featherless \| tngtech/deepseek-r1t2-chimera | 131072 | 1e-06 | 2.625e-06 | 0.038715 | 0.116145 | tngtech\|Featherless |
| 142 | `writer/palmyra-x5` | `writer/palmyra-x5-20250428` | Amazon Bedrock | `amazon-bedrock` | Amazon Bedrock \| writer/palmyra-x5-20250428 | 1040000 | 6e-07 | 6e-06 | 0.040929 | 0.122787 | writer\|Amazon Bedrock |
| 143 | `xiaomi/mimo-v2.6-flash-mopd` | `xiaomi/mimo-v2.6-flash-mopd-20260927` | Featherless | `featherless/fp8` | Featherless \| xiaomi/mimo-v2.6-flash-mopd-20260927 | 1048576 | 5e-07 | 1e-06 | 0.018107 | 0.054322 | xiaomi\|Featherless |
| 144 | `xiaomi/mimo-v2.6-pro-ultraspeed` | `xiaomi/mimo-v2.6-pro-ultraspeed-20260921` | Xiaomi | `xiaomi/fp8` | Xiaomi \| xiaomi/mimo-v2.6-pro-ultraspeed-20260921 | 1048576 | 4.35e-06 | 8.7e-06 | 0.157535 | 0.472606 | xiaomi |
| 145 | `z-ai/glm-4.5-air` | `z-ai/glm-4.5-air` | SiliconFlow | `siliconflow/fp8` | SiliconFlow \| z-ai/glm-4.5-air | 131072 | 2e-07 | 1.1e-06 | 0.010043 | 0.030129 | z-ai\|SiliconFlow |
| 146 | `z-ai/glm-4.6` | `z-ai/glm-4.6` | DeepInfra | `deepinfra/fp4/flex` | DeepInfra \| z-ai/glm-4.6 | 202752 | 5e-07 | 2e-06 | 0.022107 | 0.066322 | z-ai\|DeepInfra |
| 147 | `z-ai/glm-4.6v` | `z-ai/glm-4.6-20251208` | Z.AI | `z-ai/fp8` | Z.AI \| z-ai/glm-4.6-20251208 | 131072 | 3e-07 | 9e-07 | 0.012064 | 0.036193 | z-ai\|Z.AI |
| 148 | `z-ai/glm-4.7` | `z-ai/glm-4.7-20251222` | DeepInfra | `deepinfra/fp4/flex` | DeepInfra \| z-ai/glm-4.7-20251222 | 202752 | 4e-07 | 1.75e-06 | 0.018286 | 0.054858 | z-ai\|DeepInfra |
| 149 | `z-ai/glm-4.7-flash` | `z-ai/glm-4.7-flash-20260119` | Cloudflare | `cloudflare` | Cloudflare \| z-ai/glm-4.7-flash-20260119 | 131072 | 6.05e-08 | 4e-07 | 0.003307 | 0.009921 | z-ai\|Cloudflare |
| 150 | `z-ai/glm-5.2` | `z-ai/glm-5.2-20260616` | Wafer | `wafer/us` | Wafer \| z-ai/glm-5.2-20260616 | 1048576 | 6.5e-08 | 5.2e-06 | 0.022634 | 0.067902 | z-ai\|Wafer |
| 151 | `z-ai/glm-5.3` | `z-ai/glm-5.3-20260816` | Wafer | `wafer/us` | Wafer \| z-ai/glm-5.3-20260816 | 1048576 | 7.74e-08 | 1.554e-06 | 0.0084 | 0.0252 | z-ai\|Wafer |
| 152 | `z-ai/glm-5.3-flash` | `z-ai/glm-5.3-flash-20260826` | Fireworks | `fireworks/spot/flex` | Fireworks \| z-ai/glm-5.3-flash-20260826 | 1048576 | 7.5e-08 | 2.5e-07 | 0.003116 | 0.009348 | z-ai\|Fireworks |
| 153 | `z-ai/glm-5.3-flashx` | `z-ai/glm-5.3-flashx-20260918` | Z.AI | `z-ai/fp8` | Z.AI \| z-ai/glm-5.3-flashx-20260918 | 1048576 | 3.7e-07 | 1.25e-06 | 0.01544 | 0.046319 | z-ai\|Z.AI |
| 154 | `z-ai/glm-5.3-flashx-legal` | `z-ai/glm-5.3-flashx-legal-20261102` | Z.AI | `z-ai/fp8` | Z.AI \| z-ai/glm-5.3-flashx-legal-20261102 | 1048576 | 3.7e-07 | 1.25e-06 | 0.01544 | 0.046319 | z-ai\|Z.AI |
| 155 | `z-ai/glm-5.3-prime` | `z-ai/glm-5.3-prime-20260921` | Alibaba | `alibaba` | Alibaba \| z-ai/glm-5.3-prime-20260921 | 1000000 | 1.68e-06 | 5.28e-06 | 0.068521 | 0.205564 | z-ai\|Alibaba |
| 156 | `z-ai/glm-5.4` | `z-ai/glm-5.4-20261202` | Thinking Machines | `thinkingmachines/fp4` | Thinking Machines \| z-ai/glm-5.4-20261202 | 1048576 | 1.4e-06 | 4.4e-06 | 0.057101 | 0.171303 | z-ai\|Thinking Machines |
| 157 | `z-ai/glm-5v-turbo` | `z-ai/glm-5v-turbo-20260401` | Z.AI | `z-ai/fp8` | Z.AI \| z-ai/glm-5v-turbo-20260401 | 202752 | 1.2e-06 | 4e-06 | 0.049858 | 0.149574 | z-ai\|Z.AI |

### 3.4. Dominios finales (88)

| Dominio | Candidatos elegibles |
|---|---|
| aion-labs | 5 |
| amazon\|Amazon Bedrock | 4 |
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
| meta\|Azure | 1 |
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

## 4. Qué no cambia

- Los reparos R1–R4, cerrados en sustancia por el fallo sobre el primer delta: no se reabren; este delta solo corrige la declaración y la derivación de la tipificación (D1) y completa las fuentes de dos exclusiones (D2).
- El mecanismo, la vara, la geometría, la política de puntuación y la regla determinista de PR-SN-10: intactos.
- Los bytes del catálogo y de los endpoints congelados, el aparato de libros, los rangos y los patrones de P1a §§6–7: intactos.
- El clasificador T/V y el registro del clasificador de `llamada_sn10.py`: intactos.
- La cadena drand, la regla de la ronda, las derivaciones y el compromiso de S: intactos (la regla de entropía es lo único que el relanzamiento como SN-11 cambia, y ese cambio no es de este paquete).
- Las envolventes y el suelo de 2,00 $: intactos.

## 5. Qué sigue

SN-10 se cierra NO_EVALUADA por decisión del fundador, sin corrida: su preparación queda cerrada con este segundo delta. El instrumento se relanza como SN-11 con el mismo diseño y la misma preparación — este paquete incluido, como herencia verificada — cambiando solo la entropía: la ronda será la primera ronda pública disponible tras el APTO expreso de Eve a la preparación de SN-11, de modo que la única espera sea su revisión, no un reloj. La fase siguiente de la preparación verificará §3.5.2 sobre la escalera real con la cota completa antes de la primera llamada.

**Gasto de este delta: 0 $** (ninguna llamada de pago, ningún uso de entropía; solo trabajo local sobre los bytes congelados y baterías fuera de línea).
