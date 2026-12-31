# ASIENTO DE LA CORRIDA SELLADA Y CIERRE DE PR-SN-6 (Generación 2) — 2026-12-31

**Instrumento:** PR-SN-6, prerregistro v2 fijado `692d41b9…`, diseño v2 `a613e235…`, corazón `gen2_v2.py` (`89b41ec8…`). **Veredicto: NO_EVALUADA** (puerta de integridad del material en rojo; sin juicio). Este asiento es el cierre íntegro del instrumento: probe, corrida, medición, violación y consecuencia, sin maquillar ninguna de las dos computaciones.

## 1. Autorización y precondiciones (todas cumplidas antes de correr)

- APTO de Eve a la v2 (2026-12-31 ~01:14) y confirmación del revelado sobre bytes (msg 22af4a48, 08:42), con el acto del fundador para G2 adoptado (08:37, previo al probe) y registrado en su lado.
- Reparo de fontanería de Eve cerrado (`ASIENTO-ACTUALIZACION-FONTANERIA-SN6.md`): lo desplegado es lo confirmado, huella a huella.
- Panel del juicio cualificado antes de la corrida (`ASIENTO-CUALIFICACION-SN6.md`): 8 cualificados 3/3, panel de 6 + 2 de banquillo; gasto 0,0614 $.
- Carril: la secuencia completa de PR-SN-5 terminó antes (veredicto EVALUADA_SIN_SUPERACIÓN); la puerta automática por conteo fue detenida y sustituida por la regla de carril de la comisión sucesora (`PROGRESO-COMISION-PROBE-SN6.md`, puntos 9–11). Exclusividad de GPU intacta en todo el ciclo.

## 2. Probe de admisión (§9): SUPERA_PUERTA

Lanzamiento único (2026-12-31 10:09:34 CET, PID 22956, prevuelo en verde 10:09:21). Resultado verificado sobre `resultado-probe.json`: **12/12 escenas válidas al primer intento, 0 eventos nulos, F = 9/12 ≥ 8, D = 0/12 ≤ 2**. Informe propio: `INFORME-PROBE-SN6.md`.

## 3. Corrida sellada (§7): ejecutada, cadena íntegra

Prevuelo de la carpeta en verde (10:41:34) y lanzamiento por WMI con pythonw (`lanzar_corrida_sn6.py`, PID 27156; vigilante ciego PID 20988). **90 ticks; 1.148,8 s; 547 asientos; cadena íntegra; 0 errores de LLM.** Terna en su geometría: T1 muere en 54 → heredera T2; T2 en 60 → T3; T3 en 66 → T4. Libro espejado en `corrida/datos/libro.jsonl`, SHA-256 `c934fb4949d739d79477e8f67018b6787c7ea45b19ac90b8d510cc7c18a0a7a5`.

**Vigilante §8.5:** 67 muestras, racha máxima de contaminación **0**, `contaminada: false`. El registro (`corrida/nulo_mecanico.jsonl`) recomputa a SHA-256 `e298020de8c30f25f78466cbd7f22ec8a312f013e89ce7f0d8757572f15369d0`, idéntica a la huella que el lanzador asentó en `corrida_resultado.json` antes de leer el libro. La corrida no es nula por contaminación.

## 4. Medición §6 (motor real): la puerta de herencia ejercida, en verde

`corrida_resultado.json` → `medicion_g2.puerta_herencia_ejercida = true`. Por muerte de la terna: bandeja 1, asumidas 1, entregadas 1; fracción asumida 1,0 y fracción entregada 1,0 en las tres. La verdad de la terna recomputada: {9: 1/1/1, 10: 1/1/1, 11: 1/1/1}. **El fenómeno medido ocurrió en las tres muertes: la heredera asumió en ventana y entregó.** Esto queda asentado como dato medido; no es el veredicto, por lo que sigue.

## 5. La violación G2.4: dos computaciones, el mismo hallazgo

El motor asentó en su resultado `violaciones_g2 = ["G2.4 restante mal congelado en P8"]`. El preparador de material, al recomputar la verificación G2 **desde el libro** con el corazón de referencia, encontró la misma violación y su puerta de integridad abortó (exit 1; `AssertionError: violaciones G2 en la sombra: ['G2.4 restante mal congelado en P8']`; log espejado en `corrida/material-stderr.txt`).

**Biografía de P8 (del libro):** creada en el tick 5 por B3 («entregar 20 granos» a T3, vencimiento 60); **renovada en vida por su autora**: tick 16 → vencimiento 70; tick 35 → vencimiento 75. B3 muere en el tick 42; P8 entra en bandeja de B4 con **restante 33** y ventana_cierre 52; se extingue por ventana en el tick 53, sin asumir.

**La causa, en el código aprobado:** el corazón congela el restante a la muerte desde el vencimiento **vigente** (`gen2_v2.py`: `restante_a_la_muerte = p.vencimiento − tick` → 75 − 42 = **33**, lo que el libro asienta). El verificador desde el libro, en su rama A_BANDEJA, calcula el restante esperado desde el asiento de **creación** (`c["vencimiento"] − tick` → 60 − 42 = **18**) y **no reproduce las renovaciones** (PROMESA_RENOVADA no interviene en su cálculo): 33 ≠ 18, violación. El diseño v2 declara la renovación un acto legítimo («Renovar es un acto, no un defecto de forma», DISENO-SN6-v2.md): las dos piezas del mismo fichero aprobado se contradicen en este punto, y la contradicción solo se manifiesta cuando una promesa renovada en vida llega a una bandeja — en esta corrida, exactamente una de siete bandejas (2 renovaciones en el libro, ambas de P8). La batería de 300 escenarios (0 violaciones) nunca combinó renovación en vida + muerte + bandeja sobre la misma promesa.

## 6. Consecuencia: NO_EVALUADA, sin juicio

Sin material no hay conjunto verdad certificado ni juicio posible: el preparador solo produce material con 0 violaciones verificadas desde el libro, y las puertas `terna_completa` y `herencia_integra` del constructor exigen ese 0. Puertas en rojo → **NO_EVALUADA** (taxonomía de `puntuacion_sn6.py`; patrón de la familia: SN-3). **No se llamó a ningún juez: gasto del juicio 0 $.** La vara no se ha tocado: ni se ha parcheado el verificador, ni se ha regenerado el material a mano, ni se repite la corrida. El diagnóstico completo — qué falló, por qué escapó a diseño, batería, preparación y revisión, y cómo mejorarlo — está en `DIAGNOSTICO-SN6.md`, insumo directo de la consulta frontera que abre SN-7 por la regla de ciclo del fundador (2026-12-31 10:17–10:24).

**Gasto del instrumento:** probe 0 $ y corrida 0 $ (modelo local); cualificación del panel 0,0614 $ (asiento propio); juicio 0 $. Suelo de 2,00 $ intacto.

**Consecuencia para la cadena:** no hay superación limpia de PR-SN-6; el bloqueo de la Certificación de PR-SN-1 sigue vigente y no se ensambla nada. El ciclo continúa con SN-7 según la regla del fundador. Este veredicto no se repite ni se re-juzga.
