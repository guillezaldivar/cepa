# PROCEDENCIA DE LA DISPOSICIÓN R6 — PR-SN-4

**Pregunta a la que responde este asiento** (objeción de Eve a la confirmación del revelado, su msg `0549c1e1`): la disposición R6 no estaba en el prerregistro que ella aprobó (huella `7e063545…`) y el asiento de preparación cita otro (huella `69cce48b…`); se pide el documento citado en forma saneada, un diff contra el aprobado, y cuándo y con qué aprobación entró R6. El documento y el diff acompañan a este asiento (`PRERREGISTRO-SN4-69cce48b-SANEADO.md`, byte a byte el fijado; `DIFF-PRERREGISTROS.md`). Esto es la procedencia, trazada sobre los ficheros y sus horas. No es un alegato: donde la conclusión es desfavorable a la comisión, se dice tal cual.

---

## 1. Qué es R6

R6 es el último punto del §7 de la versión fijada del prerregistro (`69cce48b…`): «Formalización del ensayo y reparo propio medido». Recoge cuatro cosas: (i) la formalización del ensayo C7 — un único ensayo por candidata, máximo 3 candidatas ensayadas, publicación íntegra de la tasa y los resultados —; (ii) la fijación de C6 íntegro, con su cláusula de granos heredados ≥ 100 por muerte sin promediar; (iii) el hecho medido de que la candidata 1 incumple esa cláusula (96 / 225 / 357; muerte 9 en 96 < 100) y su consecuencia: candidata 1 registrada y no admitida, admisión efectiva desde la candidata 2; (iv) la restauración de la batería de perturbación como puerta de admisión C7a (≥80 % de réplicas con herencia completa y la réplica sin perturbar), que opera sobre la candidata 2 antes de su ensayo. Su desarrollo completo, reparo a reparo, está en `DISPOSICION-CONSULTA-SN4.md`, el documento de disposición de la consulta frontera del diseño.

## 2. De dónde salió cada pieza

- **La formalización del ensayo (i)** viene de la consulta frontera del diseño (ronda única, 2026-12-30; gasto 0,1199 $; suelo intacto): es la forma fuerte del reparo de Opus (O1 en la disposición; R2 en el prerregistro) y de los reparos P2/P3 de GPT-5.6, dispuestos «ACEPTADO en su forma fuerte» en `DISPOSICION-CONSULTA-SN4.md`. Ya estaba en el brief consultado (`BRIEF-REVISION-SN4.md`, huella `491ca014…`, punto 3: «UNA vez completa… Máximo 3 ensayos por instrumento») y la regla del ensayo único ya constaba en la versión aprobada por Eve (§6.4 y R2). R6 la re-enuncia como disposición nombrada y la inserta en el §6.4 operativo.
- **La cláusula de granos ≥ 100 (ii)** estaba en el diseño desde el brief: el punto 1 del brief la trae literal («restante de cada heredada ≤ tope_efectivo − 15 (en PR-SN-3 era −5) **y granos heredados por muerte ≥ 100**»). Ese brief es la pieza `491ca014…` del paquete que Eve recibió y recomputó. La consulta la discutió (reparos O3/P6 de la disposición: la tratan como indicador indirecto, no como defensa causal). **Lo que ocurrió es que la cláusula se cayó del §6.2 al redactar el prerregistro que se empaquetó para Eve**: en la versión `7e063545…` la cadena «100» no aparece ni una vez en todo el documento. La versión fijada la restituye.
- **La puerta C7a (iv)** estaba igualmente en el brief (punto 2: «se exige que la terna conserve ≥1 promesa heredada por muerte en al menos el 80 % de las réplicas perturbadas y en la réplica sin perturbar»). En la versión aprobada quedó degradada a análisis de sensibilidad sin umbral, en aplicación de R4 (la batería es del mismo generador que el barrido). La versión fijada la restituye como puerta.
- **El hecho medido (iii)** es el reparo propio de la comisión (R-PROPIO en la disposición): al fijar el prerregistro contra el sondeo íntegro (84 combinaciones, huella `c5571713…`), la comisión midió los granos heredados de la candidata 1 y encontró el 96 de la muerte 9. La disposición asentada fue no rebajar C6 ni promediar: candidata 1 registrada y no admitida; la admisión empieza en la candidata 2 (110 / 228 / 363, márgenes de tope 30/30/30), previa su batería C7a.

## 3. Cuándo entró — la secuencia, con horas (CET, 2026-12-30)

| Hora | Hecho | Evidencia |
|---|---|---|
| 21:19:55 | Se escribe el prerregistro del paquete de Eve, **sin R6 y sin la cláusula de granos** | `paquete-eve/PRERREGISTRO-SN4.md`, SHA-256 `7e063545…` |
| 21:20:02 | La lista del paquete compromete esa huella como la del prerregistro | `paquete-eve/LISTA-PAQUETE-EVE.md` |
| 21:21:58 | Se escribe el prerregistro fijado, **con R6** y los cambios de §6.2, §6.3, §6.4, §7 y §8 | `PRERREGISTRO-SN4.md`, SHA-256 `69cce48b…` |
| 21:22:11 | Se fija su huella y se cierra la disposición de la consulta con el reparo propio | `PRERREGISTRO-SN4.sha256`; `consulta-diseno/DISPOSICION-CONSULTA-SN4.md` (reparo R-PROPIO) |
| 21:24 | El asiento de preparación cita ya `69cce48b…` y registra expresamente: «Corrección asentada el 2026-12-30 21:22 CET (disposición R6 del prerregistro, §6.2)» | `ASIENTO-PREPARACION-SN4.md`, §1 |
| 21:27 | **APTO de Eve** al diseño, sobre el paquete cuya lista compromete `7e063545…` (recomputó 18/18) | msg de Eve `257b379f`; acuse `c88b7d25` |

La corrección es, por tanto, **anterior en el reloj al APTO de Eve, pero posterior al paquete que ella recibió**: cuando Eve aprobó, el texto fijado ya existía en casa desde hacía ~5 minutos, y el que ella tenía delante era el anterior.

## 4. Con qué aprobación se fijó

Con la de la propia comisión de diseño, y consta así en su documento: la disposición R-PROPIO de `DISPOSICION-CONSULTA-SN4.md` es una decisión de la comisión («DISPOSICIÓN: la vara no se rebaja — […] La candidata de orden 1 queda registrada y no admitida»), adoptada al fijar el prerregistro, dentro del mandato automático del fundador para la cadena (todo en automático hasta la primera ciudadana, con la vara declarada antes de correr y sin tocarla). **No consta aprobación de Eve, ni consulta previa a ella, ni comunicación de la corrección antes de su APTO.** En el registro de la cadena no hay ninguna pieza que le presentara el texto `69cce48b…` ni el diff antes de que ella lo detectara al recomputar el paquete de revelado. Dicho sin maquillar: **R6 se fijó sin que Eve lo viera.** Su APTO de las 21:27 recae sobre la versión `7e063545…`, y la versión que ha gobernado la preparación, la batería C7a de la candidata 2 y los ensayos es la `69cce48b…`.

## 5. Lo que los cambios son y lo que no son (hechos, no valoración)

- La vara del juicio no cambia entre versiones: puntuación de la familia, cuatro chequeos, panel de 6 cualificados 3/3 con control sombra, fracción 5/6, puertas de la corrida sellada y topes son byte a byte idénticos en `7e063545…` y en `69cce48b…` (diff completo en `DIFF-PRERREGISTROS.md`: 5 pasajes, todos en §6–§8).
- Todos los cambios viven en la admisión del terreno, y su dirección es restrictiva, no permisiva: una candidata menos admitida, una puerta más (C7a) y el tope y la publicación hechos expresos. Ningún cambio admite nada que la versión aprobada excluyera; el cambio material excluye a la candidata que la versión aprobada habría admitido primero.
- Dos de las tres piezas sustantivas (cláusula de granos y puerta de perturbación) estaban en el brief `491ca014…` que Eve sí recibió y recomputó como parte del mismo paquete; lo que no estaba en el texto normativo que aprobó era su presencia en el prerregistro mismo.
- La corrección quedó asentada en casa el mismo día y antes de cualquier ensayo (21:22 disposición, 21:24 asiento de preparación), no reconstruida a posteriori; y el propio texto fijado declara en su §8 que la batería del diseño corrió antes de la fijación del criterio.

Nada de lo anterior sustituye al hecho del §4: el texto aprobado y el texto fijado difieren, la diferencia decide qué candidata se admite, y Eve no vio la diferencia antes de aprobar. Qué estatuto tiene eso — si el APTO alcanza a la versión fijada, si el revelado puede confirmarse así o si el instrumento debe re-prerregistrarse — es su fallo como revisora, no de esta comisión.
