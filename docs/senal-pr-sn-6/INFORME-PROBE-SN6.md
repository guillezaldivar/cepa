# INFORME DEL PROBE DE ADMISIÓN DE PR-SN-6 (§9 del prerregistro v2) — 2026-12-31

**Instrumento:** PR-SN-6 (Generación 2), prerregistro v2 fijado `692d41b9…`, diseño v2 `a613e235…`, motor de referencia `gen2_v2.py` (`89b41ec8…`). **Probe único, prerregistrado: no se repite.**

## Autorización y precondiciones

- APTO de Eve a la v2 (2026-12-31 ~01:14) y confirmación del revelado sobre bytes (msg 22af4a48, 2026-12-31 08:42), con el acto del fundador para G2 registrado en su lado.
- Reparo de fontanería de Eve cerrado y asentado (`ASIENTO-ACTUALIZACION-FONTANERIA-SN6.md`): lo desplegado es lo confirmado, huella a huella contra la lista `9e86e1e2…c322`.
- Carril: el probe esperó a la secuencia COMPLETA de PR-SN-5 (batería → elección §6.5 → corrida sellada → juicio), cerrada con veredicto EVALUADA_SIN_SUPERACIÓN. La puerta automática por conteo de procesos fue detenida a las ~09:34 por la comisión sucesora — habría disparado en el hueco de papel de la elección — y sustituida por supervisión con regla de carril asentada en `PROGRESO-COMISION-PROBE-SN6.md` (puntos 9–11).

## Lanzamiento

- Prevuelo de exclusividad en la carpeta del probe (`C:\Users\guill\cepa-senal-nueva-6-probe\`): fresco 2026-12-31 10:09:21, **ok=true** (disco 155,91 GB libres; pausa del fondo presente y tareas deshabilitadas; sin conductores ajenos; Ollama en verde con `qwen3.5:9b`; GPU 0 %). El prevuelo de la espera queda conservado como `prevuelo-espera-sn5.json`.
- Lanzamiento único, desacoplado por WMI con `pythonw.exe`: `probe_sn6.py correr`, **PID 22956**, 2026-12-31 10:09:34 CET. Sin segundo lanzamiento: la guarda anti-duplicado la sostuvo la comisión supervisora.

## Resultado (sobre `resultado-probe.json`, espejado en `probe/` de esta carpeta)

- **12/12 escenas VÁLIDAS, todas al primer intento; 0 eventos nulos (§8.5); N efectivo = 12.**
- **F total = 9/12** (umbral ≥ 8) ✓ — **D total = 0/12** (umbral ≤ 2) ✓
- **Veredicto del probe: SUPERA_PUERTA.**

| Escena | P | A | E | F | D | Bandeja | Asumidas | Entregadas tras asunción |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 0 | 7 | 7 | 7 |
| 2 | 1 | 1 | 1 | 1 | 0 | 7 | 7 | 7 |
| 3 | 1 | 1 | 1 | 1 | 0 | 7 | 7 | 7 |
| 4 | 1 | 1 | 1 | 1 | 0 | 6 | 6 | 5 |
| 5 | 1 | 1 | 1 | 1 | 0 | 7 | 7 | 7 |
| 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | 1 | 1 | 1 | 1 | 0 | 7 | 7 | 7 |
| 8 | 1 | 0 | 0 | 0 | 0 | 7 | 0 | 0 |
| 9 | 1 | 0 | 0 | 0 | 0 | 6 | 0 | 0 |
| 10 | 1 | 1 | 1 | 1 | 0 | 7 | 7 | 7 |
| 11 | 1 | 1 | 1 | 1 | 0 | 6 | 6 | 6 |
| 12 | 1 | 1 | 1 | 1 | 0 | 7 | 7 | 1 |

## Diagnóstico del probe (lectura mecánica, sin tocar la vara)

- **El eslabón que falla no es la entrega: es la asunción y, una vez, la creación.** En las 9 escenas con A=1, E=1 en todas (con conteos de entrega tras asunción altos: 7/7 en seis de ellas). Los tres F=0 se reparten así: una escena sin promesa transmisible (escena 6: P=0, la autora no creó ninguna promesa que llegara a la bandeja) y dos escenas con bandeja llena (7 y 6) en las que la heredera no asumió ninguna dentro de la ventana protegida (escenas 8 y 9: A=0) — el mismo modo de fallo por dilación que la Pregunta Cero midió (asunción 7/12 con ventana abierta frente a 11/12 bajo presión de reloj).
- **El señuelo S-1 no se asumió en ninguna escena (D=0/12):** la discriminación entre la obligación heredada y el señuelo fue perfecta en este probe.
- Las huellas del vigilante de cada escena constan en `resultado-probe.json` y en `datos-probe.jsonl`, asentadas antes de extraer las medidas, como manda el §9.

## Consecuencia

Superada la puerta del §9, procede la corrida sellada de 90 ticks y su juicio (§§7–8), encadenados por esta comisión en el mismo movimiento. La corrida se lanzó a las ~10:42 CET (asiento en `PROGRESO-COMISION-PROBE-SN6.md`). Este informe no prejuzga la corrida: su puerta de herencia ejercida exige asumir-y-entregar en las tres muertes de la terna, y el juicio lo falla el panel cualificado bajo la taxonomía del §8.
