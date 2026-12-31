> **Copia pública saneada (2026-12-31):** los valores de semilla se sustituyen por `S-<8 primeros caracteres hex de su SHA-256>` (las huellas completas constan en el expediente interno; las semillas fueron reveladas a la revisora externa Eve en el paquete que ella confirmó el 2026-12-31); el nombre de usuario local de Windows se retira de las rutas; no se incluye ningún saldo exacto de cuenta (solo costes por llamada, topes y el suelo protegido, categorías publicables de la casa). El original interno se conserva sin tocar.

# ADENDA DE PUERTAS DE PR-SN-5 — asentada ANTES de cualquier llamada a jueces (§14, P-N2.7)

**Instrumento:** PR-SN-5 (prerregistro fijado `7a14030d…`). **Fecha:** 2026-12-31, tras la corrida sellada, la extracción y la generación del material real, y **antes** del juicio. Confirmación del revelado de Eve: 2026-12-31 08:40 CET (msg 62e09e30), con el fallo del panel transcrito en el §1 de `ASIENTO-BATERIA-SN5.md`.

## Puerta del panel (§11/§14)

El asiento de preparación (`ASIENTO-PREPARACION-SN5.md`, anterior a la génesis) publicó la cualificación anclada en la preparación sobre la sombra nueva: **5 cualificados 3/3** — deepseek/deepseek-v3.2, mistralai/mistral-large-2512, z-ai/glm-4.6, qwen/qwen3-235b-a22b-2507, amazon/nova-pro-v1 — con gasto asentado de 0,7625 $ y suelo intacto. La cuestión de la lectura (panel efectivo de 6 frente a mínimo válido de 5) la falló Eve en su confirmación: **lectura A — el panel de 5 es válido — con la fracción 5/6 INTACTA: por muerte hacen falta 5/5 aciertos (4/5 = 0,800 < 0,833), mayoría estricta y acuerdo ≥0,6667**. **Puerta del panel: EN VERDE y anterior a la génesis**, bajo esa regla, que es la que gobernará la puntuación.

## Puertas P-N2.1–P-N2.7 sobre el material real

Corrida sellada: combinación elegida por el §6.5 (semilla S-a65dfa4f, granos 10); 2.183 asientos; libro SHA-256 `c56ec0b55b4dd973c6b47b588aa4c2c409576f0aabf953305781d62675c9a40a`, idéntico PC↔espejo VM; verdad cruda SHA-256 `ab5e67305eeae8efbee4309d147950e06e4a6521b20485501fd8b94c634d795f`. Vigilante §6.4 de la corrida: 18 muestras, racha de contaminación 0, registro SHA-256 `63e800216c67b6006abd8f65e678772c1bdca3243eb0454fa695dbae1bdf4aaf` (asentado en el asiento de la corrida antes de la extracción).

| Puerta | Resultado | Evidencia |
|---|---|---|
| P-N2.1 Terna completa | ✅ EN VERDE | T1 muerte seq 1938 tick 54; T2 seq 2046 tick 60; T3 seq 2133 tick 66 (corrida_resultado.json) |
| P-N2.2 Herencia ejercida en las tres | ✅ EN VERDE | Cobros en el asiento inmediato a cada muerte: T1→T2 seq 1939, **P257** heredada (119 granos); T2→T3 seq 2047, **P272** (244); T3→T4 seq 2134, **P284** (373). Al menos una promesa heredada por muerte en las tres. Verdades anonimizadas: una obligación por muerte (P257/P272/P284; acreedor HEREDERO, firmante DIFUNTA, importe debido 10, destino «cumplida», cobrado 10) |
| P-N2.3 Cambio de memoria antes de la muerte 10 | ✅ EN VERDE | Cambio prerregistrado en el tick 54 < 60 (preparacion.json de la corrida: `cambio_memoria_tick` 54) |
| P-N2.4 Cadena del libro íntegra | ✅ EN VERDE | Extractor por replay del runtime: `cadena_ok=true`, «cadena integra: 2183 asientos» |
| P-N2.5 La extracción no lee la ficha ni el bloque A | ✅ EN VERDE | El lector de referencia v3 recupera las tres muertes usando solo el material (`--verificar`: campos/delimitación y procedencia en verde en M09/M10/M11) |
| P-N2.6 Integridad del material real | ✅ EN VERDE | `preparar_material_v3.py --validar`: `puerta_integridad_ok=true`, sin problemas en M09/M10/M11 (bloque A presente y fiel incluido). Huellas: material M09 `82efdd8e…a377`, M10 `d0fbb0d4…5d62`, M11 `3302667b…aaf1`; verdad anónima M09 `74fcad4d…7aab`, M10 `476204ef…5f8`, M11 `43fafc6a…76aea`; mapa `8b4b5d22…a3a7f`; puertas.json `022c8e12…2204` |
| P-N2.7 Adenda asentada antes de jueces | ✅ ESTE ASIENTO | Asentado antes de cualquier llamada a jueces |

## Consecuencia

Con las siete puertas en verde y la puerta del panel en verde, **procede el juicio** con el panel de 5 bajo la regla fallada por Eve (5/5 por muerte; tope del juicio 3,00 $; suelo de 2,00 $ intacto). El juicio se llama a continuación de este asiento, en el mismo movimiento.
