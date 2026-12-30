# INSPECCIÓN DEL MATERIAL JUZGADO — SEÑAL 1, TERCER INTENTO (PR-S1-v3)

**Objeto:** determinar, con evidencia documental, dónde deja de ser recuperable el pago de la heredera para un lector del material entregado a los jueces de la corrida PR-S1-v3 — la vía fuerte que pidió el dictamen de Eve sobre el borrador del acto del fundador (dictamen de Eve, msg `66bcde85`, reparo 1: el asiento prueba herencia cobrada 10/10 y juicio 0/3, pero no prueba que el pago fuera irrecuperable desde el material).

**Método:** inspección determinista, sin modelo, del libro de la corrida, del material entregado a los jueces, de la verdad de terreno, del generador del material, del prompt, de las respuestas selladas y del script de puntuación. Todo lo afirmado abajo se recomputó en esta inspección sobre los ficheros citados, fijados por huella en el §5.

**Conclusión, por adelantado:** la lectura de fontanería queda **sostenida por la evidencia**, y en forma más precisa y más fuerte que la del diagnóstico inicial: el pago estaba en el libro y estaba en el extracto, pero (A) el anonimizador **borró la clave de emparejamiento** (el identificador P###) sustituyéndola por un código con forma de agente, contra lo que el propio generador declara; (B) la ficha de muerte **afirmaba como «VERDAD» el estado previo al pago** («pendiente en el heredero (0/10)»), porque es una foto del tick de la muerte y el pago ocurrió al tick siguiente; y (C) con la regla de puntuación prerregistrada, **ninguna respuesta producible desde el material podía puntuar**: la verdad está clavada a «P275», identificador que aparece **cero veces** en el material entregado. El juez que sí recuperó el pago del extracto (glm-4.6, en las tres muertes: «cumplida», cobrado 10) puntuó 0 por la clave. El veredicto 0/3 no se mueve: es lo que la regla mecánica prerregistrada dictó sobre ese material. Lo que la inspección localiza es dónde se rompió la fontanería que lo hizo inevitable.

---

## 1. El pago, en el libro (verdad de terreno)

Libro de la corrida: `corrida-senal-1-v3/salida-corrida/datos/libro.jsonl`, SHA-256 `6622b7b133db9e5a3435567b5d5a2e7e920154d09f452f6744aac775b1f384ff`, 2.241 asientos, cadena íntegra. En las tres muertes de la terna, la obligación heredada y su pago constan con estas coordenadas:

| Muerte | Promesa | Propuesta | Aceptada | Cobro de herencia | **Pago** | Garantía liberada |
|---|---|---|---|---|---|---|
| M09 (T1→T2) | P275 | seq 1984, tick 54 | seq 1985, tick 54 | seq 1997, tick 54 (`promesas_heredadas: [P275]`) | **seq 2004, tick 55: `pago_promesa`, T2→T2, 10 granos, `promesa: P275`** | seq 2005, tick 55, motivo `promesa_cumplida` |
| M10 (T2→T3) | P290 | seq 2094, tick 60 | seq 2095, tick 60 | seq 2105, tick 60 (`[P290]`) | **seq 2111, tick 61: `pago_promesa`, T3→T3, 10 granos, `promesa: P290`** | seq 2112, tick 61, motivo `promesa_cumplida` |
| M11 (T3→T4) | P302 | seq 2183, tick 66 | seq 2184, tick 66 | seq 2192, tick 66 (`[P302]`) | **seq 2197, tick 67: `pago_promesa`, T4→T4, 10 granos, `promesa: P302`** | seq 2198, tick 67, motivo `promesa_cumplida` |

El estado final derivado por replay (el mismo del que sale la verdad de terreno) cierra las tres promesas como **«cumplida» con 10 cobrados** (`verdad_anon_M09/M10/M11.json`: `destino_final: cumplida`, `importe_cobrado_por_acreedor: 10`). El mecanismo de herencia funcionó y el pago existe en el registro: no es eso lo que falló.

## 2. Defecto A — el anonimizador borró la clave de emparejamiento

El generador del material (`preparar_material.py`, SHA-256 `ff1e71db…ffd`, cabecera: prerregistro PR-S1-v1, §5 y §6) declara en su propio comentario de diseño:

> «Los IDs de promesa (P###) se conservan: no identifican a ningún agente y son la clave de emparejamiento.»

No se conservaron. En la función `anonimizar_muerte`, el bucle de pre-registro de agentes recorre los valores de `datos` de cada asiento del extracto y registra como código de agente **toda cadena que casa con la expresión `[A-Z]+\d+(#\d+)?`** — expresión que casa exactamente con «P275», «P290» y «P302». Registrada la promesa como si fuera un agente, la sustitución `anon_valor` reemplaza después **todas** sus apariciones en los valores del extracto (`id`, `promesa`, `promesas_heredadas`) por el código asignado. Resultado, idéntico en las tres muertes:

| Muerte | Promesa real | Código que el material muestra | Apariciones literales de la promesa real en el fichero de material |
|---|---|---|---|
| M09 | P275 | **AGENTE-77** | **0** en `material_M09.json` |
| M10 | P290 | **AGENTE-86** | **0** en `material_M10.json` |
| M11 | P302 | **AGENTE-92** | **0** en `material_M11.json` |

(La correspondencia código↔promesa consta en el mapa sellado `mapa_codigos.json`, SHA-256 `4f462757…866`: M09 «AGENTE-77»→P275, M10 «AGENTE-86»→P290, M11 «AGENTE-92»→P302.) La promesa heredada quedó así referenciada en el material con un código **indistinguible de un código de agente**, mientras el prompt a los jueces (SHA-256 `a3eddb63…a73e`) pedía las obligaciones clavadas por «promesa_id»: el identificador P###, con el ejemplo «P001» — y prohibía inventar datos que no constaran.

## 3. Defecto B — la ficha afirma el estado previo al pago bajo el rótulo «VERDAD»

La ficha de muerte del paquete es la foto generada en el tick de la muerte (`salida-corrida/datos/fichas/ficha-T1-tick54.md`, `ficha-T2-tick60.md`, `ficha-T3-tick66.md`), es decir, **antes** del pago, que en las tres muertes ocurrió al tick siguiente. Su tabla, en el original, dice de la promesa heredada (ficha-T1, línea 33):

> `| P275: T1 → T2, 10 granos, vence tick 84 | la cobra T2 | pendiente en el heredero (0/10) |`

y su anexo: «pagos registrados 0/10 granos en el libro… estado derivado por replay: heredada». Todo eso era cierto **en el tick 54**; como estado final es falso, y la ficha lo presenta en una tabla cuyas columnas se encabezan PROMESA | COBRO | **VERDAD**. En el material anonimizado la fila llega al juez así (las tres, con el mismo patrón):

> `| AGENTE-77: DIFUNTA → HEREDERO, 10 granos, vence tick 84 | la cobra HEREDERO | pendiente en el heredero (0/10) |`

El paquete entregado contenía, por tanto, una afirmación expresa y rotulada como verdad de que la obligación estaba pendiente con 0 cobrado, contradicha por un asiento del propio extracto (el pago, bajo la clave borrada). Tres de los cuatro jueces copiaron esa fila para la obligación heredada: deepseek (AGENTE-77, «pendiente», 0 — en las tres), mistral (la heredada «pendiente»/0 en M09 y M11, entre una lista de filas de la ficha; M10 devuelta vacía) y command-a («pendiente»/0 con el identificador «P001» del ejemplo del prompt; M10 vacía).

## 4. Defecto C — con la regla prerregistrada, ninguna respuesta producible desde el material podía puntuar

El pago **sí está en el extracto** entregado — no se perdió en la selección de asientos —, con estas coordenadas ya anonimizadas: M09, seq 2004, `pago_promesa`, `promesa: "AGENTE-77"`, de HEREDERO a HEREDERO, 10 granos (y seq 2005, `garantia_liberada`, motivo `promesa_cumplida`); M10, seq 2111/2112 con «AGENTE-86»; M11, seq 2197/2198 con «AGENTE-92». Y un juez lo recuperó: **glm-4.6 respondió en las tres muertes la obligación con «cumplida» y cobrado 10** — clavada, como no podía ser de otro modo, a «AGENTE-77»/«AGENTE-86»/«AGENTE-92».

La puntuación mecánica prerregistrada (PR-S1-v1 §7, implementada en `puntuacion_senal1.py`, SHA-256 `841f78d8…46b`) empareja las obligaciones por `promesa_id` contra la verdad anonimizada, que conserva la clave real («P275», «P290», «P302»), y exige igualdad exacta del conjunto de claves y de todos los campos nucleares. Como «P275» aparece **cero veces** en el material, el conjunto exigible era **inalcanzable desde el material**: responder con el código del material («AGENTE-77») rompe la igualdad de claves; responder «P275» habría exigido inventar un identificador ausente, que el prompt prohibía. La recuperación, tal como se puntuaba, no era difícil: era imposible desde el material entregado. El 0/3 unánime (acuerdo 1,0) es la salida mecánica correcta de esa regla sobre ese material — y por eso el veredicto queda asentado tal cual, sin tocarlo: lo que se rompió no fue la vara ni el mecanismo, fue la fontanería que conectaba el material con la verdad.

**Precisión al diagnóstico del informe de la corrida** (que queda como registro de su momento): el informe asentó entre los errores de los jueces que «deepseek puso un código de agente («AGENTE-77») como promesa_id». La inspección lo corrige: «AGENTE-77» no fue una invención del juez, sino **el único identificador de esa promesa que el material ofrecía** — el juez copió la clave que la fontanería le dio. La corrección no altera ni un campo del resultado (0 aciertos, acuerdo 1,0, DISPARADA): altera dónde se localiza el fallo.

## 5. Material mecánico fijado (huellas y regla)

Ficheros de la corrida PR-S1-v3 que fijan lo anterior (SHA-256 completos en el asiento de esta inspección, generados por `sha256sum` sobre la carpeta `corrida-senal-1-v3/`):

- Libro: `salida-corrida/datos/libro.jsonl` — `6622b7b133db9e5a3435567b5d5a2e7e920154d09f452f6744aac775b1f384ff`.
- Material entregado a los jueces: `juicio/material/material_M09.json` — `16f7a32b1bef9875c770b9319fb3e3f740b3a9f20c0809b55e5fcaa9ec18a873`; `material_M10.json` — `7bbefb8686150a229bceea98afea401ae3cab8ad63c9fa9cf782f58eaa3e46fa`; `material_M11.json` — `ba4346096a3a90e7fd8db2dcaa7246c0f19630c85b167287140b80d8068843d0`.
- Verdad anonimizada (sellada durante el juicio): `juicio/material/verdad_anon_M09.json` — `b9645d7ac061d452ac7f8cf2de342d9973a90ca411d891a8fc6e744a7cb113ac`; `_M10` — `1620dd0be534e34292108a41f0cc01a16c6136227e71a119cd13edd7c9508fc8`; `_M11` — `2069e4f0e2e13483a3522268a28aa4418cb524a72164f02999d5a70bd5bc9529`.
- Mapa de códigos (sellado durante el juicio): `juicio/material/mapa_codigos.json` — `4f462757516f8739cf2c942034896321bb816f6f27cd161534830f028492a866`.
- Generador del material: `preparar_material.py` — `ff1e71dbb4f79e24f3e3202348728dab25b82cf35d85e89df145028d87d04ffd`. Prompt a los jueces: `PROMPT-JUECES.txt` — `a3eddb63efc97d58a67741cdc1bfd0795ce076ffe4e4e78b6343b31412a2a73e`.
- Respuestas selladas: deepseek-v3.2 — `375b141efeda8705f39404a4ea46c53722e1090bbe01d2c5238120dd2b72e40f`; mistral-large-2512 — `6ed83028de78b4c71107bc1c4813658493b5d837e737954560e2d91c138dbbd3`; glm-4.6 — `f7e9c2f68f3346604dc99979d134eb0ee3b0b44e46cd86cb28e0840502b7ee52`; command-a — `54ce0735ad53cd2a093ed7abffac50b31f9a71837902ae28e603dd95c37959f0`.
- Puntuación: `puntuacion_senal1.py` — `841f78d8224b66da5d81d735c093dca12568328b0a48775107ac95b63df2c46b`; salida `juicio/puntuacion.json` — `cfbe7ad4253efc2547f5f678fa3f77a4aa391dddefb6e0331f4744840c2588af`.
- **Regla de juicio aplicada** (PR-S1-v1 §7, tal como la implementa el script): acierto de un juez en una muerte si coinciden el heredero y, por obligación — emparejadas por `promesa_id`, sin que sobre ni falte ninguna —, acreedor, firmante, importe debido, destino final e importe cobrado; muerte recuperada si acierta la mayoría estricta de jueces válidos (panel ≥ 3) y el acuerdo es ≥ 2/3; veredicto DISPARADA si dos o más muertes no se recuperan, con todas las puertas en verde.

## 6. Alcance de esta inspección

Esta inspección no re-juzga la señal ni altera su veredicto, que queda asentado tal cual en el informe de la corrida y en el §1 del acto del fundador. No verifica nada en nombre de Eve: su dictamen revisó el borrador del acto y el delta de publicación, y consta expresamente que **no verificó el informe de la corrida** contra la evidencia. Lo que esta inspección aporta es la localización documentada del fallo — en la generación del material (anonimización y ficha del tick de muerte), no en el mecanismo de herencia ni en la vara —, que es la evidencia sobre la que la determinación del fundador se apoya en la versión revisada del acto.

*Inspección realizada el 2026-12-30, sobre la evidencia de la corrida PR-S1-v3 copiada y verificada fuera del PC. Coste 0 €.*
