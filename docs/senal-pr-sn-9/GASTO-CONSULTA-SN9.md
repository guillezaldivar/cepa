# GASTO — CONSULTA FRONTERA TOTAL ACUMULADA DE APERTURA DE PR-SN-9 (versión sin saldos)

**Vía:** OpenRouter, ejecutado desde el PC del fundador
(`consultar_sn9.py`, adaptado del lanzador de la consulta M10 de
SN-8: la clave se localizó y se usó solo en el PC; nunca salió de
él ni aparece en ningún fichero). Sin uso de GPU.
**Suelo protegido de 2,00 $: intacto** (guarda formal por llamada
en el lanzador: estimación conservadora antes de cada llamada;
ninguna llamada fue omitida por la guarda).

**Panel — el mismo de la consulta M10 de SN-8:**
`anthropic/claude-opus-5.6`, `openai/gpt-6.3-astra`,
`google/gemini-4-argon`, `x-ai/grok-4.7`.

**Pregunta:** la misma para los cuatro (`PROMPT-CONSULTA-SN9.md`,
23.887 bytes, SHA-256
`7d4e498bde4846e5d8c0e0fa10f3690c6988525e7330ed70fc2b0feefb6f87b9`):
la consulta total acumulada que abre el ciclo de PR-SN-9, con el
marco del fundador abriendo el prompt y el expediente completo de
SN-5 a SN-8. Sin memoria entre llamadas, temperatura 0, máx.
16.000 tokens de salida por llamada (ver incidencia 1) y hasta 2
continuaciones por truncamiento por modelo. Lanzamientos
individuales desacoplados por WMI (pythonw), secuenciales, sin
redirección — la vía probada de la casa.

| Modelo | Coste exacto | Llamadas | Estado de la respuesta |
|---|---|---|---|
| `anthropic/claude-opus-5.6` | **0,610272 $** | 2 (1 continuación; costura en el carácter 2.786) | Íntegra, `finish_reason=stop` en la segunda (10.585 bytes) |
| `openai/gpt-6.3-astra` (generación canónica) | **0,903942 $** | 2 (1 continuación; costura en el carácter 61.603) | Íntegra, `finish_reason=stop` en la segunda (67.027 caracteres) |
| `openai/gpt-6.3-astra` (segunda generación, incidencia 2) | **0,606358 $** | 1 | Íntegra, `finish_reason=stop` (60.280 caracteres); conservada como `respuesta-openai-gpt-6.3-astra-SEGUNDA.md` |
| `google/gemini-4-argon` | **0,186824 $** | 1 | Íntegra, `finish_reason=stop`, sin costuras (25.143 caracteres) |
| `x-ai/grok-4.7` | **0,230560 $** | 1 | Íntegra, `finish_reason=stop`, sin costuras (22.745 caracteres) |
| `anthropic/claude-opus-5.6` (intento fallido, incidencia 1) | **0,603184 $** | 3 (inicial + 2 continuaciones) | Sin contenido: 0 caracteres, `finish_reason=length` en las tres |

**Total de la consulta: 3,141140 $**, asentado por llamada desde
el `usage.cost` de cada respuesta. Los saldos antes/después quedan
solo en los resúmenes internos
(`resumen-consulta-sn9-*-INTERNO.json`), que permanecen en el PC y
no viajan en ningún paquete ni se copiaron a esta carpeta.

## Incidencias de lanzamiento (asentadas, sin efectos sobre las respuestas)

1. **Tope de salida subido de 8.000 a 16.000 tokens.** El primer
   intento de Opus, con el tope heredado de la consulta M10
   (8.000), devolvió contenido vacío con `finish_reason=length`
   en la llamada inicial y en las dos continuaciones: todo el
   presupuesto consumido en razonamiento, 0 caracteres emitidos
   (coste 0,603184 $, asentado arriba). Se fijó 16.000 para todo
   el panel y se relanzó; el protocolo de continuaciones no
   cambió. El cambio consta en la cabecera del lanzador.
2. **GPT generó dos veces.** El primer lanzamiento de GPT no
   apareció en las comprobaciones de proceso de la comisión y se
   relanzó creyéndolo caído; en realidad ambos procesos corrieron
   y cada uno escribió su respuesta y su resumen en el PC. Se
   conservan las dos generaciones íntegras: la canónica para la
   disposición es la primera en completar (67.027 caracteres; la
   que la comisión leyó y sobre la que verificó el arnés), y la
   segunda (60.280 caracteres) queda como
   `respuesta-openai-gpt-6.3-astra-SEGUNDA.md`. Las dos convergen
   en el diagnóstico y difieren en la forma de su propuesta
   favorita; la disposición lo declara. Coste conjunto de GPT:
   1,510300 $.
