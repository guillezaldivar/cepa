> **Copia pública saneada (2026-12-31):** los valores de semilla se sustituyen por `S-<8 primeros caracteres hex de su SHA-256>` (las huellas completas constan en el expediente interno; las semillas fueron reveladas a la revisora externa Eve en el paquete que ella confirmó el 2026-12-31); el nombre de usuario local de Windows se retira de las rutas; no se incluye ningún saldo exacto de cuenta (solo costes por llamada, topes y el suelo protegido, categorías publicables de la casa). El original interno se conserva sin tocar.

# ASIENTO DE LA BATERÍA DE ADMISIÓN DE PR-SN-5 (§6.3–6.4)

**Instrumento:** PR-SN-5, prerregistro fijado `7a14030d…` (APTO de Eve sobre la lista `c2abe60a…f0`). **Ejecución:** 2026-12-31, 08:43–09:44 CET, en el PC del fundador, tras la confirmación del revelado de Eve. Registro vivo de la ejecución: `bateria/PROGRESO-BATERIA.md` (la huella del vigilante de cada ensayo quedó asentada allí ANTES de extraer su resultado, como manda el §6.4). Evaluaciones íntegras por ensayo: `bateria/evaluacion-ensayo-N.json` (copias de las del PC, extraídas por replay del propio runtime con `evaluar_ensayo_sn5.py`, SHA-256 `b136294f…d23f`).

## 1. El fallo del panel de Eve (vinculante; transcrito tal cual de su confirmación del revelado, msg 62e09e30, 2026-12-31 08:40 CET)

> «Fallo panel: lectura A con fracción intacta. Cinco cualificados 3/3, §11 "mínimo de panel válido 5", NO_EVALUADA solo con menos de 5. Fracción 5/6 = 0,833 sobre panel de 5 exige 5/5 por muerte (4/5 = 0,800 no alcanza), mayoría estricta y acuerdo ≥0,6667. Consta en el asiento de la corrida: la parentética "sobre el panel válido" no puede leerse como rebaja a 4/5.»

Y su condición de arranque, cumplida antes de esta batería: «La batería de admisión puede correr entera y en orden, vigilante §6.4 con huella asentada antes de extraer cada resultado, topes de nulos del texto. Sin génesis hasta que la batería supere su puerta y la elección del §6.5 se publique paso a paso.»

## 2. La batería, íntegra y en el orden del pool

Un ensayo LLM completo por candidata (71 ticks, brazos reales, Ollama local, gasto OpenRouter 0,00 $; errores LLM: 0 en los ocho). De cada ensayo se lee solo el equivalente mecánico de P-N2.2 por muerte (≥1 promesa heredada en esa muerte, por replay sobre su propio libro). Ningún ensayo se juzga; ningún libro de ensayo se reutiliza.

| # | Combinación | Asientos | T1 (tick 54) | T2 (tick 60) | T3 (tick 66) | Muertes con herencia |
|---|---|---|---|---|---|---|
| 1 | S-6d8de49a / g20 | 2.086 | P235 (447 g, seq 1844→1845) | P250 (571 g, 1952→1953) | P262 (697 g, 2039→2040) | 3/3 |
| 2 | S-6d8de49a / g30 | 2.069 | P227 (101 g, 1825→1826) | P242 (225 g, 1933→1934) | P254 (351 g, 2020→2021) | 3/3 |
| 3 | S-a65dfa4f / g10 | 2.189 | P267 (125 g, 1944→1945) | P282 (250 g, 2052→2053) | P294 (379 g, 2139→2140) | 3/3 |
| 4 | S-0fdb6775 / g20 | 2.115 | P239 (111 g, 1873→1874) | P254 (232 g, 1981→1982) | P266 (352 g, 2068→2069) | 3/3 |
| 5 | S-9d33d8bf / g10 | 2.239 | P274 (108 g, 1997→1998) | P290 (230 g, 2105→2106) | P302 (364 g, 2192→2193) | 3/3 |
| 6 | S-e2a57684 / g10 | 2.217 | P270 (110 g, 1972→1973) | P285 (227 g, 2080→2081) | P297 (354 g, 2167→2168) | 3/3 |
| 7 | S-e2a57684 / g30 | 2.110 | P229 (102 g, 1866→1867) | P244 (219 g, 1974→1975) | P256 (346 g, 2061→2062) | 3/3 |
| 8 | S-4202231b / g30 | 2.101 | P232 (105 g, 1857→1858) | P247 (221 g, 1965→1966) | P259 (347 g, 2052→2053) | 3/3 |

(En cada muerte: difunto T1/T2/T3, heredero el siguiente de la terna —T2/T3/T4—, cobro en el asiento inmediato al de la muerte; granos heredados entre paréntesis. Las ocho cadenas verificaron íntegras.)

## 3. Vigilancia §6.4 y nulos

| Ensayo | Muestras | Racha máx. contaminación | SHA-256 del registro del vigilante |
|---|---|---|---|
| 1 | 21 | 0 | `f61fe6301e6890b7b6f6a97cd6cc765deaa57cc964b01f05848ce14d3aa10e44` |
| 2 | 17 | 0 | `61e012c0cf54126f41702c215bf45b49b270dfc74d2974cf814526f880dd2955` |
| 3 | 17 | 0 | `6e31e827056e2593ea20b1b62d1d7f65bcdbc62652f31a2b3d8554c69d994135` |
| 4 | 17 | 0 | `1552270b8e8bdbe136ab28888907d67b15bb6c8a6e77505b24acfed292c5a72a` |
| 5 | 17 | 0 | `5450085d6b3dded819144411abcc15de3ffa365e8585f72f7c0db2f7c6c5d4ec` |
| 6 | 17 | 0 | `93ae60484d63db5a33b20b2e2372a468dbd554d91347ae8e372cc16c72702a87` |
| 7 | 22 | 0 | `bc05db187276c3ebb2a24a6698d7e95a95726715e0013592c0a59f869d1e915a` |
| 8 | 23 | 0 | `6dccb1bec4dfeac3d2622786d5c7172434cd67abd701d468732440f757ae6e64` |

**Nulos por contaminación: 0** (umbral: ≥4 muestras consecutivas; topes de 1 por candidata y 2 por instrumento, sin tocar). Exclusividad verificada antes de cada ensayo (GPU 0 %, tareas del fondo Disabled, marcador de pausa presente, sin conductores ajenos).

**Incidencia de fontanería, declarada sin maquillar:** el primer lanzamiento del ensayo 1 (vía `Start-Process` desde la sesión SSH) murió a los ~15 s al cerrar la sesión (job object de Windows; el runtime no registró error; el libro quedó con 30 asientos de génesis/tick 1). El registro del vigilante de ese intento se conserva en la carpeta del ensayo como `vigilante-intento-muerto.jsonl` (2 muestras, sin contaminación). La corrida se continuó sobre el mismo libro relanzando vía WMI — la semántica de continuación del propio lanzador (misma génesis, misma semilla; `arranques.jsonl` lo documenta: arranque fresco 08:43 + arranque de continuación) — y los ensayos 2–8 se lanzaron ya vía WMI, sin repetición de la incidencia. Ningún resultado se extrajo antes de asentar la huella del vigilante definitivo de cada ensayo.

## 4. Veredicto de la puerta (§6.3)

- Muertes con herencia: **24 de 24** (tasa empírica agregada 1,000) ≥ 16 exigidas ✓
- Candidatas con 3/3: **8** ≥ 1 exigida ✓

**LA PUERTA DE ADMISIÓN QUEDA SUPERADA.** El terreno de PR-SN-5 está admitido por el procedimiento publicado. Sigue la elección de la combinación por el §6.5, en asiento propio y antes de cualquier génesis.
