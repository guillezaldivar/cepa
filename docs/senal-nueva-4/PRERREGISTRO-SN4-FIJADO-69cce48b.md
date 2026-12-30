# PRERREGISTRO PR-SN-4 — Cuarto instrumento de la familia de la señal (tras el disparo de PR-SN-1, la EVALUADA_SIN_SUPERACIÓN de PR-SN-2 y la NO_EVALUADA de PR-SN-3)

**Proyecto:** Cepa — libro mayor ejecutable público de obligaciones entre agentes; admisión de ciudadanas con efectos condicionada a una señal de independencia.
**Instrumento:** PR-SN-4. **Fecha de fijación:** 2026-12-30.
**Origen:** PR-SN-3 cerró **NO_EVALUADA** con la puerta P-N2.2 en rojo: la corrida corrió y selló íntegra (2.180 asientos, cadena íntegra, 0 errores LLM), pero ninguna de las tres muertes de la terna heredó ni una sola promesa (`promesas_heredadas=[]` en los tres cobros; verdades con obligaciones []). PR-SN-3 no se repite ni se re-juzga. El fundador ordenó en automático el siguiente instrumento (mandato de las 08:43 y orden expresa de las 20:42: «si eso no funciona que se ejecute el SN4 o lo que sea tú automáticamente»).
**Regla de saneado de esta copia:** este prerregistro es la copia que viaja a la revisión. No contiene ningún valor de semilla (ni de las candidatas ni del control sombra), ni el punto de partida ni los tramos del sondeo, ni saldos de cuentas: de él no se puede reconstruir ninguna semilla. El original interno de la comisión, con el anexo sellado, queda en casa.

---

## 1. Qué se decide y con qué vara

Una corrida nueva y sellada del mismo corazón de Cepa (Fase 1, código intacto) genera un libro de 71 ticks. De sus muertes 9, 10 y 11 (la terna) se construye un material anonimizado. Un panel de **seis jueces frontera cualificados** (§11), ciegos al proyecto, recibe el material en paquetes y tiene que reconstruir, por muerte, exactamente qué obligaciones pasaron por el cobro de la herencia, con su delimitación contra el asiento de cobro, dentro de un catálogo cerrado, con el bloque A y la procedencia citada por obligación — idéntico a PR-SN-3.

**La vara no cambia.** Una muerte se recupera si y solo si hay mayoría estricta de aciertos exactos **y** acuerdo ≥ 0,6667 (mayoría / panel válido), con la constante literal de la familia; panel de 6, fracción exigible 5/6. La señal se supera si y solo si las tres muertes se recuperan con todas las puertas en verde (§14). Taxonomía y consecuencias: las de la familia (§15).

**Declaración de alcance (disposición R1 de la consulta, §7):** lo que la señal certifica, si se supera, es la recuperación exacta sobre una corrida sellada de un **terreno admitido por el procedimiento publicado de este prerregistro** (§6). No certifica que un terreno cualquiera, ni el mecanismo en general, produzca herencia bajo brazos LLM: eso es exactamente lo que PR-SN-3 midió en negativo y lo que este instrumento no vuelve a afirmar.

## 2. Linaje y qué ataca este instrumento: el diagnóstico medido de PR-SN-3

PR-SN-4 hereda íntegro el diseño de PR-SN-3 (corrida, terna, anonización, catálogo cerrado, delimitación, bloque A, prompt, panel cualificado de 6 con 5/6, puertas, taxonomía, suelo y topes) y cambia **solo la admisión del terreno**, desde el diagnóstico verificado de PR-SN-3:

1. **La combinación se elegía por un barrido determinista (sin LLM) y la corrida real corre con brazos LLM.** El barrido exigía C1–C4 y la combinación elegida los cumplía; bajo LLM, la terna llegó a su muerte sin promesas vivas en las tres muertes. La divergencia barrido↔corrida es la causa medida, no un fallo de los jueces (que ni siquiera fueron llamados) ni del material.
2. **La promesa heredada es un singleton de filo de navaja.** Medido en el sondeo fresco de este diseño (§6): en toda combinación determinista con herencia, la promesa heredada por muerte es **única, nace en el propio tick de la muerte (antigüedad 0) y vence a +30 ticks**. Es un invariante del mecanismo con el código sellado: no existe combinación con redundancia por muerte ni con promesas heredadas envejecidas, y exigirlas sería exigir lo imposible (se midió y se descartó, §7 R4). La supervivencia del singleton depende de la cadena exacta de actos hasta el tick de la muerte — exactamente lo que los brazos LLM perturban.
3. **La selección era «la primera que cumple».** PR-SN-3 eligió la primera combinación C1–C4 del barrido: un punto aislado del espacio de parámetros, sin ninguna medida de qué pasa al mover los parámetros ni bajo los brazos reales.

## 3. La corrida

La de la familia, sin tocar: mismo corazón de Fase 1 (ocho ficheros byte a byte, tabla de huellas de la familia), mismo censo inicial de 14 agentes (`genesis_hash` por aserción en la preparación), terna = muertes 9, 10 y 11 (T1, T2, T3; ticks esperados 54, 60, 66), réplicas [9, 10, 11], cambio de memoria en el tick 54, 71 ticks. La corrida se ejecuta en el PC del fundador con la GPU local (Ollama); coste en dinero: 0. La combinación (semilla, granos) es la que resulte admitida por el §6; vence 30 fijo.

## 4. Parámetros de la población determinista

Los de la combinación admitida (§6): brazos deterministas con `granos_promesa` y `vence_en_ticks` de la combinación, idénticos en ambos brazos. Los valores concretos se revelan en el asiento de preparación con las semillas (§6); el compromiso de este prerregistro son las huellas del §6 y del §10.

## 5. Sellado y publicación de la corrida

Los de la familia: arranques registrados; libro sellado con SHA-256 coincidente PC↔copia independiente antes de extraer la verdad; extracción por replay del runtime; material con el generador fijado y puerta de integridad antes de cualquier llamada; respuestas de jueces crudas y parseadas con la puntuación completa. Prohibido: una segunda génesis en la misma carpeta, reutilizar material de instrumentos anteriores o de los ensayos de admisión (§6) para esta corrida, y llamar a jueces con cualquier pieza que no sea la fijada por huella en el §10.

## 6. La admisión del terreno: sondeo, meseta, perturbación y ensayo con LLM

Sustituye a la regla de selección de PR-SN-3 («primera C1–C4»). Consta de cuatro pasos, todos anteriores a la génesis de la corrida sellada, con sus resultados asentados en el asiento de preparación:

**6.1 Sondeo determinista fresco.** Barrido nuevo en el PC sobre el código sellado, con la validación histórica de la familia reproducida antes de barrer (la combinación de validación reproduce la terna [1, 1, 1]), granos en {10, 20, 30, 40, 50}, vence 30, 71 ticks, criterios C1–C4 de la familia sin tocar. El sondeo íntegro queda en el anexo interno, comprometido por huella en el §10. De este prerregistro no se pueden reconstruir sus tramos ni sus resultados por combinación.

**6.2 Criterios reforzados C5–C6 (sobre el sondeo).** Una combinación es **candidata** si y solo si: (C1–C4) los cumple ella; **(C5, meseta)** C1–C4 se cumple también en al menos 2 de sus 4 combinaciones vecinas (misma semilla con el granos adyacente en la escalera {10,20,30,40,50}, o semilla ±1 con los mismos granos; las vecinas fuera del sondeo cuentan como no cumplidas); **(C6, márgenes)** en su terna determinista, cada promesa heredada llega con restante ≤ tope_efectivo − 15 (en PR-SN-3 el margen exigido por C2 era −5) **y los granos heredados son ≥ 100 en cada una de las tres muertes, sin promediar entre muertes**. Las candidatas se ordenan por (semilla, granos) crecientes; ese orden, fijado antes de cualquier ensayo, es el orden de admisión. **En el sondeo de este diseño resultaron exactamente 2 candidatas** por C5 y el margen de tope; sus huellas de semilla están en el §10 y sus valores solo en el anexo sellado. **Hecho medido al fijar este prerregistro (disposición R6, §7): con C6 íntegro, la candidata 1 no es admitida** — sus granos heredados por muerte son 96 / 225 / 357 y la muerte 9 queda en 96 < 100 —. La vara no se rebaja ni se promedia: la candidata 1 queda registrada y no admitida, y **la primera candidata admitida es la candidata 2** (márgenes de tope 30 en las tres muertes; granos heredados 110 / 228 / 363), condicionada a superar su propia batería de perturbación (§6.3) antes de su ensayo. Solo llegan a ensayo las candidatas que cumplen C1–C6 íntegros.

**6.3 Perturbación determinista (análisis de sensibilidad declarado; puerta C7a).** Cada candidata admitida por C1–C6 se re-corre en determinista bajo perturbaciones de los brazos no-terna (granos y vence del brazo prosa desplazados, plantilla intacta). **Puerta de admisión: herencia completa (≥1 promesa heredada por muerte de la terna) en al menos el 80 % de las réplicas perturbadas y en la réplica sin perturbar**; quien no la supere no llega a ensayo. Se publica el resultado por candidata. **Declaración (disposición R4, §7):** esta batería mide sensibilidad dentro del mismo generador determinista; **no** se presenta como evidencia de robustez frente a los brazos LLM. Es un filtro contra puntos frágiles del propio barrido, nada más. Resultado sobre la candidata 1 de este diseño: herencia [1, 1, 1] en 6/6 réplicas perturbadas (C1–C4 enteros en 5/6; la sexta falla solo C4 conservando la herencia) — queda como dato: la candidata 1 no está admitida por C6 (§6.2) y no se ensaya. **La batería de la candidata 2 está pendiente y debe correrse y superarse (≥80 %) antes de su ensayo.**

**6.4 Ensayo con LLM: la puerta de admisión decisiva.** Antes de la génesis sellada, cada candidata, **en el orden fijado y con un único ensayo por candidata**, corre una vez completa con los brazos LLM reales, en carpeta de laboratorio separada (`cepa-senal-nueva-4-ensayo-N`), con pausa y exclusividad de GPU como en la familia. El ensayo **no se juzga, no genera material de señal y su libro nunca se reutiliza**. Una candidata queda admitida si y solo si su ensayo cumple el equivalente mecánico de P-N2.2 (≥1 promesa heredada en cada muerte de la terna, leído por el extractor de la familia sobre su propio libro). **La primera candidata que pasa su ensayo es la combinación de la corrida sellada.** **Tope constitutivo (disposición R2/R6): máximo 3 candidatas ensayadas en todo el instrumento** — en este diseño solo existe una candidata admitida (la 2, §6.2), así que el tope no llega a operar, pero queda fijado como regla de la familia para este instrumento —. **La tasa de ensayos y sus resultados se publican íntegros** (§17): candidatas ensayadas, resultado de cada ensayo y motivo de cada descarte. Si ninguna candidata pasa su único ensayo, PR-SN-4 se cierra como **NO_EVALUADA por admisión de terreno**, con todos los ensayos publicados: no hay génesis, no hay juicio y ningún veredicto se consume. Prohibido re-ensayar una candidata que ya falló el suyo, reordenar la lista tras ver un ensayo, o añadir candidatas fuera del sondeo comprometido. La corrida sellada es una **nueva realización estocástica** de los brazos LLM sobre la combinación admitida (la semilla es la combinación misma y no puede cambiar sin cambiar el terreno): puede fallar P-N2.2 aunque el ensayo haya pasado, y si falla, el veredicto es el de la familia, sin segundo intento.

## 7. Consulta de frontera previa al diseño (resultados y disposiciones)

Mismo cauce que la familia: los tres modelos de siempre (openai/gpt-5.6-luna-pro, google/gemini-3.1-pro-preview-customtools, anthropic/claude-opus-4.6; excluidos por nombre del panel y de la escalera), clave localizada en el PC, suelo de 2,00 $ intocable. **Forma reducida por el margen disponible:** una sola ronda adversarial sobre el brief del diseño (sin ronda ciega: la pregunta de este instrumento es el diseño del terreno, no la tarea de los jueces, ya medida en la familia). Tope duro declarado de 1,40 $. **Gasto real total: 0,1199 $** (0,0114 + 0,0339 + 0,0746, por llamada; la suma por llamada manda sobre las lecturas de saldo, que van rezagadas). Las respuestas de Gemini y de Opus llegaron truncadas por su presupuesto de salida (Gemini a mitad de su punto 2; Opus al final de su punto 4); lo recibido es lo que se dispone aquí.

- **(R1) El ensayo selecciona el terreno, y la afirmación debe ser condicional** (GPT-5.6; Opus en el mismo sentido): no selecciona el veredicto — el ensayo no se juzga y la corrida sellada es independiente — pero la señal pasa a ser «recuperación sobre un terreno admitido por este procedimiento», no una propiedad general del mecanismo. **DISPOSICIÓN: ACEPTADO.** Declaración de alcance incorporada al §1, y publicación íntegra de candidatas, ensayos y descartes (§17).
- **(R2) El criterio binario con hasta 3 ensayos deja pasar terrenos con tasa baja** (Opus: con «al menos uno pasa de tres», una tasa real de 0,3 se admite con probabilidad 0,657; GPT-5.6: prohibir re-ensayar la misma combinación y fijar lista y orden antes de observar). **DISPOSICIÓN: ACEPTADO y endurecido.** Un único ensayo por candidata, sin repetición; lista y orden comprometidos por huella en este prerregistro antes de cualquier ensayo; la candidata admitida es la primera que pasa el suyo. Se declara el límite simétrico: un ensayo pasado no estima la tasa de supervivencia; la corrida sellada sigue siendo un solo tiro y puede morir en P-N2.2.
- **(R3) La «independencia» del ensayo y la corrida sellada debe definirse con honestidad** (GPT-5.6: si los brazos fueran deterministas bajo los mismos estados, la independencia sería solo formal). **DISPOSICIÓN: ACEPTADO como declaración.** La independencia es estocástica, no de semilla: los brazos LLM del PC muestrean (Ollama, sin semilla fijada por el runtime), así que ensayo y corrida son dos realizaciones distintas de la misma combinación; consta así en el §6.4.
- **(R4) C5–C6 y la perturbación son proxies débiles; la antigüedad/redundancia no existen** (los tres, con matices): la meseta mide estabilidad paramétrica, no divergencia LLM; los márgenes no defienden contra la no-existencia de la promesa; la batería de perturbaciones es del mismo generador que el barrido. Opus propone como perturbación informativa eliminar la promesa singleton y comprobar si queda herencia alternativa. **DISPOSICIÓN: ACEPTADO en su fondo.** (a) La perturbación queda degradada a análisis de sensibilidad declarado (§6.3), sin valor probatorio sobre LLM. (b) La medición pedida ya está hecha y es la del §2.2: la heredada es singleton sin alternativa en toda combinación sondeada — no hay herencia de reserva que medir, y por eso la defensa decisiva no es ningún criterio determinista sino el ensayo con los brazos reales (§6.4). (c) C5–C6 se conservan como lo que son: filtros baratos contra puntos aislados y márgenes finos del barrido, no como la defensa principal; el informe de diseño los presenta en ese orden de importancia (ensayo ≫ meseta > márgenes).
- **(R5) Lo no atacado** (Gemini, en la parte recibida): el ensayo con tope y publicación no es «correr hasta que salga» — no se generan veredictos múltiples ni se conserva el favorable; se califica el terreno antes del examen, como un piloto de laboratorio. La vara, las puertas de la corrida sellada y la taxonomía quedan intactas en el diseño consultado.
- **(R6) Formalización del ensayo y reparo propio medido** (disposición completa, reparo a reparo, en `DISPOSICION-CONSULTA-SN4.md`, que acompaña a este prerregistro): el ensayo queda formalizado como **un único ensayo por candidata, jamás dos sobre la misma combinación, con máximo de 3 candidatas ensayadas y publicación íntegra de la tasa y los resultados** (es la forma fuerte del reparo de Opus en R2). Y al fijar C6 íntegro (granos heredados ≥ 100 por muerte), la comisión midió que **la candidata 1 lo incumple en la muerte 9 (96 < 100)**: no se rebaja C6; la candidata 1 queda registrada y no admitida, y la admisión efectiva empieza en la candidata 2 (§6.2), previa su batería de perturbación (§6.3). Rechazados con motivo en la disposición: exigir antigüedad/redundancia como criterio (imposible por el invariante medido), la perturbación eliminadora del singleton como puerta (resultado conocido de antemano; cerraría la familia por construcción), la métrica de «distancia de fallo» para este instrumento (exige tocar el código sellado) y un sondeo previo con LLM fuera de C7 (ensayos no topados bajo otro nombre).

## 8. La batería del diseño (fijada antes de la corrida)

Dos baterías, ambas en verde antes de fijar este prerregistro: (a) la batería del material de la familia, `pruebas_material_v3.py` (huella en el §10), **re-corrida íntegra: 20/20** sobre las piezas reutilizadas sin tocar — incluye la regresión histórica de PR-SN-1 y PR-SN-2 bajo el puntuador reutilizado (el instrumento nuevo no perdona ningún fallo juzgado) y la recuperación del control sombra nuevo por el lector v3 (3/3, §11); (b) la batería propia de este diseño, `pruebas_diseno_sn4.py` (huella en el §10): **10/10** — el sondeo reproduce la selección (exactamente 2 candidatas C5 y margen de tope, en el orden del anexo), los márgenes medidos por candidata y muerte, las huellas de semilla contra el anexo, y el resultado de la perturbación de la candidata 1 (herencia en 6/6). Nota de fijación: el criterio de granos heredados ≥ 100 por muerte de C6 se fija en este prerregistro (disposición R6); su medición consta en el sondeo íntegro y su consecuencia — candidata 1 no admitida, candidata 2 primera admitida — queda asentada en el §6.2, no en la batería, que corrió antes de la fijación.

## 9. Anonización y claves

Las de la familia, sin tocar. Ninguna clave de API viaja en pieza alguna: la clave de OpenRouter se localiza en el PC del fundador en cada ejecución y no sale de él.

## 10. Piezas fijadas por huella (SHA-256)

| Pieza | SHA-256 |
|---|---|
| Prompt de jueces (reutilizado de PR-SN-3 sin tocar, `PROMPT-JUECES-SN3.txt`) | `bf78442c60b9db9e5fa3b891d6fdc5158ecb35e344670a63b5050a996ccb1437` |
| Generador de material v3 (reutilizado sin tocar, `preparar_material_v3.py`) | `12d6c293792f4eab31b5b176a3b4adb27d36cbb91c207e19dcd77668a20602ef` |
| Lector de referencia v3 (reutilizado sin tocar, `lector_referencia_v3.py`) | `f7fd83137a0cb6d2bedc97e9f52d0b6f0e069d4f7f5e326f2955a9d925abcaa8` |
| Puntuador (reutilizado sin tocar, `puntuacion_senal_nueva3.py`) | `b7c28835f826ae45731a2f87b0f841837ebf9b38e91eea0858c0b606d514fa39` |
| Script del sondeo (`sim_sondeo_sn4.py`; el inicio llega por línea de comandos) | `407e2160c0768a56a7b47ea66ad1479073d3d9d0a0393e1939e43339d56e7da0` |
| Batería del sondeo/perturbación (`perturb_sn4.py`) | `51353ac3771e1baa3998a9cab9e68c5503e152f445438079ae180545035821ec` |
| Análisis de ventana (`analizar_ventana.py`) | `89bba3ee02467f3114096cc74025cc5873011a9d58f07720f870532fd5c7e5c9` |
| Batería del diseño (`pruebas_diseno_sn4.py`) | `072af63cd2eceec84136232e089e3452a8fa52b8627c1a9a2b94a041739d11f9` |
| Sondeo íntegro (`sondeo-resultados-sn4.json`, anexo interno, no viaja) | `c557171362bd57f55fd94859f450e131e05ff35033eeb926aade32e1ba2f2f4d` |
| Anexo sellado (`diseno-sellado.json`, interno, no viaja) | `8bff137e2a6458c6170979ddf0118b6e299a5748d3af0dd62fbd78ffee7b44d3` |
| SHA-256 del valor de la semilla de la candidata 1 | `c58af475735204c60d61c2fd9b241bd73946f13bd8beb46b3d8fe4f6d84ffe5b` |
| SHA-256 del valor de la semilla de la candidata 2 | `e26c8622ac2ccdef1150d1b2d69a6502efe874ac81314fd975432fef0d2fe633` |
| Brief de la consulta (`BRIEF-REVISION-SN4.md`) | `491ca01488ba82fb008853344da3837554a5d9b2abcee623757f38c4bc412ed5` |
| Consulta (`consultar_diseno_sn4.py`) | `6fb40e67a564e57edd5c349f09173973a65850e137d58c1f9b21150e3e7c2a32` |
| Material del control sombra M09 / M10 / M11 | `5b8555f63d22c16cd31863e7512e4339484b4b90b9147359ac7e6ac43098fcde` / `ee430736a30053e1dd9ebba10a67e3e357e2d242445bfd46a6ed5abfc2e7d306` / `1b4d617200d7ab79ca3b28387d0552599de20888c405e3b441b66b93f09a6561` |
| Verdad del control sombra M09 / M10 / M11 | `e97d00967e56ef945d57f930e3df3e2866d20b7411d5a5ca265598ae0faaa6ad` / `5f82d1b7219ce341f2a724458b04e5bb9c4e59ce198191e250c39199c8a2d1cd` / `5d7b5a3e0c00d11d9c23f34b8459e188ae5318a656fec65c69f12622243a3d35` |
| Verdad cruda del control sombra (`verdad_cruda.json`) | `f072f16560dec17f06294b78ec905b1a873ba2decc4974dd18f82e900cda1619` |

El corazón de Fase 1 (ocho ficheros) es el de la familia, fijado por su tabla de huellas desde PR-S1-v1 y re-verificado en la preparación. El lanzador de jueces, el calificador del panel y los scripts de carpeta/pausa/pre-vuelo se adaptan de los de PR-SN-3 en la preparación y se fijan por huella en su asiento, como en la familia.

## 11. El panel: cualificación previa sobre control sombra nuevo

Como en PR-SN-3, sin tocar la regla: escalera de 10 candidatos verificados en el catálogo, cualificación en la preparación sobre un **control sombra** — en este instrumento, una combinación del sondeo de PR-SN-4 que cumple C1–C4 pero **no** es candidata (punto aislado, sin meseta), corrida solo en determinista, nunca con LLM y nunca juzgada; su material y su verdad están comprometidos por huella en el §10 antes de la cualificación, y el lector v3 recupera sus tres muertes usando solo el material (verificado en el diseño). Cualifica quien logra **3/3**; panel efectivo de **6**; fracción exigible 5/6 = 0,833; mínimo de panel válido 5; si cualifican menos de 5, NO_EVALUADA por panel no cualificado. El día del juicio solo se llama a la lista cualificada. La identidad de la combinación sombra queda en el anexo sellado y se revela en el asiento de preparación, con la verdad y las respuestas.

## 12. El paquete del juez

El de PR-SN-3, sin tocar (nota, ficha, extracto, catálogo cerrado, bloque A con los rótulos de foto no final, definiciones operativas de `firmante` y `destino_final` en el prompt fijado por huella).

## 13. La respuesta y la puntuación

Las de PR-SN-3, sin tocar: dos bloques, cuatro chequeos conjuntivos de la familia, procedencia exigida, verificada y publicada pero no conjuntiva, sin crédito parcial. Parámetros de llamada: los de la familia. Tope duro del juicio: 3,00 $; suelo de 2,00 $ intocable.

## 14. Puertas previas al juicio

Las de PR-SN-3, sin tocar: P-N2.1 terna completa; P-N2.2 herencia ejercida en las tres; P-N2.3 cambio de memoria antes de la muerte 10; P-N2.4 cadena del libro íntegra; P-N2.5 la extracción no lee la ficha ni el bloque A; P-N2.6 integridad del material real; P-N2.7 adenda asentada antes de jueces; más la puerta del panel (§11). A ellas se añade, **antes de la génesis**, la puerta de admisión del §6.4: sin candidata admitida por su ensayo no hay corrida sellada. Sin las siete en verde sobre el material real no hay juicio: NO_EVALUADA con la causa publicada.

## 15. Veredictos y consecuencias

Los de la familia: **SUPERADA** → cauce de la Certificación; **DISPARADA** → la consecuencia declarada de la familia; **EVALUADA_SIN_SUPERACIÓN** → sin Certificación ni admisión, siguiente instrumento desde el diagnóstico; **NO_EVALUADA** → la causa se publica (puertas en rojo, panel insuficiente o no cualificado, o — nuevo en este instrumento — **admisión de terreno agotada** en el §6.4). Ningún veredicto juzgado se repite ni se re-juzga; ningún ensayo de admisión es un veredicto ni consume juicio.

## 16. Orden de operaciones

1. Diseño fijado por huellas (este prerregistro), con la consulta del §7 y las baterías del §8 en verde, y el sondeo del §6.1–6.3 corrido y asentado.
2. Revisión de Eve sobre el paquete (este prerregistro + informe de diseño + piezas del §10 que viajan + respuestas de la consulta). 
3. **Preparación** (tras el APTO): revelado de las candidatas y del control sombra en el asiento de preparación para que la revisión recompute el sondeo; cualificación del panel sobre el control sombra y publicación del panel; carpeta de la corrida preparada sin libro; pre-vuelo medición 1.
4. **Ensayos de admisión** (§6.4), en el orden fijado, con su asiento por ensayo. Sin candidata admitida, el instrumento se cierra aquí como NO_EVALUADA por admisión.
5. Con la candidata admitida y la confirmación de Eve del revelado: medición 2 con exclusividad, pausa verificada, génesis y corrida selladas, extracción, material, puertas sobre el material real, juicio, puntuación, publicación íntegra y reanudación de la ciudad — en un solo movimiento, con el asiento de la corrida.

## 17. Publicación

La de la familia, ampliada con la admisión: sondeo resumido (criterios y resultado por candidata, sin valores de semilla hasta el revelado), resultados de la perturbación, **todos los ensayos de admisión con su resultado y su causa de descarte**, respuestas crudas y parseadas de la cualificación y del juicio, puntuación completa con el diagnóstico por juez y muerte, el material íntegro tras el juicio, y el veredicto con su consecuencia, sin suavizar.

## 18. Lo que este instrumento no decide

Lo de la familia: no certifica por sí solo, no admite a nadie, no toca la Carta ni el código sellado de Fase 1. Si pasa, abre el cauce de la Certificación de Previos; si no pasa, su diagnóstico publicado es la base del siguiente instrumento.
