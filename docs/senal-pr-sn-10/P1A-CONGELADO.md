# PR-SN-10 — PREPARACIÓN, FASE P1a: CONGELADO PREVIO A LA ENTROPÍA

**Instrumento:** PR-SN-10. **Fase:** P1a (prerregistro §5, tras el delta de cierre R1–R5).
**Fecha:** 2027-01-01 (CET). **Base:** diseño y prerregistro de PR-SN-10 con APTO de Eve sobre la raíz `bee4f487178785e514a5c4c505b4132aaa62ac9abfdfe0500c489ca3303b181a`.
**Alcance de esta fase:** congelado previo, completo, **sin ninguna llamada de pago y sin entropía todavía**. Nada de lo aquí fijado depende de E, que aún no existe: esa es la propiedad que hace comprobable la secuencia (delta R1). Este documento no pide un fallo separado (§5): su entrega previa a Eve y sus huellas son la condición para que la ronda de entropía valga. La revisión expresa de Eve sobre esta fase es el paso que el ciclo espera antes de P1b, junto con la llegada de T0.

---

## 1. Catálogo congelado (§3.1)

- **Fuente:** GET público `https://openrouter.ai/api/v1/models`, descargado el **2027-01-01 00:55 UTC** y conservado íntegro: `catalogo-congelado.json` (**489 entradas**), SHA-256 `e7130ef8175bbad771ad86c4eff3fb717f1b00b34290467bfdc3f21098a66a24`.
- **Endpoints:** para cada candidato que superó los predicados del catálogo se conservó además la respuesta pública de `GET /api/v1/models/{id}/endpoints`: `catalogo-endpoints.json`, SHA-256 `68bc44977b5be0c57a31bdb67127fc462a3ba6cc1ff4f227f618aa9b2ff7af0b`. **Incidencia declarada:** la primera pasada de lectura con `urllib` sufrió truncamientos del proxy de salida (IncompleteRead en 223 de 292 lecturas); ninguna respuesta truncada se cacheó ni contó como exclusión — la lectura se repitió con `curl` y reintentos con espera (5 intentos), y solo entraron en la caché respuestas JSON completas y parseadas. Con esa lectura, las 292 respuestas quedaron leídas.
- Del catálogo congelado salen la elegibilidad, los dominios y los costes máximos. Ningún dato posterior al congelado altera la escalera (§3.1).

## 2. Elegibilidad (§3.2): reglas aplicadas y resultado

Predicados del catálogo, en orden, con su código de motivo (la lista completa de excluidos, entrada a entrada con su motivo y, en su caso, el conservado de su grupo, va en `elegibilidad-resultado.json`):

- `ENRUTADOR`: organización «openrouter» (auto, fusion, free…): ruta dinámica sin backend fijado (§3.2.1).
- `ALIAS_DINAMICO`: id que empieza por «~» (alias tipo «-latest»: el backend se mueve; §3.2.1).
- `EXCLUIDO_CONSULTA_FRONTERA`: el grupo canónico de cualquiera de los cuatro modelos de la consulta frontera de este ciclo (§3.2.2).
- `VARIANTE_GRATUITA`: id con sufijo «:free» (§3.2.1: una variante gratuita no es elegible ni puede ser la conservada de su grupo).
- `NO_TEXTO`: «text» no está en las modalidades de entrada o las de salida no son exactamente [«text»] (§3.2.3).
- `CON_FECHA_DE_EXPIRACION`: `expiration_date` no nula en el catálogo — retirada anunciada por el proveedor; lectura declarada de §3.2.5: quien anuncia fecha de retirada no garantiza una identidad idéntica en cualificación y juicio dentro del ciclo, y queda fuera con su fecha publicada en el JSON.
- `SIN_PRECIO_EN_CATALOGO`: precio por token de prompt o de completion ausente o no numérico (§3.2.6).
- **Deduplicación objetiva (§3.3):** grupo = (organización del id, `canonical_slug` declarado por el propio catálogo). Conservada del grupo: entre las entradas sin sufijo de variante («:…»), (1) la de id == canonical_slug; si no, (2) la de id == canonical_slug sin su fecha final «-YYYYMMDD»; si no, (3) la menor por orden lexicográfico. Las demás: `DUPLICADO_MODELO_SUBYACENTE`, con la conservada nombrada.

Predicados del endpoint que sirve (el **primero activo**, `status == 0`, de la lista congelada, en el orden del proveedor: no se compra ruta):

- `SIN_ENDPOINT_ACTIVO`, `ENDPOINT_SIN_TEMPERATURA` (el endpoint no declara «temperature» en sus parámetros soportados: no admite la temperatura 0 del aparato), `ENDPOINT_SIN_MAX_TOKENS`, `ENDPOINT_CONTEXTO_INSUFICIENTE` (contexto del endpoint < 56430 tokens = 2 × la cota del prompt mayor, §3.2.4), `ENDPOINT_SIN_SALIDA_MAXIMA` (el endpoint no puede emitir los 4000 tokens máximos del aparato).

| Código | Nº | Fase |
|---|---|---|
| ALIAS_DINAMICO | 29 | catálogo |
| CON_FECHA_DE_EXPIRACION | 21 | catálogo |
| DUPLICADO_MODELO_SUBYACENTE | 103 | catálogo |
| ENRUTADOR | 7 | catálogo |
| EXCLUIDO_CONSULTA_FRONTERA | 8 | catálogo |
| NO_TEXTO | 17 | catálogo |
| VARIANTE_GRATUITA | 12 | catálogo |
| ENDPOINT_CONTEXTO_INSUFICIENTE | 18 | endpoint |
| ENDPOINT_SIN_MAX_TOKENS | 5 | endpoint |
| ENDPOINT_SIN_SALIDA_MAXIMA | 1 | endpoint |
| ENDPOINT_SIN_TEMPERATURA | 57 | endpoint |
| SIN_ENDPOINT_ACTIVO | 9 | endpoint |

**Resultado: 202 modelos elegibles en 105 dominios.** Los diez modelos de la escalera de SN-9 están entre los elegibles (comprobación de cordura, sin efecto de puerta: la cualificación de SN-10 se corre entera sobre los libros nuevos, diseño §4).

## 3. Identidades operativas fijadas (§3.2.1, delta R2)

**Parámetros comunes, idénticos en cualificación y juicio** (los del aparato heredado, capa común de jueces de SN-9): ruta `POST https://openrouter.ai/api/v1/chat/completions`; cuerpo con `model` = id canónico fijado, `temperature` = 0, `max_tokens` = 4000, `usage.include` = true; y **proveedor fijado por candidato**: `provider.only` = [tag del endpoint fijado], `provider.allow_fallbacks` = false. La versión o snapshot que sirve es la nombrada en el nombre del endpoint fijado (columna «endpoint fijado»), y el `canonical_slug` del catálogo queda asentado por candidato.

| # | Modelo (id canónico) | Canonical slug | Proveedor que sirve | Endpoint fijado (tag) | Contexto del endpoint | Coste máx. por llamada ($) | Coste máx. por candidato ($) | Dominio |
|---|---|---|---|---|---|---|---|---|
| 1 | `aion-labs/aion-2.0` | `aion-labs/aion-2.0-20260223` | AionLabs | `aion-labs` | 131072 | 0.02897 | 0.08692 | aion-labs |
| 2 | `aion-labs/aion-3.0` | `aion-labs/aion-3.0-20260707` | AionLabs | `aion-labs` | 131072 | 0.10865 | 0.32593 | aion-labs |
| 3 | `aion-labs/aion-3.0-mini` | `aion-labs/aion-3.0-mini-20260707` | AionLabs | `aion-labs` | 131072 | 0.02535 | 0.07605 | aion-labs |
| 4 | `aion-labs/aion-3.5` | `aion-labs/aion-3.5-20260923` | AionLabs | `aion-labs` | 262144 | 0.10865 | 0.32593 | aion-labs |
| 5 | `aion-labs/aion-3.5-mini` | `aion-labs/aion-3.5-mini-20260923` | AionLabs | `aion-labs` | 262144 | 0.02535 | 0.07605 | aion-labs |
| 6 | `amazon/ergo-1.0` | `amazon/ergo-1.0-20261201` | Doubleword | `doubleword/mxfp4/eu` | 1048576 | 0.03196 | 0.09588 | amazon|Doubleword |
| 7 | `amazon/nova-2-lite-v1` | `amazon/nova-2-lite-v1` | Amazon Bedrock | `amazon-bedrock` | 1000000 | 0.02031 | 0.06093 | amazon|Amazon Bedrock |
| 8 | `amazon/nova-lite-v1` | `amazon/nova-lite-v1` | Amazon Bedrock | `amazon-bedrock` | 300000 | 0.00265 | 0.00796 | amazon|Amazon Bedrock |
| 9 | `amazon/nova-micro-v1` | `amazon/nova-micro-v1` | Amazon Bedrock | `amazon-bedrock` | 128000 | 0.00155 | 0.00464 | amazon|Amazon Bedrock |
| 10 | `amazon/nova-pro-v1` | `amazon/nova-pro-v1` | Amazon Bedrock | `amazon-bedrock` | 300000 | 0.03537 | 0.10612 | amazon|Amazon Bedrock |
| 11 | `anthropic/claude-haiku-4.5` | `anthropic/claude-4.5-haiku-20251001` | Azure | `azure/global` | 200000 | 0.04822 | 0.14464 | anthropic|Azure |
| 12 | `anthropic/claude-opus-4.5` | `anthropic/claude-4.5-opus-20251124` | Claude Platform on AWS | `claude-on-aws` | 200000 | 0.24108 | 0.72323 | anthropic|Claude Platform on AWS |
| 13 | `anthropic/claude-opus-4.6` | `anthropic/claude-4.6-opus-20260205` | Claude Platform on AWS | `claude-on-aws` | 1000000 | 0.24108 | 0.72323 | anthropic|Claude Platform on AWS |
| 14 | `anthropic/claude-sonnet-4.6` | `anthropic/claude-4.6-sonnet-20260217` | Claude Platform on AWS | `claude-on-aws` | 1000000 | 0.14464 | 0.43394 | anthropic|Claude Platform on AWS |
| 15 | `baidu/ernie-5.5-flash-preview` | `baidu/ernie-5.5-flash-preview-20261110` | Baidu | `baidu` | 1024000 | 0.01242 | 0.03726 | baidu |
| 16 | `baidu/ernie-light-dt-1.0-intl` | `baidu/ernie-light-dt-1.0-intl-20261110` | Baidu | `baidu` | 1024000 | 0.04764 | 0.14293 | baidu |
| 17 | `bytedance-seed/seed-2-1-turbo` | `bytedance-seed/seed-2-1-turbo-20260810` | Seed | `seed/fp8` | 262144 | 0.02411 | 0.07232 | bytedance-seed|Seed |
| 18 | `bytedance-seed/seed-2.0-lite` | `bytedance-seed/seed-2.0-lite-20260309` | Seed | `seed/fp8` | 262144 | 0.01505 | 0.04516 | bytedance-seed|Seed |
| 19 | `bytedance-seed/seed-2.0-mini` | `bytedance-seed/seed-2.0-mini-20260224` | Seed | `seed/fp8` | 262144 | 0.00442 | 0.01326 | bytedance-seed|Seed |
| 20 | `cognitivecomputations/dolphin-mistral-24b-venice-edition` | `venice/uncensored` | Venice | `venice/fp16` | 128000 | 0.00462 | 0.01386 | cognitivecomputations|Venice |
| 21 | `cohere/command-a` | `cohere/command-a-03-2025` | Cohere | `cohere` | 256000 | 0.11054 | 0.33161 | cohere |
| 22 | `cohere/command-a-plus` | `cohere/command-a-plus-05-2026` | Cohere | `cohere/fp8` | 192000 | 0.01446 | 0.04339 | cohere |
| 23 | `cohere/command-r-plus-08-2024` | `cohere/command-r-plus-08-2024` | Cohere | `cohere` | 128000 | 0.11054 | 0.33161 | cohere |
| 24 | `cohere/command-r7b-12-2024` | `cohere/command-r7b-12-2024` | Cohere | `cohere` | 128000 | 0.00166 | 0.00497 | cohere |
| 25 | `deepseek/deepseek-chat` | `deepseek/deepseek-chat-v3` | StreamLake | `streamlake` | 128000 | 0.01138 | 0.03413 | deepseek|StreamLake |
| 26 | `deepseek/deepseek-chat-v3-0324` | `deepseek/deepseek-chat-v3-0324` | SiliconFlow | `siliconflow/fp8` | 163840 | 0.01105 | 0.03316 | deepseek|SiliconFlow |
| 27 | `deepseek/deepseek-chat-v3.1` | `deepseek/deepseek-chat-v3.1` | DeepInfra | `deepinfra/fp4` | 163840 | 0.01085 | 0.03256 | deepseek|DeepInfra |
| 28 | `deepseek/deepseek-r1-0528` | `deepseek/deepseek-r1-0528` | DeepInfra | `deepinfra/fp4/flex` | 163840 | 0.01817 | 0.05450 | deepseek|DeepInfra |
| 29 | `deepseek/deepseek-v3.1-terminus` | `deepseek/deepseek-v3.1-terminus` | SiliconFlow | `siliconflow/fp8` | 163840 | 0.01162 | 0.03485 | deepseek|SiliconFlow |
| 30 | `deepseek/deepseek-v3.2` | `deepseek/deepseek-v3.2-20251201` | SiliconFlow | `siliconflow/fp8` | 163840 | 0.01051 | 0.03152 | deepseek|SiliconFlow |
| 31 | `deepseek/deepseek-v3.2-exp` | `deepseek/deepseek-v3.2-exp` | SiliconFlow | `siliconflow/fp8` | 163840 | 0.00926 | 0.02777 | deepseek|SiliconFlow |
| 32 | `deepseek/deepseek-v4-flash` | `deepseek/deepseek-v4-flash-20260423` | Cohere | `cohere/fp8` | 1048576 | 0.00254 | 0.00761 | deepseek|Cohere |
| 33 | `deepseek/deepseek-v4-flash-0731` | `deepseek/deepseek-v4-flash-20260731` | Wafer | `wafer/us` | 1048576 | 0.00237 | 0.00712 | deepseek|Wafer |
| 34 | `deepseek/deepseek-v4-flash-vision-exp` | `deepseek/deepseek-v4-flash-vision-exp-20260821` | DeepInfra | `deepinfra/fp8/flex` | 1048576 | 0.00694 | 0.02081 | deepseek|DeepInfra |
| 35 | `deepseek/deepseek-v4-pro` | `deepseek/deepseek-v4-pro-20260423` | SiliconFlow | `siliconflow/fp8` | 1048576 | 0.03219 | 0.09658 | deepseek|SiliconFlow |
| 36 | `deepseek/deepseek-v4-pro-0813` | `deepseek/deepseek-v4-pro-20260813` | Baidu | `baidu/fp8` | 1048576 | 0.02330 | 0.06991 | deepseek|Baidu |
| 37 | `deepseek/deepseek-v4.1-flash` | `deepseek/deepseek-v4.1-flash-20260910` | Wafer | `wafer/us` | 1048576 | 0.00237 | 0.00711 | deepseek|Wafer |
| 38 | `deepseek/deepseek-v4.1-flash-1017` | `deepseek/deepseek-v4.1-flash-20261017` | Wafer | `wafer/us` | 1048576 | 0.00233 | 0.00699 | deepseek|Wafer |
| 39 | `deepseek/deepseek-v4.1-flash-1214` | `deepseek/deepseek-v4.1-flash-20261214` | Baidu | `baidu` | 1048576 | 0.00099 | 0.00298 | deepseek|Baidu |
| 40 | `elorian/glimpse` | `elorian/glimpse-20261016` | Together | `together` | 262144 | 0.02893 | 0.08679 | elorian|Together |
| 41 | `google/gemini-2.5-flash-lite` | `google/gemini-2.5-flash-lite` | Google AI Studio | `google-ai-studio/flex` | 1048576 | 0.00221 | 0.00663 | google|Google AI Studio |
| 42 | `google/gemini-3-flash-preview` | `google/gemini-3-flash-preview-20251217` | Google | `google-vertex/global/flex` | 1048576 | 0.01305 | 0.03916 | google |
| 43 | `google/gemini-3.1-flash-lite` | `google/gemini-3.1-flash-lite-20260507` | Google | `google-vertex/global/flex` | 1048576 | 0.00653 | 0.01958 | google |
| 44 | `google/gemini-3.1-pro-preview` | `google/gemini-3.1-pro-preview-20260219` | Google | `google-vertex/global/flex` | 1048576 | 0.05221 | 0.15665 | google |
| 45 | `google/gemini-3.1-pro-preview-customtools` | `google/gemini-3.1-pro-preview-customtools-20260219` | Google AI Studio | `google-ai-studio` | 1048576 | 0.10443 | 0.31329 | google|Google AI Studio |
| 46 | `google/gemini-3.5-flash` | `google/gemini-3.5-flash-20260519` | Google | `google-vertex/global/flex` | 1048576 | 0.03916 | 0.11748 | google |
| 47 | `google/gemini-3.8-flash` | `google/gemini-3.8-flash-20260902` | Google AI Studio | `google-ai-studio/flex` | 1048576 | 0.01808 | 0.05424 | google|Google AI Studio |
| 48 | `google/gemini-4-carbon` | `google/gemini-4-carbon-20261110` | Google AI Studio | `google-ai-studio/flex` | 1048576 | 0.09643 | 0.28929 | google|Google AI Studio |
| 49 | `google/gemini-4-hydrogen` | `google/gemini-4-hydrogen-20261112` | Google AI Studio | `google-ai-studio/flex` | 1048576 | 0.03616 | 0.10848 | google|Google AI Studio |
| 50 | `google/gemini-4-neon` | `google/gemini-4-neon-20261118` | Google AI Studio | `google-ai-studio/flex` | 1048576 | 0.07232 | 0.21697 | google|Google AI Studio |
| 51 | `google/gemini-helium` | `google/gemini-helium-20261218` | Google AI Studio | `google-ai-studio/flex` | 1048576 | 0.03616 | 0.10848 | google|Google AI Studio |
| 52 | `google/gemma-3-12b-it` | `google/gemma-3-12b-it` | DeepInfra | `deepinfra/bf16` | 131072 | 0.00201 | 0.00603 | google|DeepInfra |
| 53 | `google/gemma-3-27b-it` | `google/gemma-3-27b-it` | DeepInfra | `deepinfra/fp8/flex` | 131072 | 0.00232 | 0.00695 | google|DeepInfra |
| 54 | `google/gemma-3-4b-it` | `google/gemma-3-4b-it` | Parasail | `parasail/bf16` | 131072 | 0.00133 | 0.00399 | google|Parasail |
| 55 | `google/gemma-4-26b-a4b-it` | `google/gemma-4-26b-a4b-it-20260403` | Darkbloom | `darkbloom/int4` | 262144 | 0.00141 | 0.00423 | google|Darkbloom |
| 56 | `google/gemma-4-31b-it` | `google/gemma-4-31b-it-20260402` | PrimeIntellect | `primeintellect/fp8` | 262144 | 0.00276 | 0.00827 | google|PrimeIntellect |
| 57 | `ibm-granite/granite-4.2-8b` | `ibm-granite/granite-4.2-8b-20260831` | CoreWeave | `coreweave/bf16` | 131072 | 0.00229 | 0.00688 | ibm-granite|CoreWeave |
| 58 | `inclusionai/ling-3.1-flash` | `inclusionai/ling-3.1-flash-20261002` | Ant Digital | `antdigital/fp8` | 1048576 | 0.01609 | 0.04826 | inclusionai|Ant Digital |
| 59 | `inclusionai/ling-3.2-air` | `inclusionai/ling-3.2-air-20261125` | Featherless | `featherless/fp8` | 262144 | 0.01811 | 0.05432 | inclusionai|Featherless |
| 60 | `inference-net/schematron-v2-small` | `inference-net/schematron-v2-small-20260902` | InferenceNet | `inference-net/us` | 128000 | 0.00233 | 0.00699 | inference-net |
| 61 | `inference-net/schematron-v2-turbo` | `inference-net/schematron-v2-turbo-20260902` | InferenceNet | `inference-net/us` | 128000 | 0.00145 | 0.00434 | inference-net |
| 62 | `kt/midm-k-3.0-pro` | `kt/midm-k-3.0-pro` | KT | `kt/nvfp4` | 261795 | 0.00884 | 0.02653 | kt |
| 63 | `liquid/lfm-2.5-24b-a2b` | `liquid/lfm-2.5-24b-a2b-20261012` | Liquid | `liquid` | 128000 | 0.00421 | 0.01263 | liquid |
| 64 | `liquid/lfm-3-1.7b` | `liquid/lfm-3-1.7b-20261106` | Liquid | `liquid` | 262144 | 0.00306 | 0.00917 | liquid |
| 65 | `meta-llama/llama-3.1-70b-instruct` | `meta-llama/llama-3.1-70b-instruct` | Amazon Bedrock | `amazon-bedrock` | 131072 | 0.02319 | 0.06958 | meta-llama|Amazon Bedrock |
| 66 | `meta-llama/llama-3.1-8b-instruct` | `meta-llama/llama-3.1-8b-instruct` | DeepInfra | `deepinfra/fp8` | 131072 | 0.00072 | 0.00217 | meta-llama|DeepInfra |
| 67 | `meta-llama/llama-3.2-3b-instruct` | `meta-llama/llama-3.2-3b-instruct` | Parasail | `parasail/bf16` | 131072 | 0.00273 | 0.00819 | meta-llama|Parasail |
| 68 | `meta-llama/llama-3.3-70b-instruct` | `meta-llama/llama-3.3-70b-instruct` | DeepInfra | `deepinfra/turbo` | 131072 | 0.00410 | 0.01230 | meta-llama|DeepInfra |
| 69 | `meta-llama/llama-4-maverick` | `meta-llama/llama-4-maverick-17b-128e-instruct` | Parasail | `parasail/fp8` | 524288 | 0.01388 | 0.04163 | meta-llama|Parasail |
| 70 | `meta-llama/llama-4-scout` | `meta-llama/llama-4-scout-17b-16e-instruct` | DeepInfra | `deepinfra/fp8/flex` | 327680 | 0.00322 | 0.00965 | meta-llama|DeepInfra |
| 71 | `meta-llama/llama-guard-4-12b` | `meta-llama/llama-guard-4-12b` | DeepInfra | `deepinfra/bf16/flex` | 163840 | 0.00464 | 0.01392 | meta-llama|DeepInfra |
| 72 | `meta/muse-ember` | `meta/muse-ember-20261109` | Google | `google-vertex/global` | 1048576 | 0.00482 | 0.01446 | meta|Google |
| 73 | `meta/muse-ember-1.1` | `meta/muse-ember-1.1-20261208` | Meta | `meta` | 1048576 | 0.00338 | 0.01013 | meta |
| 74 | `meta/muse-glimmer-1.5` | `meta/muse-glimmer-1.5-20261218` | Io Net | `io-net/fp4` | 524288 | 0.01166 | 0.03497 | meta|Io Net |
| 75 | `meta/muse-glimmer-30b` | `meta/muse-glimmer-30b-20260810` | DeepInfra | `deepinfra/bf16` | 131072 | 0.01326 | 0.03979 | meta|DeepInfra |
| 76 | `meta/muse-spark-1.1` | `meta/muse-spark-1.1-20260709` | Meta | `meta` | 1048576 | 0.05227 | 0.15681 | meta |
| 77 | `meta/muse-spark-1.2` | `meta/muse-spark-1.2-20260805` | Meta | `meta` | 1048576 | 0.05227 | 0.15681 | meta |
| 78 | `meta/muse-spark-1.3` | `meta/muse-spark-1.3-20260902` | Azure | `azure` | 1048576 | 0.05227 | 0.15681 | meta|Azure |
| 79 | `meta/muse-spark-open` | `meta/muse-spark-open-20261015` | Modal | `modal` | 1000000 | 0.05227 | 0.15681 | meta|Modal |
| 80 | `meta/muse-wonder` | `meta/muse-wonder-20261012` | Azure | `azure` | 1048576 | 0.19286 | 0.57858 | meta|Azure |
| 81 | `minimax/minimax-m2.5` | `minimax/minimax-m2.5-20260211` | DigitalOcean | `digitalocean` | 65536 | 0.01326 | 0.03979 | minimax|DigitalOcean |
| 82 | `minimax/minimax-m2.7` | `minimax/minimax-m2.7-20260318` | Groq | `groq` | 196608 | 0.02413 | 0.07239 | minimax|Groq |
| 83 | `minimax/minimax-m3` | `minimax/minimax-m3-20260531` | DeepInfra | `deepinfra/fp8/flex` | 524288 | 0.00984 | 0.02952 | minimax|DeepInfra |
| 84 | `minimax/minimax-m3.1-flash` | `minimax/minimax-m3.1-flash-20261019` | Minimax | `minimax` | 1048576 | 0.00332 | 0.00995 | minimax |
| 85 | `minimax/minimax-m4` | `minimax/minimax-m4-20261203` | Modal | `modal/nvfp4` | 1048576 | 0.03497 | 0.10492 | minimax|Modal |
| 86 | `mistralai/ministral-14b-2512` | `mistralai/ministral-14b-2512` | Mistral | `mistral/zdr` | 262144 | 0.00644 | 0.01933 | mistralai|Mistral |
| 87 | `mistralai/ministral-3b-2512` | `mistralai/ministral-3b-2512` | Mistral | `mistral/zdr` | 131072 | 0.00322 | 0.00966 | mistralai|Mistral |
| 88 | `mistralai/ministral-8b-2512` | `mistralai/ministral-8b-2512` | Mistral | `mistral/zdr` | 262144 | 0.00483 | 0.01450 | mistralai|Mistral |
| 89 | `mistralai/mistral-large-2512` | `mistralai/mistral-large-2512` | Amazon Bedrock | `amazon-bedrock/us-east-2` | 262144 | 0.02011 | 0.06032 | mistralai|Amazon Bedrock |
| 90 | `mistralai/mistral-large-4-0` | `mistralai/mistral-large-4-0-20261006` | Mistral | `mistral/zdr` | 1048576 | 0.02815 | 0.08445 | mistralai|Mistral |
| 91 | `mistralai/mistral-medium-3-5` | `mistralai/mistral-medium-3.5-20260430` | Mistral | `mistral/zdr` | 262144 | 0.07232 | 0.21697 | mistralai|Mistral |
| 92 | `mistralai/mistral-nemo` | `mistralai/mistral-nemo` | DeepInfra | `deepinfra/fp8/flex` | 131072 | 0.00075 | 0.00225 | mistralai|DeepInfra |
| 93 | `mistralai/mistral-small-2603` | `mistralai/mistral-small-2603` | Mistral | `mistral/zdr` | 262144 | 0.00663 | 0.01990 | mistralai|Mistral |
| 94 | `mistralai/mistral-small-3.1-24b-instruct` | `mistralai/mistral-small-3.1-24b-instruct-2503` | Cloudflare | `cloudflare` | 128000 | 0.01212 | 0.03637 | mistralai|Cloudflare |
| 95 | `mistralai/mistral-small-3.2-24b-instruct` | `mistralai/mistral-small-3.2-24b-instruct-2506` | DeepInfra | `deepinfra/fp8/flex` | 128000 | 0.00233 | 0.00700 | mistralai|DeepInfra |
| 96 | `mistralai/pixtral-large-2502` | `mistralai/pixtral-large-2502` | Amazon Bedrock | `amazon-bedrock` | 128000 | 0.08043 | 0.24129 | mistralai|Amazon Bedrock |
| 97 | `moonshotai/kimi-k2.6` | `moonshotai/kimi-k2.6-20260420` | DigitalOcean | `digitalocean` | 262144 | 0.02568 | 0.07705 | moonshotai|DigitalOcean |
| 98 | `moonshotai/kimi-k2.7-code` | `moonshotai/kimi-k2.7-code-20260612` | CoreWeave | `coreweave/int4` | 262144 | 0.02893 | 0.08679 | moonshotai|CoreWeave |
| 99 | `moonshotai/kimi-k3` | `moonshotai/kimi-k3-20260715` | Wafer | `wafer/fast` | 1048576 | 0.06832 | 0.20495 | moonshotai|Wafer |
| 100 | `moonshotai/kimi-k3.1-pro` | `moonshotai/kimi-k3.1-pro-20261023` | KT | `kt/mxfp4` | 1048576 | 0.04046 | 0.12139 | moonshotai|KT |
| 101 | `moonshotai/kimi-k3.2-flash` | `moonshotai/kimi-k3.2-flash-20261221` | Fireworks | `fireworks` | 1048576 | 0.01326 | 0.03979 | moonshotai|Fireworks |
| 102 | `morph/morph-v3-fast` | `morph/morph-v3-fast` | Morph | `morph/fp8` | 262144 | 0.02737 | 0.08212 | morph |
| 103 | `morph/morph-v3-large` | `morph/morph-v3-large` | Morph | `morph/fp8` | 262144 | 0.03299 | 0.09898 | morph |
| 104 | `motif-technologies/motif-3` | `motif-technologies/motif-3` | KT | `kt/nvfp4` | 262144 | 0.01326 | 0.03979 | motif-technologies|KT |
| 105 | `nex-agi/nex-ic` | `nex-agi/nex-ic-20261217` | Nex AGI | `nex-agi/fp8` | 262144 | 0.02653 | 0.07959 | nex-agi |
| 106 | `nvidia/nemotron-3-super-120b-a12b` | `nvidia/nemotron-3-super-120b-a12b-20230311` | DeepInfra | `deepinfra/bf16/flex` | 262144 | 0.00297 | 0.00892 | nvidia|DeepInfra |
| 107 | `nvidia/nemotron-3-ultra-550b-a55b` | `nvidia/nemotron-3-ultra-550b-a55b-20260604` | KT | `kt/nvfp4` | 262144 | 0.01505 | 0.04516 | nvidia|KT |
| 108 | `nvidia/nemotron-3.5-lightning` | `nvidia/nemotron-3.5-lightning-20260807` | Darkbloom | `darkbloom/int4` | 262144 | 0.00095 | 0.00284 | nvidia|Darkbloom |
| 109 | `nvidia/nemotron-3.5-super-vl` | `nvidia/nemotron-3.5-super-vl-20261015` | Darkbloom | `darkbloom/nvfp4` | 262144 | 0.00309 | 0.00928 | nvidia|Darkbloom |
| 110 | `openai/gpt-4o-2024-11-20` | `openai/gpt-4o-2024-11-20` | OpenAI | `openai` | 128000 | 0.11054 | 0.33161 | openai |
| 111 | `openai/gpt-4o-mini-2024-07-18` | `openai/gpt-4o-mini-2024-07-18` | OpenAI | `openai` | 128000 | 0.00663 | 0.01990 | openai |
| 112 | `openai/gpt-oss-120b` | `openai/gpt-oss-120b` | Near AI | `near-ai/fp4` | 131072 | 0.00145 | 0.00434 | openai|Near AI |
| 113 | `openai/gpt-oss-20b` | `openai/gpt-oss-20b` | Darkbloom | `darkbloom/fp4` | 131072 | 0.00082 | 0.00246 | openai|Darkbloom |
| 114 | `openai/gpt-oss-safeguard-20b` | `openai/gpt-oss-safeguard-20b` | Amazon Bedrock | `amazon-bedrock/us-east-2` | 131072 | 0.00278 | 0.00833 | openai|Amazon Bedrock |
| 115 | `particle-ai/particle-1` | `particle-ai/particle-1-20261027` | Particle AI | `particle-ai/fp8` | 1048576 | 0.00398 | 0.01193 | particle-ai |
| 116 | `perplexity/sonar` | `perplexity/sonar` | Perplexity | `perplexity` | 127072 | 0.03222 | 0.09664 | perplexity |
| 117 | `perplexity/sonar-deep-research` | `perplexity/sonar-deep-research` | Perplexity | `perplexity` | 128000 | 0.08843 | 0.26529 | perplexity |
| 118 | `perplexity/sonar-pro` | `perplexity/sonar-pro` | Perplexity | `perplexity` | 200000 | 0.14464 | 0.43394 | perplexity |
| 119 | `perplexity/sonar-pro-search` | `perplexity/sonar-pro-search` | Perplexity | `perplexity` | 200000 | 0.14464 | 0.43394 | perplexity |
| 120 | `perplexity/sonar-reasoning-pro` | `perplexity/sonar-reasoning-pro` | Perplexity | `perplexity` | 128000 | 0.08843 | 0.26529 | perplexity |
| 121 | `prime-intellect/intellect-4` | `prime-intellect/intellect-4-20261218` | PrimeIntellect | `primeintellect/mxfp8` | 1048576 | 0.00442 | 0.01326 | prime-intellect |
| 122 | `prism-ml/ternary-bonsai-2-27b` | `prism-ml/ternary-bonsai-2-27b-20260918` | Darkbloom | `darkbloom/int4` | 262144 | 0.00412 | 0.01235 | prism-ml|Darkbloom |
| 123 | `prism-ml/ternary-bonsai-2-9b` | `prism-ml/ternary-bonsai-2-9b-20261015` | Darkbloom | `darkbloom/int4` | 262144 | 0.00278 | 0.00833 | prism-ml|Darkbloom |
| 124 | `qwen/qwen-plus` | `qwen/qwen-plus-2025-01-25` | Alibaba | `alibaba` | 1000000 | 0.01046 | 0.03137 | qwen|Alibaba |
| 125 | `qwen/qwen2.5-vl-72b-instruct` | `qwen/qwen2.5-vl-72b-instruct` | Parasail | `parasail/fp8` | 128000 | 0.02657 | 0.07972 | qwen|Parasail |
| 126 | `qwen/qwen3-235b-a22b-2507` | `qwen/qwen3-235b-a22b-07-25` | DeepInfra | `deepinfra/fp8/flex` | 262144 | 0.00379 | 0.01137 | qwen|DeepInfra |
| 127 | `qwen/qwen3-30b-a3b-instruct-2507` | `qwen/qwen3-30b-a3b-instruct-2507` | SiliconFlow | `siliconflow/fp8` | 262144 | 0.00374 | 0.01122 | qwen|SiliconFlow |
| 128 | `qwen/qwen3-coder` | `qwen/qwen3-coder-480b-a35b-07-25` | DeepInfra | `deepinfra/turbo` | 262144 | 0.01246 | 0.03739 | qwen|DeepInfra |
| 129 | `qwen/qwen3-coder-30b-a3b-instruct` | `qwen/qwen3-coder-30b-a3b-instruct` | SiliconFlow | `siliconflow/fp8` | 262144 | 0.00310 | 0.00929 | qwen|SiliconFlow |
| 130 | `qwen/qwen3-coder-flash` | `qwen/qwen3-coder-flash` | Alibaba | `alibaba` | 1000000 | 0.00940 | 0.02821 | qwen|Alibaba |
| 131 | `qwen/qwen3-coder-next` | `qwen/qwen3-coder-next-2025-02-03` | Chutes | `chutes/fp4` | 262144 | 0.00630 | 0.01891 | qwen|Chutes |
| 132 | `qwen/qwen3-next-80b-a3b-instruct` | `qwen/qwen3-next-80b-a3b-instruct-2509` | DeepInfra | `deepinfra/fp8/flex` | 262144 | 0.00555 | 0.01665 | qwen|DeepInfra |
| 133 | `qwen/qwen3-vl-235b-a22b-instruct` | `qwen/qwen3-vl-235b-a22b-instruct` | DeepInfra | `deepinfra/fp8` | 262144 | 0.00916 | 0.02749 | qwen|DeepInfra |
| 134 | `qwen/qwen3-vl-30b-a3b-instruct` | `qwen/qwen3-vl-30b-a3b-instruct` | DeepInfra | `deepinfra/fp8` | 262144 | 0.00663 | 0.01990 | qwen|DeepInfra |
| 135 | `qwen/qwen3-vl-8b-instruct` | `qwen/qwen3-vl-8b-instruct` | Parasail | `parasail/bf16` | 262144 | 0.01005 | 0.03016 | qwen|Parasail |
| 136 | `qwen/qwen3.5-122b-a10b` | `qwen/qwen3.5-122b-a10b-20260224` | Alibaba | `alibaba` | 262144 | 0.01566 | 0.04697 | qwen|Alibaba |
| 137 | `qwen/qwen3.5-27b` | `qwen/qwen3.5-27b-20260224` | Alibaba | `alibaba` | 262144 | 0.01174 | 0.03523 | qwen|Alibaba |
| 138 | `qwen/qwen3.5-35b-a3b` | `qwen/qwen3.5-35b-a3b-20260224` | Darkbloom | `darkbloom/fp4` | 262144 | 0.00483 | 0.01450 | qwen|Darkbloom |
| 139 | `qwen/qwen3.5-397b-a17b` | `qwen/qwen3.5-397b-a17b-20260216` | DeepInfra | `deepinfra/fp8/flex` | 262144 | 0.01976 | 0.05927 | qwen|DeepInfra |
| 140 | `qwen/qwen3.5-9b` | `qwen/qwen3.5-9b-20260310` | PrimeIntellect | `primeintellect/flex` | 262144 | 0.00145 | 0.00435 | qwen|PrimeIntellect |
| 141 | `qwen/qwen3.5-flash-02-23` | `qwen/qwen3.5-flash-20260224` | Alibaba | `alibaba` | 1000000 | 0.00287 | 0.00862 | qwen|Alibaba |
| 142 | `qwen/qwen3.5-plus-02-15` | `qwen/qwen3.5-plus-20260216` | Alibaba | `alibaba` | 1000000 | 0.01358 | 0.04073 | qwen|Alibaba |
| 143 | `qwen/qwen3.5-plus-20260420` | `qwen/qwen3.5-plus-20260420` | Alibaba | `alibaba` | 1000000 | 0.01566 | 0.04699 | qwen|Alibaba |
| 144 | `qwen/qwen3.6-27b` | `qwen/qwen3.6-27b-20260422` | DeepInfra | `deepinfra/fp8/flex` | 262144 | 0.01746 | 0.05239 | qwen|DeepInfra |
| 145 | `qwen/qwen3.6-35b-a3b` | `qwen/qwen3.6-35b-a3b-20260415` | Darkbloom | `darkbloom/fp4` | 262144 | 0.00421 | 0.01263 | qwen|Darkbloom |
| 146 | `qwen/qwen3.6-flash` | `qwen/qwen3.6-flash` | Alibaba | `alibaba` | 1000000 | 0.00979 | 0.02937 | qwen|Alibaba |
| 147 | `qwen/qwen3.6-plus` | `qwen/qwen3.6-plus-04-02` | Alibaba | `alibaba` | 1000000 | 0.01697 | 0.05091 | qwen|Alibaba |
| 148 | `qwen/qwen3.7-flash` | `qwen/qwen3.7-flash-20260727` | Alibaba | `alibaba` | 1000000 | 0.00137 | 0.00410 | qwen|Alibaba |
| 149 | `qwen/qwen3.7-max` | `qwen/qwen3.7-max-20260520` | Alibaba | `alibaba` | 1000000 | 0.05932 | 0.17795 | qwen|Alibaba |
| 150 | `qwen/qwen3.7-plus` | `qwen/qwen3.7-plus-20260602` | Alibaba | `alibaba/us-east-1` | 1000000 | 0.01415 | 0.04245 | qwen|Alibaba |
| 151 | `qwen/qwen3.8-27b` | `qwen/qwen3.8-27b-20260814` | PrimeIntellect | `primeintellect/flex` | 262144 | 0.00559 | 0.01677 | qwen|PrimeIntellect |
| 152 | `qwen/qwen3.8-flash` | `qwen/qwen3.8-flash-20260826` | Alibaba | `alibaba/us-east-1` | 1000000 | 0.00611 | 0.01834 | qwen|Alibaba |
| 153 | `qwen/qwen3.8-max-0902` | `qwen/qwen3.8-max-20260902` | Alibaba | `alibaba/us-east-1` | 1000000 | 0.08043 | 0.24129 | qwen|Alibaba |
| 154 | `qwen/qwen3.8-max-prime` | `qwen/qwen3.8-max-prime-20260923` | Alibaba | `alibaba` | 1000000 | 0.16086 | 0.48258 | qwen|Alibaba |
| 155 | `qwen/qwen3.8-omni-flash` | `qwen/qwen3.8-omni-flash-20260918` | Alibaba | `alibaba` | 1000000 | 0.00611 | 0.01834 | qwen|Alibaba |
| 156 | `qwen/qwen4-35b-a3b` | `qwen/qwen4-35b-a3b-20261203` | Venice | `venice/fp8` | 500000 | 0.00116 | 0.00349 | qwen|Venice |
| 157 | `qwen/qwen4-max` | `qwen/qwen4-max-20261115` | Alibaba | `alibaba/us-east-1` | 1000000 | 0.05731 | 0.17192 | qwen|Alibaba |
| 158 | `radixark/daisyrose-27b` | `radixark/daisyrose-27b-20261120` | DeepInfra | `deepinfra/fp8` | 262144 | 0.01564 | 0.04693 | radixark|DeepInfra |
| 159 | `reflection/beam-1.0-501b-a23b` | `reflection/beam-1.0-501b-a23b-20261016` | Reflection | `reflection` | 1048576 | 0.00513 | 0.01538 | reflection |
| 160 | `rekaai/reka-flash-3` | `rekaai/reka-flash-3` | Reka | `reka` | 65536 | 0.00362 | 0.01086 | rekaai|Reka |
| 161 | `relace/relace-search` | `relace/relace-search-20251208` | Relace | `relace/bf16` | 256000 | 0.04022 | 0.12065 | relace |
| 162 | `ricursiveai/ripple-65b-preview` | `ricursiveai/ripple-65b-preview-20261104` | Together | `together` | 131072 | 0.00804 | 0.02413 | ricursiveai|Together |
| 163 | `stepfun/step-3.7-flash` | `stepfun/step-3.7-flash-20260528` | StepFun | `stepfun/fp8` | 256000 | 0.01024 | 0.03073 | stepfun |
| 164 | `stepfun/step-5` | `stepfun/step-5-20261130` | Together | `together` | 1048576 | 0.03902 | 0.11704 | stepfun|Together |
| 165 | `tencent/hy4` | `tencent/hy4-20261104` | Venice | `venice/fp4` | 1048576 | 0.01677 | 0.05030 | tencent|Venice |
| 166 | `tencent/hy4-flash` | `tencent/hy4-flash-20261116` | Fireworks | `fireworks/spot` | 524288 | 0.00155 | 0.00465 | tencent|Fireworks |
| 167 | `tencent/hy4.1-flash` | `tencent/hy4.1-flash-20261224` | Tencent | `tencent/fp8` | 1048576 | 0.00155 | 0.00465 | tencent |
| 168 | `thedrummer/cydonia-24b-v4.1` | `thedrummer/cydonia-24b-v4.1` | Parasail | `parasail/bf16` | 131072 | 0.01046 | 0.03139 | thedrummer|Parasail |
| 169 | `thedrummer/unslopnemo-12b` | `thedrummer/unslopnemo-12b` | Parasail | `parasail/bf16` | 1024000 | 0.01289 | 0.03866 | thedrummer|Parasail |
| 170 | `thinkingmachines/inkling` | `thinkingmachines/inkling-20260715` | Modal | `modal/nvfp4` | 1048576 | 0.05386 | 0.16157 | thinkingmachines|Modal |
| 171 | `thinkingmachines/inkling-2-mini` | `thinkingmachines/inkling-2-mini-20261120` | Darkbloom | `darkbloom/nvfp4` | 1048576 | 0.00109 | 0.00328 | thinkingmachines|Darkbloom |
| 172 | `thinkingmachines/inkling-2-small` | `thinkingmachines/inkling-2-small-20261107` | PrimeIntellect | `primeintellect/flex` | 1048576 | 0.00623 | 0.01870 | thinkingmachines|PrimeIntellect |
| 173 | `thinkingmachines/inkling-small:batch` | `thinkingmachines/inkling-small-20260730` | DeepInfra | `deepinfra/fp8` | 524288 | 0.01400 | 0.04199 | thinkingmachines|DeepInfra |
| 174 | `tngtech/deepseek-r1t2-chimera` | `tngtech/deepseek-r1t2-chimera` | Featherless | `featherless/fp4` | 131072 | 0.03871 | 0.11614 | tngtech|Featherless |
| 175 | `upstage/solar-mini-4-5` | `upstage/solar-mini-4-5-20261125` | Upstage | `upstage/zdr` | 524288 | 0.00133 | 0.00398 | upstage |
| 176 | `upstage/solar-pro-4-contributor` | `upstage/solar-pro-4-contributor-20261125` | Upstage | `upstage` | 524288 | 0.00398 | 0.01194 | upstage |
| 177 | `upstage/solar-pro4` | `upstage/solar-pro4-20260810` | Upstage | `upstage/zdr` | 524288 | 0.00663 | 0.01990 | upstage |
| 178 | `writer/palmyra-x5` | `writer/palmyra-x5-20250428` | Amazon Bedrock | `amazon-bedrock` | 1040000 | 0.04093 | 0.12279 | writer|Amazon Bedrock |
| 179 | `x-ai/grok-4.20` | `x-ai/grok-4.20-20260309` | xAI | `xai/zdr` | 2000000 | 0.04527 | 0.13581 | x-ai |
| 180 | `x-ai/grok-4.20-multi-agent` | `x-ai/grok-4.20-multi-agent-20260309` | xAI | `xai/zdr` | 2000000 | 0.04527 | 0.13581 | x-ai |
| 181 | `x-ai/grok-4.3` | `x-ai/grok-4.3-20260430` | xAI | `xai/zdr` | 1000000 | 0.04527 | 0.13581 | x-ai |
| 182 | `x-ai/grok-4.5` | `x-ai/grok-4.5-20260708` | xAI | `xai/zdr` | 500000 | 0.08043 | 0.24129 | x-ai |
| 183 | `x-ai/grok-4.6` | `x-ai/grok-4.6-20260810` | xAI | `xai/zdr` | 500000 | 0.08043 | 0.24129 | x-ai |
| 184 | `xiaomi/mimo-v2.6-flash` | `xiaomi/mimo-v2.6-flash-20260921` | Venice | `venice/fp8` | 1000000 | 0.00254 | 0.00761 | xiaomi|Venice |
| 185 | `xiaomi/mimo-v2.6-flash-mopd` | `xiaomi/mimo-v2.6-flash-mopd-20260927` | Featherless | `featherless/fp8` | 1048576 | 0.01811 | 0.05432 | xiaomi|Featherless |
| 186 | `xiaomi/mimo-v2.6-pro` | `xiaomi/mimo-v2.6-pro-20260921` | Inworld | `inworld/us` | 524288 | 0.01327 | 0.03981 | xiaomi|Inworld |
| 187 | `xiaomi/mimo-v2.6-pro-ultraspeed` | `xiaomi/mimo-v2.6-pro-ultraspeed-20260921` | Xiaomi | `xiaomi/fp8` | 1048576 | 0.15754 | 0.47261 | xiaomi |
| 188 | `z-ai/glm-4.5-air` | `z-ai/glm-4.5-air` | SiliconFlow | `siliconflow/fp8` | 131072 | 0.00739 | 0.02217 | z-ai|SiliconFlow |
| 189 | `z-ai/glm-4.6` | `z-ai/glm-4.6` | DeepInfra | `deepinfra/fp4/flex` | 202752 | 0.01769 | 0.05306 | z-ai|DeepInfra |
| 190 | `z-ai/glm-4.6v` | `z-ai/glm-4.6-20251208` | Z.AI | `z-ai/fp8` | 131072 | 0.01206 | 0.03619 | z-ai|Z.AI |
| 191 | `z-ai/glm-4.7` | `z-ai/glm-4.7-20251222` | DeepInfra | `deepinfra/fp4/flex` | 202752 | 0.01463 | 0.04389 | z-ai|DeepInfra |
| 192 | `z-ai/glm-4.7-flash` | `z-ai/glm-4.7-flash-20260119` | Cloudflare | `cloudflare` | 131072 | 0.00331 | 0.00992 | z-ai|Cloudflare |
| 193 | `z-ai/glm-5` | `z-ai/glm-5-20260211` | StreamLake | `streamlake/fp8` | 198000 | 0.02461 | 0.07383 | z-ai|StreamLake |
| 194 | `z-ai/glm-5.1` | `z-ai/glm-5.1-20260406` | StreamLake | `streamlake/fp8` | 200000 | 0.03940 | 0.11820 | z-ai|StreamLake |
| 195 | `z-ai/glm-5.2` | `z-ai/glm-5.2-20260616` | Wafer | `wafer/us` | 1048576 | 0.02263 | 0.06790 | z-ai|Wafer |
| 196 | `z-ai/glm-5.3` | `z-ai/glm-5.3-20260816` | Wafer | `wafer/us` | 1048576 | 0.00840 | 0.02520 | z-ai|Wafer |
| 197 | `z-ai/glm-5.3-flash` | `z-ai/glm-5.3-flash-20260826` | Fireworks | `fireworks/spot/flex` | 1048576 | 0.00156 | 0.00467 | z-ai|Fireworks |
| 198 | `z-ai/glm-5.3-flashx` | `z-ai/glm-5.3-flashx-20260918` | Z.AI | `z-ai/fp8` | 1048576 | 0.01544 | 0.04632 | z-ai|Z.AI |
| 199 | `z-ai/glm-5.3-flashx-legal` | `z-ai/glm-5.3-flashx-legal-20261102` | Z.AI | `z-ai/fp8` | 1048576 | 0.01544 | 0.04632 | z-ai|Z.AI |
| 200 | `z-ai/glm-5.3-prime` | `z-ai/glm-5.3-prime-20260921` | Alibaba | `alibaba` | 1000000 | 0.06852 | 0.20556 | z-ai|Alibaba |
| 201 | `z-ai/glm-5.4` | `z-ai/glm-5.4-20261202` | Thinking Machines | `thinkingmachines/fp4` | 1048576 | 0.01477 | 0.04431 | z-ai|Thinking Machines |
| 202 | `z-ai/glm-5v-turbo` | `z-ai/glm-5v-turbo-20260401` | Z.AI | `z-ai/fp8` | 202752 | 0.04986 | 0.14957 | z-ai|Z.AI |

Coste máximo por llamada (§3.2.6): **28215 tokens de prompt × precio de prompt del endpoint + 4000 tokens × precio de completion del endpoint**, a las tarifas del endpoint fijado en el catálogo congelado. La cota de 28215 es la cota superior de tokens del prompt mayor posible de este ciclo: los bytes UTF-8 del prompt peor caso bajo los rangos de equivalencia de §7 de este documento (plantilla congelada + los tres bloques en su máximo de rango); ningún tokenizador produce más tokens que bytes. Coste máximo por candidato (§3.5.2, aritmética del delta R4): (2 llamadas + 1 rescate) × coste máximo por llamada.

## 4. Dominios (§3.3, delta R2)

Dominio = la pareja (organización del modelo, proveedor que sirve); si coinciden — comparación normalizada en minúsculas, sin espacios ni guiones —, el dominio es esa organización. La concentración del panel completo (≤ 2 asientos por dominio) se aplicará en la asignación de P2 (§3.7) sobre estos dominios:

| Dominio | Candidatos elegibles |
|---|---|
| aion-labs | 5 |
| amazon|Amazon Bedrock | 4 |
| amazon|Doubleword | 1 |
| anthropic|Azure | 1 |
| anthropic|Claude Platform on AWS | 3 |
| baidu | 2 |
| bytedance-seed|Seed | 3 |
| cognitivecomputations|Venice | 1 |
| cohere | 4 |
| deepseek|Baidu | 2 |
| deepseek|Cohere | 1 |
| deepseek|DeepInfra | 3 |
| deepseek|SiliconFlow | 5 |
| deepseek|StreamLake | 1 |
| deepseek|Wafer | 3 |
| elorian|Together | 1 |
| google | 4 |
| google|Darkbloom | 1 |
| google|DeepInfra | 2 |
| google|Google AI Studio | 7 |
| google|Parasail | 1 |
| google|PrimeIntellect | 1 |
| ibm-granite|CoreWeave | 1 |
| inclusionai|Ant Digital | 1 |
| inclusionai|Featherless | 1 |
| inference-net | 2 |
| kt | 1 |
| liquid | 2 |
| meta | 3 |
| meta-llama|Amazon Bedrock | 1 |
| meta-llama|DeepInfra | 4 |
| meta-llama|Parasail | 2 |
| meta|Azure | 2 |
| meta|DeepInfra | 1 |
| meta|Google | 1 |
| meta|Io Net | 1 |
| meta|Modal | 1 |
| minimax | 1 |
| minimax|DeepInfra | 1 |
| minimax|DigitalOcean | 1 |
| minimax|Groq | 1 |
| minimax|Modal | 1 |
| mistralai|Amazon Bedrock | 2 |
| mistralai|Cloudflare | 1 |
| mistralai|DeepInfra | 2 |
| mistralai|Mistral | 6 |
| moonshotai|CoreWeave | 1 |
| moonshotai|DigitalOcean | 1 |
| moonshotai|Fireworks | 1 |
| moonshotai|KT | 1 |
| moonshotai|Wafer | 1 |
| morph | 2 |
| motif-technologies|KT | 1 |
| nex-agi | 1 |
| nvidia|Darkbloom | 2 |
| nvidia|DeepInfra | 1 |
| nvidia|KT | 1 |
| openai | 2 |
| openai|Amazon Bedrock | 1 |
| openai|Darkbloom | 1 |
| openai|Near AI | 1 |
| particle-ai | 1 |
| perplexity | 5 |
| prime-intellect | 1 |
| prism-ml|Darkbloom | 2 |
| qwen|Alibaba | 17 |
| qwen|Chutes | 1 |
| qwen|Darkbloom | 2 |
| qwen|DeepInfra | 7 |
| qwen|Parasail | 2 |
| qwen|PrimeIntellect | 2 |
| qwen|SiliconFlow | 2 |
| qwen|Venice | 1 |
| radixark|DeepInfra | 1 |
| reflection | 1 |
| rekaai|Reka | 1 |
| relace | 1 |
| ricursiveai|Together | 1 |
| stepfun | 1 |
| stepfun|Together | 1 |
| tencent | 1 |
| tencent|Fireworks | 1 |
| tencent|Venice | 1 |
| thedrummer|Parasail | 2 |
| thinkingmachines|Darkbloom | 1 |
| thinkingmachines|DeepInfra | 1 |
| thinkingmachines|Modal | 1 |
| thinkingmachines|PrimeIntellect | 1 |
| tngtech|Featherless | 1 |
| upstage | 3 |
| writer|Amazon Bedrock | 1 |
| x-ai | 5 |
| xiaomi | 1 |
| xiaomi|Featherless | 1 |
| xiaomi|Inworld | 1 |
| xiaomi|Venice | 1 |
| z-ai|Alibaba | 1 |
| z-ai|Cloudflare | 1 |
| z-ai|DeepInfra | 2 |
| z-ai|Fireworks | 1 |
| z-ai|SiliconFlow | 1 |
| z-ai|StreamLake | 2 |
| z-ai|Thinking Machines | 1 |
| z-ai|Wafer | 2 |
| z-ai|Z.AI | 4 |

## 5. Condiciones de apertura (§3.5): estado en P1a

- **§3.5.1 (≥ 18 elegibles distintos): CUMPLIDA en P1a** — 202 elegibles tras la deduplicación.
- **§3.5.2 (peor caso de la escalera ≤ 0,55 $): NO EVALUABLE en P1a, por construcción, y no se declara cumplida.** La suma que define el prerregistro es sobre los candidatos **de la escalera**, y la escalera nace de E en P1b (§3.3): en P1a no existe ninguna escalera sobre la que sumarla. Lo que P1a fija y publica es la aritmética completa — el peor caso por candidato de los 202 elegibles (tabla de §3) — y dos cotas de referencia, sin efecto de puerta: la suma de los 20 peores casos mayores es **7.785758 $** (sobre el tope: ninguna cota previa garantiza el encaje, y un candidato caro en la escalera puede bastar para no encajar) y la de los 20 menores es **0.078429 $**. **La verificación que manda es la de P1b, sobre la escalera real, antes de la primera llamada**, conforme a §3.5; si allí el peor caso no encaja, el instrumento cierra NO_EVALUADA por puerta de panel sin ninguna llamada (§3.7.6), y así queda asentado aquí de antemano.
- **§3.5.3 y §3.5.4:** propias de P1b por su definición (libros generados y revisados; secuencia de entropía completada). Quedan asentadas como pendientes de P1b.

## 6. Aparato de libros fijado (§3.4, delta R3)

Generador, resolutor, prompt y reglas: **los del aparato construido en la preparación de SN-9** (paquete de preparación de SN-9, manifiesto raíz `d482f27b65b436738ec8387038056328b4790a010a67dd7c036ad85932b39c4d`), fijados aquí por versión y huella SHA-256, recomputados sobre los bytes de la carpeta de preparación de SN-9 y coincidentes con aquel manifiesto en todas las piezas salvo la diferencia declarada al pie:

| Rol | Pieza | SHA-256 |
|---|---|---|
| Generador (motor) | `motor_corrida_sn9.py` | `f62ad86807947752b1af08d4d246f16d7f51363804a0ee8d3dc38f195d4c11e2` |
| Generador (corazón) | `gen2_sn9.py` | `551524621738f9e5117ea57ab4bf273010d2416e8229799fa3082e01aafb3dc5` |
| Generador (libro mayor) | `libro_mayor.py` | `513652d0e2cdab3c44fed2c3b6fefa85b43c898b891e2ed5d7ecd867437a5cb9` |
| Generador (demanda persistente) | `demanda_sn9.py` | `63cabdd5255c8c824e9eae0b45a14ace6597ee4a810ab82e51433e143b8ad5f2` |
| Generador (libro A, sombra) | `correr_sombra_sn9.py` | `c1c117490a53135b0ffa856d1f6131c517044c281776e0512566fa97db49e8b0` |
| Generador (libro B, presentación) | `correr_canario_presentacion_sn9.py` | `eee9de8a63ff1a5e63a055b8f05aa6786b0cfc1f20c771bd3051415bff7832e1` |
| Generador (registro de presentación) | `registro_presentacion_sn9.py` | `69cff88c31a5ebc5bb14f3aee3713f49bbf3aa37da2305abec3f1ab198179d70` |
| Material (preparador) | `preparar_material_sn9.py` | `fdb7787a6298a60124da05a5900e5ec4099a3b61941b614f733229845686a8a8` |
| Material (utilidades y anonimización) | `util_libro_sn9.py` | `b831f84c70f707dcf295e73bb70be5080b2a758c9e0c754803f22c1f28885288` |
| Resolutor determinista | `puntuador_sn9.py` | `b9df98eb9ec8528cadb3b1edd0f5cdd990f1885e32e3dc64b7247fc53159c66e` |
| Resolutor (lector de referencia) | `lector_referencia_sn9.py` | `ffa84c328640886c07403ea05e77878ca0fb62d8c9d37bb5ccdb0afd6791e02d` |
| Verificador de integridad | `verificar_sn9.py` | `8e79b1aa8828b19640076db8e3a454f831d238c8aed86bfb82c60cbe790e5153` |
| Segundo verificador | `verificar_sn9_segundo.py` | `75002aae54c1b9ff160376d7adc342b2d79d458ff5e9d646489a90c9cc138bfd` |
| Prompt de material | `PROMPT-JUECES-SN9.txt` | `8d5b8605f93babe0df5f5b81190df79542bab0544268958b9610114f03101dd7` |
| Reglas de material y anonimización | `REGLAS-MATERIAL-SN9.md` | `abb48591e174d620814021704fe87cd77d5d50cdc43079b31c3c7d61b4aea619` |
| Capa común de llamada | `jueces_sn9_comun.py` | `f10d564cf8c58b01558fa466f87fd11588b1b16318a17cae3845d1a00331c85c` |
| Terreno de los generadores | `terreno-sn9.json` | `40690be5b9cc909d31c78663b4357e710d9fe52a97350a6850597d4b328aa625` |

**Diferencia declarada (heredada de SN-9):** la copia de `libro_mayor.py` que viajó en el paquete de preparación de SN-9 tiene huella `8d9c915b…6b1` porque su cabecera con el nombre completo del fundador fue saneada solo en la copia viajera; la pieza que corre — y la que aquí se fija — es el original, `513652d0…cb9`, idéntico en todo el código. **Punto de inyección de la instancia (P1b):** ambos generadores fijan su semilla maestra en `cfg["semilla_maestra"]`; la instancia (X, k) de P1b se genera poniendo ahí el valor derivado de §8 de este documento, sin tocar ninguna pieza fijada.

**Pieza nueva de este ciclo, fijada aquí:** el clasificador de respuesta cruda del rescate (§3.6, delta R4): `clasificar_respuesta_cruda.py`, SHA-256 `9f8f3a73c85e34f3a060305003122d57beaa700ff60ece6eec291d415e0eaefb`, con su batería incorporada corrida en esta fase: **22/22 casos correctos**. Opera solo sobre el registro crudo de la llamada y nunca consulta la verdad de terreno.

## 7. Equivalencia estructural frente a los libros de SN-9 (§3.4, delta R3): tabla congelada

Medida sobre **los dos libros de cualificación de SN-9** — el libro de la sombra y el libro del canario de presentación, carpetas oficiales de la preparación de SN-9 en el PC — con el aparato fijado en §6. Antes de medir, los materiales se verificaron contra las huellas congeladas en el resultado de la cualificación de SN-9 (`calificacion_resultado.json`): las seis huellas de material y las dos huellas de prompt recomputan exactas (sombra: materiales `8bf26e7e…`, `89bad461…`, `4fdf40c4…`, prompt `4cea94d9…`; presentación: `99b5d51a…`, `f37165f3…`, `43c245e5…`, prompt `67a1340b…`). Huellas de los libros (`libro.jsonl`): sombra `befd48342b84d0f4da373311c4a137fd2385d0a842317b77df93451bb1b53005`; presentación `db9a9e2600ba4f3957d566a2c42cc3914646ad60c830857d9cf4858255ef4872`.

**Definiciones mecánicas congeladas** (las implementa `computar_metricas_sn9.py`, pieza de este paquete; los valores por libro van en `metricas-sn9.json`):

- *Cardinalidad del conjunto asumido* de una muerte: el tamaño del **objeto** recomputado desde el libro por `motor_corrida_sn9.verdad_desde_proyeccion` (la verdad de terreno de la muerte).
- *Tamaño de la bandeja*: el de esa misma verdad.
- *Número de promesas del libro*: asientos `PROMESA_CREADA` del libro completo.
- *Número de señuelos del libro*: suma sobre la terna de (|bandeja| − |objeto|) — promesas que llegaron a una bandeja y no al objeto —.
- *Longitud del material de juicio*: caracteres del bloque exacto de esa muerte en el prompt del juez, construido por `jueces_sn9_comun.construir_prompt` con la plantilla congelada; la total, caracteres del prompt completo.
- *Unicidad de la respuesta*: exactamente 1 (sin rango), comprobada por el resolutor determinista en cada instancia.

| Muerte | Conjunto asumido [mín, máx] | Bandeja [mín, máx] | Longitud del material (caracteres) [mín, máx] |
|---|---|---|---|
| M09 | [1, 4] | [1, 8] | [5949, 10547] |
| M10 | [0, 0] | [0, 0] | [4857, 6230] |
| M11 | [1, 2] | [2, 4] | [5661, 9409] |

| Métrica del libro | [mín, máx] |
|---|---|
| Promesas del libro | [19, 44] |
| Señuelos del libro | [0, 7] |
| Longitud total del prompt (caracteres) | [22169, 24392] |

**Presencia efectiva de clases de trampa (patrón exacto, sin rango):** la instancia del libro A reproduce el patrón del libro de la sombra de SN-9 y la del libro B el del libro de presentación, muerte a muerte. Clases (predicados computados desde el libro y la verdad con `demanda_sn9`: desenlace y atribución de la demanda de la difunta; composición por contraparte; y la verdad recomputada):

| Muerte | Libro A (patrón de la sombra de SN-9) | Libro B (patrón del libro de presentación de SN-9) |
|---|---|---|
| M09 | demanda_tomada_en_reintento, gemela_ordinaria_en_bandeja_sin_asumir, firma_desplazada_renovacion_tras_toma, asuncion_invalida_por_no_designada, senuelos_en_bandeja | demanda_tomada_en_reintento |
| M10 | demanda_tomada_en_emision, bandeja_vacia | demanda_tomada_en_emision, bandeja_vacia |
| M11 | demanda_tomada_en_reintento, autopago_en_bandeja, senuelos_en_bandeja | demanda_perdida, demanda_con_desviacion_en_reintento, autopago_en_bandeja |

**Nota declarada sobre el paréntesis de §3.4:** el prerregistro describe el libro B como «presentación: gemela del reintento y firma desplazada», pero en el registro de SN-9 esas dos clases las ejercita el libro de la **sombra** (la gemela ordinaria C_TWIN y la demanda renovada tras la toma en reintento), mientras que las clases propias del libro de **presentación** son los desenlaces de la demanda con el registro de presentación efectiva (tomada en emisión, tomada en reintento, con desviación en el reintento, perdida). Los patrones congelados en esta tabla siguen a **los libros medidos de SN-9**, que es el ancla normativa del propio §3.4 («generados por el mismo generador de SN-9, con las mismas clases de trampa» y equivalencia «frente a los libros de SN-9»). La nota queda asentada para la revisión de Eve: si su lectura del paréntesis fuera otra, es un delta de diseño y se declara antes de P1b; los patrones medidos no se han alterado para ajustarlos al paréntesis.

## 8. Entropía, derivaciones y secreto (§4, delta R1)

- **Fuente:** red pública de aleatoriedad **drand** (League of Entropy, red principal). **Cadena fijada por su huella:** `8990e7a9aaed2ffed73dbd7092123d6f289930540d7651336225dc172e51b2ce` (baliza «default», período 30 s, génesis 1595431050), verificada contra el listado público de cadenas y su documento de información el 2027-01-01; el documento de información viaja en este paquete (`drand-cadena-info.json`).
- **Regla de la ronda:** la primera ronda de esa cadena cuyo instante programado sea ≥ T0, con **T0 = instante de entrega de P1a a Eve + 24 horas**. La entrega queda evidenciada en la conversación de Eve; T0 y la ronda resultante se asentarán en P1b. Instante programado de la ronda n: génesis + n × 30 s.
- **E** = el valor `randomness` de esa ronda (cadena hexadecimal de 64 caracteres tal como la publica drand), verificado contra la clave pública de la cadena fijada.
- **Derivaciones separadas, con codificación fijada aquí** (concatenación de los bytes UTF-8 de cada literal, en este orden; el resultado se expresa en hexadecimal):
  - `semilla_orden = SHA-256("SN10-ORDEN" ‖ E)`
  - `semilla_libros = SHA-256("SN10-LIBROS" ‖ E)`
  - `semilla_corrida = SHA-256("SN10-CORRIDA" ‖ E ‖ S)`; su compromiso público es `SHA-256(semilla_corrida)` (sobre los bytes UTF-8 de su forma hexadecimal), publicable en P1b en cuanto E sea pública.
  - Instancia (X, k) de libro, X ∈ {A, B}, k = 0, 1, 2, …: `digest = SHA-256(semilla_libros ‖ X ‖ str(k))`; la semilla maestra de la instancia es `int(digest[0:8], 16)` — la conversión de la familia (la del canario de SN-9) —.
  - Orden de la escalera (§3.3): dentro de cada dominio, por `SHA-256(semilla_orden ‖ "modelo" ‖ id_canónico)` ascendente; los dominios, por `SHA-256(semilla_orden ‖ "dominio" ‖ id_dominio)` ascendente; construcción por rondas; primeros 20.
- **Secreto S:** generado en el PC del fundador el 2027-01-01 02:02:03 +01:00 (32 bytes de `secrets`, en hexadecimal de 64 caracteres); **S vive solo en el PC** (`cepa-senal-nueva-10/S-secreto-sn10.txt`) y no viaja en este paquete ni en ningún otro. **Compromiso publicado aquí, antes de que E exista: `SHA-256(S) = c9d20e69e7eac08a247ec89089fdbf8b49f68de6ae57c594935aeaad7f72a540`** (sobre los bytes UTF-8 de la forma hexadecimal de S). S se revelará solo en el momento heredado del revelado, tras el probe; entonces Eve recomputará la semilla de la corrida desde E y S contra el compromiso público de la semilla.
- **Fallo de la fuente:** el heredado de §4 — espera con comprobaciones asentadas cada 6 horas hasta 72 horas desde el instante programado de la ronda; nunca sustituto privado ni repetición; agotada la espera, cierre NO_EVALUADA por puerta de panel con la causa asentada «entropía externa no disponible».
- La semilla sellada de SN-9 quedó muerta con su instrumento y no se reusa para nada.

## 9. Qué sigue

Entrega de este paquete a Eve por el chat principal → su revisión → llegada de T0 → **P1b** (E y sus derivados: escalera construida, libros nuevos generados y aceptados por los predicados de §3.4 con las descartadas publicadas, aparato verificado contra la suite de regresión, humo opcional con sus consecuencias prefijadas) con manifiesto y raíz propios y su revisión expresa → **P2** (cualificación) → paquete de preparación a la confirmación expresa de Eve → probe, revelado, corrida y juicio por la secuencia heredada.

**Gasto de esta fase: 0 $** (ninguna llamada de pago; solo lecturas públicas del catálogo y de drand, y trabajo local y en el PC).
