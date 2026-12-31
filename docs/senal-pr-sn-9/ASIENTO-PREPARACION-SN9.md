# Asiento de preparación de PR-SN-9 — 2026-12-31 / 2027-01-01

**Instrumento:** PR-SN-9, Familia SN-9-A «Persistente» (demanda a muerte−5 con reintento a muerte−4 solo si no se tomó, causa de la no-toma asentada en el libro; regla determinista prerregistrada: objeto en las tres muertes ⇔ u_T2 ≥ 6 ∧ u_T3 ≥ 6; cobertura del arnés persistente 36/64).
**Base:** APTO de diseño de Eve sobre la raíz `2793627e0898a282b6c06bb4a742d6c7f656df9e2887b6e584b8fa5d3ce7ffe4` (delta R1–R5 cerrado). Las piezas cubiertas por el APTO viajan byte a byte (gen2_sn9 55152462…, verificar_sn9 8e79b1aa…, verificar_sn9_segundo 75002aae…, demanda_sn9 63cabdd5…, bateria_sn9 a00e9483…); el prevuelo en el PC verificó esas huellas antes de correr nada.

## Qué se construyó

- **Motor real** (`motor_corrida_sn9.py`): el corazón de SN-8 con la demanda de dos ticks de SN-9 — al cierre de cada tick, tras el lote de muerte, asienta `demanda_no_tomada` con la causa recomputada por `demanda_sn9.causa_no_toma` y deja la demanda pendiente para el reintento; bloque de reintento en el prompt del tick siguiente; la política plantilla toma la demanda viva (emisión o pendiente). Textos de demanda byte a byte desde `demanda_sn9` (emisión y reintento).
- **Registro auditable de presentación efectiva** (pieza nueva, `registro_presentacion_sn9.py`): el motor asienta una entrada por turno LLM (clase de bloque, demanda, huellas de bloque, prompt y turno); el contraste recomputa las presentaciones debidas contra calendario y libro y produce `presentacion_ok`, recogido por las puertas y exigido por el puntuador (efecto prefijado de R3: discrepancia ⇒ NO_EVALUADA por puerta de protocolo). `medir_sn9` publica además el desenlace y la atribución de cada demanda como diagnóstico sin efecto de puerta.
- El resto del aparato sigue el patrón de SN-8: vigilante, preparador, lector de referencia, puntuador, lanzadores (probe, corrida, jueces), prompt del juez, geometría y brazos exactos, tubería completa.

## Verificación (todo en verde salvo lo declarado en la cualificación)

- **Sombra adversaria oficial (PC):** 289 asientos, cadena íntegra, verificador estricto 0, exposición ∅. M09 bandeja 8 / objeto 4 (demanda tomada en reintento en el 50, renovada 61→64 en el 52, asumida por T2 en el 56, entregada en el 57; la gemela ordinaria del mismo tick queda sin asumir). M10 bandeja ∅ / objeto ∅ (demanda tomada en emisión en el 55 y liquidada en vida en el 60: la columna u = 5 de la difunta). M11 bandeja 4 / objeto 1 (demanda tomada en reintento en el 62 NO asumida; la gemela ordinaria del 53 es la asumida y entregada). Lector 3/3.
- **Canario de presentación (nuevo, determinista):** los cuatro casos en verde (emisión, reintento, con desviación — vencimiento 74 frente a 73 —, perdida), contraste del registro a ∅, lector 3/3, 538 asientos. Su libro es además el segundo set congelado de la cualificación.
- **Canario real (LLM, semilla pública 818566776):** 616 asientos, cadena íntegra, 0 errores de LLM, verificador 0, exposición ∅, terna 1/1/1, 1/1/1, 2/2/2. Tubería completa sobre su libro en verde, con `presentacion_ok` verdadero y puntuador con panel perfecto SUPERADA.
- Batería del motor real: 14 dirigidos + 300 aleatorios, 0 violaciones, fixture P8. Ilegales del puntuador 13/13. Auditoría de oportunidades: 24 semillas, 0 violaciones. Gemelos: 6 pares idénticos + control negativo. Regresión del preparador sobre SN-5/SN-6 en verde. Batería de diseño con los componentes: 0 violaciones y mutantes detectados.
- **Semilla sellada (única):** compromiso `063c73dbe72ba5df2f4c96e44d2bb04e056de1778bb8f6dcb288baa3ff14d350`; el valor vive solo en el PC.

## Panel: prueba y cualificación sobre el set ampliado

- **Prueba, ronda 1:** deepseek-v3.2 3/3 y mistral-large-2512 3/3 exactos; glm-4.6 no parseable (cadena sin terminar), asentado tal cual. Sin ronda 2 (reservada a mala lectura del formato; dos de tres lo leyeron exacto). Coste 0,03538803 $.
- **Cualificación (la primera partida de esta preparación, por orden de la comisión):** dos sets congelados (sombra + canario de presentación, este último con las trampas del reintento), una llamada por candidato y set, cualificado = 6/6. **Cualificados 7/10:** deepseek-v3.2, mistral-large-2512, command-a, qwen3-235b-a22b-2507, nova-pro-v1, gemma-3-27b-it, gpt-oss-120b. **No cualificados:** llama-4-maverick 5/6, glm-4.6 3/6 (set de la sombra no parseable), llama-4-scout 4/6. Coste 0,130953448 $ (20 llamadas).
- **RESULTADO QUE MANDA: el panel exigible NO se alcanza** — 7 cualificados dan 6 titulares y 1 solo suplente, y la regla prerregistrada exige ≥ 2 suplentes (`panel_exigible_ok = false`). La escalera quedó prerregistrada antes de la primera llamada; no se ha ampliado ni se ha reintentado ninguna llamada para buscar un octavo cualificado. La preparación se cierra con este resultado tal cual, y la decisión sobre la escalera (ampliarla con candidatos nombrados o aceptar el riesgo de un solo suplente) va pedida a Eve en la carta del paquete, como parte de su confirmación.

## Gasto

Total de la preparación: **0,166341478 $** en 23 llamadas a OpenRouter (prueba 0,03538803 $; cualificación 0,130953448 $), por llamada en `resultados/calificacion/gasto-sn9.jsonl` y resumido en `gasto-preparacion.json`. El resto corre en local/Ollama a coste 0 $. Suelo de 2,00 $ intacto en todo momento. Envolvente: prueba ≤ 0,25 $ ✓; cualificación ≤ 0,55 $ ✓; juicio ≤ 3,00 $ y total ≤ 3,80 $ quedan para la fase posterior a la confirmación.

## Incidencias

1. **Constantes de demanda:** los bytes aprobados fijan CANTIDAD_DEMANDA = 30 y HORIZONTE_DEMANDA = 12 (vencimientos de la terna 61/67/73), no 40/+19 como manejaba el plan previo de esta preparación. La primera sombra de staging asentó desenlaces «perdida» porque el guion auxiliar usaba las constantes equivocadas; el motor asentaba bien desde el calendario. Corregido el guion contra el calendario puro y sombra repetida en carpeta fresca: la oficial es la de este asiento.
2. **glm-4.6 no parseable dos veces** (prueba y set de la sombra de la cualificación), sin reintentos: queda fuera del panel por la regla, no por decisión.
3. **Panel exigible no alcanzado** (ver arriba): es el resultado verdadero de la preparación y viaja declarado en la carta a Eve.

## Lo que NO se ha hecho (prohibido en esta comisión)

Ni probe, ni revelado de la semilla, ni corrida sellada, ni génesis. Requieren la confirmación expresa de Eve sobre las huellas de este paquete de preparación.
