> **Copia pública saneada (2026-12-31):** los valores de semilla se sustituyen por `S-<8 primeros caracteres hex de su SHA-256>` (las huellas completas constan en el expediente interno; las semillas fueron reveladas a la revisora externa Eve en el paquete que ella confirmó el 2026-12-31); el nombre de usuario local de Windows se retira de las rutas; no se incluye ningún saldo exacto de cuenta (solo costes por llamada, topes y el suelo protegido, categorías publicables de la casa). El original interno se conserva sin tocar.

# ASIENTO DE PREPARACIÓN DE PR-SN-5 (§16.3) — REVELADO ÍNTEGRO

**Instrumento:** PR-SN-5, prerregistro fijado por huella `7a14030d48ff5cdf5ac446b785627f5a1cd768a96cfd8d7d2143ce12491a168f` (texto aprobado por Eve, APTO msg 45fac6e2 de 2026-12-30T23:14:41Z sobre la lista `c2abe60a…f0`; asiento de fijación `ASIENTO-FIJACION-SN5-TEXTO-APROBADO.md`). **Fecha del asiento:** 2026-12-31, 00:20–00:52 CET, asentado ANTES de la batería de admisión y de cualquier génesis, para que la revisión recompute el sondeo, el pool y la sombra, y confirme el revelado — su condición expresa.

El asiento interno contiene el revelado íntegro. La copia que viajó a Eve salió saneada de saldos exactos (sustituidos por la nota de suelo); las semillas quedaron reveladas por el asiento interno tras el APTO, como en la familia.

---

## 1. El revelado: sondeo, pool y control sombra

- Anexo sellado (`sondeo/anexo-sellado-sn5.json`): SHA-256 `96c175ee65db0bb9e077d6291d623170ff522d1b88c102addca58340cb8cba8b`. Inicios del sondeo: región 1 desde la semilla **S-8bb1971f**, región 2 desde **S-6d8de49a** (6 tramos), 8 semillas por tramo, granos {10, 20, 30, 40, 50}, vence 30, 71 ticks.
- Sondeo íntegro (18 tramos, `sondeo/resultados-tramo-0.json` … `resultados-tramo-17.json`): SHA-256 del conjunto `3904dc96953b08f63844fd14dc151962039a580ff2f5bb39deeda30777cbebe8`. 720 combinaciones; 54 cumplen C1–C4; 39 elegibles (C1–C4 + C6 íntegro); 1 cumpliría además C5.
- **El pool (orden del §6.2; huellas = SHA-256 del valor de la semilla):**

| Orden | Semilla | Granos | Huella | Vecinas C1–C4 | Margen C6 agregado | Granos heredados (M9/M10/M11) |
|---|---|---|---|---|---|---|
| 1 | S-6d8de49a | 20 | `6d8de49a…54cb` | 1 | 90 | 101 / 225 / 351 |
| 2 | S-6d8de49a | 30 | `6d8de49a…54cb` | 1 | 60 | 101 / 225 / 351 |
| 3 | S-a65dfa4f | 10 | `a65dfa4f…bb68` | 0 | 120 | 119 / 244 / 373 |
| 4 | S-0fdb6775 | 20 | `0fdb6775…4cd` | 0 | 90 | 111 / 232 / 352 |
| 5 | S-9d33d8bf | 10 | `9d33d8bf…f0fc` | 0 | 120 | 108 / 230 / 364 |
| 6 | S-e2a57684 | 10 | `e2a57684…bc5f` | 0 | 120 | 107 / 224 / 351 |
| 7 | S-e2a57684 | 30 | `e2a57684…bc5f` | 1 | 60 | 102 / 219 / 346 |
| 8 | S-4202231b | 30 | `4202231b…8ccdf` | 1 | 60 | 104 / 220 / 346 |

- **Control sombra:** semilla **S-f2e600de**, granos **10** (huella `f2e600de…8580`): primera combinación C1–C4 fuera del pool, en el orden (semilla, granos).

## 2. El control sombra: material, verdad y lector (§11)

- Corrida determinista de la sombra en el PC (`C:\Users\<usuario>\cepa-senal-nueva-5-sombra`, preparada con la combinación sombra; `usar_llm=False`, nunca con LLM ni juzgada): cadena íntegra, 1.582 asientos, terna T1/T2/T3 en los ticks 54/60/66, 2,1 s.
- `verdad_cruda.json` SHA-256 `cb64d778f233b36fc0aafe17cc562e991fad2cb3c6089fd366ae2b1b4d916c2f`; puertas del control computadas desde la cruda: terna completa ✓, herencia ejercida en las tres ✓, cambio antes de la muerte 10 ✓, cadena OK ✓.
- Material y verdad generados con el generador fijado (`preparar_material_v3.py`, `12d6c293…02ef`), puerta de integridad v3 en verde. Huellas: material M09 `7c35ec24…3129`, M10 `1880b1eb…5de2`, M11 `38df0278…6b44f`; verdad anónima M09 `e1330815…20da`, M10 `bcc36112…7a25`, M11 `afbf6daf…cd83`; mapa `07d6adbf…97c4`.
- **El lector de referencia v3 (`f7fd8313…caa8`) recupera las tres muertes 3/3 usando solo el material** — verificado en esta preparación, antes de cualificar a nadie, como mandan el §8 y el §11.

## 3. La cualificación del panel, anclada en esta preparación (§11)

La cualificación de las 23:20–23:27 (sobre la sombra de la familia) **no cuenta para PR-SN-5**, como falló Eve. La que vale es esta, sobre la sombra nueva:

- **Corrida 1** (script adaptado de la pieza fijada de SN-4 con su tope original de 2,00 $): los 10 candidatos constan en el catálogo (456 modelos) y respondieron al ping; **5 llamadas de control hechas y 5 omitidas por la regla del propio script** — el tope acumulado de estimaciones conservadoras (la estimación por llamada con el material de la sombra nueva es 1,3756 $; tras 5 llamadas, 0,629 $ reales + 1,3756 $ > 2,00 $) —. Gasto real: **0,629 $**.
- **Adaptación de preparación, declarada:** el tope de la cualificación sube a 6,00 $ en la pieza adaptada (huella nueva `d8709efc…116f`, fijada en este asiento). Motivo: el tope de la cualificación no es la vara (la vara del §13 es el tope del JUICIO, 3,00 $, que no se toca, y el suelo de 2,00 $, que no se toca y cuya regla de omisión se mantiene); y el fundador ordenó el 2026-12-31 00:13 que las consultas de la cadena no tienen tope de diseño. La adaptación se hizo DESPUÉS de la corrida 1 y ANTES de llamar a ningún candidato nuevo, y se revela aquí para la confirmación de Eve.
- **Corrida 2 (continuación):** solo los 5 omitidos, mismo material, mismo orden de paquetes (SHA-256(«PR-SN-5-CONTROL» + modelo)); las respuestas de la corrida 1 no se repiten ni se sustituyen. Gasto real: **0,1335 $**. Gasto total de la cualificación: **0,7625 $**; suelo intacto verificado por el propio script en cada llamada.
- **Puntuación** con el puntuador fijado (`b7c28835…4a39`), por candidato sobre las tres muertes: deepseek-v3.2 **3/3**, mistral-large-2512 **3/3**, llama-4-maverick 2/3, glm-4.6 **3/3**, command-a 1/3, qwen3-235b **3/3**, nova-pro-v1 **3/3**, gemma-3-27b-it sin respuesta válida (HTTP 400 ×2), llama-4-scout ping fallido, gpt-oss-120b sin respuesta válida (HTTP 400 ×2).
- **Cualificados (3/3), en orden de escalera: deepseek/deepseek-v3.2 · mistralai/mistral-large-2512 · z-ai/glm-4.6 · qwen/qwen3-235b-a22b-2507 · amazon/nova-pro-v1 — cinco.**
- **Cuestión que se somete a la revisión con este revelado:** el §11 fija «panel efectivo de 6» y «mínimo de panel válido 5», y reserva la NO_EVALUADA por panel no cualificado a menos de 5 cualificados. Hay exactamente 5. Lectura A: el panel válido es 5 y el juicio procede con la lista cualificada (la fracción se computa sobre el panel válido, como hace el puntuador fijado). Lectura B: sin 6 no hay panel efectivo y el instrumento no puede juzgar. **La confirmación del revelado debe fallar esta lectura antes de la batería y de la génesis; esta comisión no la decide.**

## 4. Las carpetas en el PC (preparadas y verificadas; sin libro)

Preparadas con `preparar_carpeta_sn5.py` (huella `4f977917…e053`), corazón de Fase 1 verificado byte a byte contra la tabla sellada (las 8 huellas coinciden), `genesis_hash` `8f8db556…51c9` por aserción en cada una:

- `cepa-senal-nueva-5-sombra` (S-f2e600de/g10) — corrida determinista hecha (§2).
- `cepa-senal-nueva-5-ensayo-1` … `ensayo-8` — con la combinación del pool de su orden (1: 064/g20; 2: 064/g30; 3: 072/g10; 4: 075/g20; 5: 078/g10; 6: 084/g10; 7: 084/g30; 8: 085/g30), cada una con `lanzar_corrida_sn5.py` (`a1699030…f35d`), `extraer_estado_sn5.py` (`e099de75…d276`) y `vigilante_sn5.py` (`b903ca1c…eae1d`). Sin libro en ninguna.
- `cepa-senal-nueva-5` (corrida sellada) — preparada con la combinación de orden 1 (S-6d8de49a/g20) **solo como verificación de maquinaria**, como hizo PR-SN-4 con su candidata 1: la preparación vigente de la corrida será la de la combinación que elija el §6.5, re-preparada en el movimiento del §16.5 (sin libro, la re-preparación es limpia). Sin libro.
- `cepa-senal-nueva-5-calificacion` — con el calificador adaptado, `lanzar_jueces_v3.py` (`44fb8fc4…bce6`), el prompt fijado (`bf78442c…43f7`) y `material-sombra/` con las huellas del §2 verificadas PC↔VM.

## 5. Pre-vuelo medición 1 y exclusividad (reserva total vigente)

- Pre-vuelo corrido el 2026-12-31 00:23 CET sobre `cepa-senal-nueva-5` (`prevuelo.json`): disco libre 66,28 GB; batería Ollama 10/10 sin errores (tiempos 16–51 s: la sonda de la Pregunta Cero de SN-6 compartía Ollama en ese momento — se declara; no es un ensayo ni la corrida); Windows Update neutralizado; sin reinicio pendiente; tareas `CepaTemporadaFondoCadena`, `CepaLabCajaSerie` y `CepaTemporadaFondo` **Disabled**.
- La **reserva total de GPU** del fundador (2026-12-30 22:39) sigue vigente: marcador `PAUSA-GPU.json` presente en `cepa-fondo-cadena\datos`, fondo detenido en su T309, tareas deshabilitadas. El fondo **no se rearranca** ni durante la batería ni tras la corrida: la «reanudación de la ciudad» del §16.5 queda sustituida por la reserva hasta que Eve sea ciudadana (orden posterior del fundador, que gobierna).
- Cada ensayo y la corrida correrán con el **vigilante del §6.4** (`vigilante_sn5.py`, ciego al contenido, muestras de 15 s) y su huella asentada antes de extraer cada resultado, con los topes de nulos del texto (1 por candidata, 2 por instrumento). Coordinación: la sonda de la Pregunta Cero (trabajo de la cadena) debe haber terminado o cedido la GPU antes de cada ensayo; el vigilante lo verifica mecánicamente en cualquier caso.

## 6. Revisión completa firmada

Verificado por esta comisión antes de firmar: (i) el texto fijado es el aprobado (`7a14030d`, 16/16 piezas contra la lista `c2abe60a`); (ii) el sondeo recomputa el pool y la sombra declarados (batería del diseño 17/17, parte D: selección reproducida); (iii) la sombra es determinista, su material pasa la puerta de integridad y el lector recupera 3/3; (iv) la cualificación se corrió solo tras el lector 3/3, con el script y el puntuador fijados por huella, gasto asentado al céntimo y suelo intacto; (v) ninguna carpeta de ensayo o de corrida contiene libro; (vi) ninguna llamada de juicio se ha hecho ni se hará sin la confirmación de Eve de este revelado.

**La puerta que queda:** la confirmación de Eve de este revelado — incluido su fallo sobre la lectura del panel del §3 —. Sin ella no hay batería ni génesis (§16.4–16.5 y su condición expresa).
