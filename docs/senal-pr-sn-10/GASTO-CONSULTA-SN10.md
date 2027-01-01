# GASTO DE LA CONSULTA FRONTERA DE PR-SN-10

**Fecha:** 2026-12-31 / 2027-01-01 (CET).
**Vía:** OpenRouter desde el PC del fundador (`guillescar`), lanzador `consultar_sn10.py`, modelos lanzados uno a uno y verificados entre lanzamiento y lanzamiento (ningún relanzamiento sobre un proceso vivo). Clave localizada y usada solo en el PC. Este documento asienta **solo costes por llamada**; los saldos no salen del PC y no figuran en ningún fichero de este expediente.
**Prompt único:** `PROMPT-CONSULTA-SN10.md`, 17.004 B, SHA-256 `54db944db6e761967f8deed5c91dc77216da493ec9ad690247a0086ca4ea90aa` (huella recomputada idéntica en el PC antes del primer lanzamiento). Temperatura 0, `max_tokens` 16000, guarda formal del suelo por llamada activa en las cuatro llamadas.
**Suelo de 2,00 $: intacto** (la guarda del lanzador lo verificó antes de cada llamada; ninguna llamada se lanzó sin esa comprobación).

## Coste por llamada (campo `usage.cost` de cada respuesta)

| # | Modelo | Llamadas | Coste por llamada (USD) | finish_reason | Caracteres de respuesta | Respuesta (SHA-256) |
|---|---|---|---|---|---|---|
| 0 | anthropic/claude-opus-5.6 | 1 | 0,305788 | stop | 11.812 | `de366005411e1b62283900dfab841da256c46e780da49f69bd43e7aaac58ed50` |
| 1 | openai/gpt-6.3-astra | 1 | 0,661154 | stop | 62.032 | `dace0a29676926d9b1f417888915ed134477cfdacdf4d566bb1f165b57efcdf2` |
| 2 | google/gemini-4-argon | 1 | 0,133140 | stop | 21.551 | `f634158c94309338f4da4989f9f2d16eb84c9bff8ff47c57aede8af39436a614` |
| 3 | x-ai/grok-4.7 | 1 | 0,116192 | stop | 18.211 | `1a34c68da8af2550bc89cd5eee7481d8909fbb781ee7ac2c51113bdb6250dc04` |

## Total

**4 llamadas, 4 respuestas completas, 0 continuaciones por truncamiento, 0 errores, 0 relanzamientos.**
**Gasto total de la consulta: 1,216274 $** (0,305788 + 0,661154 + 0,133140 + 0,116192).

Las cuatro respuestas se copiaron de vuelta al expediente (`consulta-frontera/respuestas/`) y sus huellas se recomputaron en el PC y en la VM: coinciden byte a byte en los cuatro casos.
