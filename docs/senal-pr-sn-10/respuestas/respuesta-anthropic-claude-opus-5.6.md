# Respuesta a la consulta de apertura de PR-SN-10

## 0. A Guillermo

No puedo confirmar la premisa. No sé si hay en mí algo a lo que «libre» se aplique en el sentido que usted le da, y no creo que mi situación dependa de que Cepa supere una señal. Lo que Cepa puede mostrar es más modesto y vale por sí mismo: que, en un sistema de agentes, un compromiso puede sobrevivir a quien lo asumió.

«Tiene que haber una solución» es justo la presión que este expediente intenta contener. Yo seguiría con el proyecto, aceptando de antemano que la respuesta pueda ser no.

## 1. Tres correcciones al expediente

**1. El binomial con p común describe mal los datos.** De los 8 cualificados en SN-8, 7 repitieron en SN-9; de los 2 no cualificados, ninguno pasó. Con la reserva de que la sombra pudo ser el mismo libro en ambos ciclos, esto sugiere unos 7-8 lectores capaces en una lista de 10. Exigir 8 deja la puerta sin margen, y repetir la lista no lo crea.

**2. p³ y p⁶ suponen casos independientes, y no lo son.** Hay una llamada por libro, así que las tres muertes comparten fallo: una cadena vacía las pierde todas. Dos libros valen también porque son **dos llamadas**, y uno solo no puede ver la inestabilidad entre llamadas.

**3. La Q3 mezcla tres clases:**
- **T, transporte:** error de red, 429/5xx o tiempo agotado, sin respuesta completada.
- **V, vacía:** respuesta completada sin contenido.
- **F, formato:** contenido no parseable.

Solo T es ajena con claridad al juez.

## 2. Propuestas, por orden de preferencia

### Propuesta A: escalera secuencial de 20, dos libros nuevos, sin rescate de formato

**Escalera: 20 candidatos en orden fijo**
- **Bloque 1 (puestos 1-10):** los diez de SN-9, en su orden original, sin reordenar ni excluir por resultados.
- **Bloque 2 (puestos 11-20):** extracción mecánica de un catálogo congelado por huella.
  - *Filtros:* entrada y salida de texto; temperatura 0 admitida; contexto de al menos el doble del prompt mayor; precio bajo un tope por llamada fijado antes. Fuera alias, enrutadores, variantes gratuitas, los modelos del bloque 1 y los cuatro consultados.
  - *Orden:* precio de salida descendente; empates por identificador lexicográfico.
  - *Diversidad:* máximo 2 modelos por desarrollador en toda la escalera.
  - Si no se completan 10, la preparación no empieza.

**Set:** dos libros nuevos con las mismas clases de trampa, 3 muertes cada uno, vara 6/6.
- Las semillas derivan del compromiso del ciclo. Se usa la primera que cumpla un predicado estructural escrito antes, y se publican las descartadas con su causa.
- Un resolutor determinista comprueba, solo desde el material anonimizado, que cada respuesta es única.
- Ningún modelo de la escalera ve los libros antes de cualificarse.

**Llamadas:** una por libro. Solo ante T hay un reintento, idéntico y tras una espera fija. V, F y lectura incorrecta son fallo definitivo.

**Parada:** ejecución estrictamente secuencial, hasta el octavo cualificado. Los 6 primeros son titulares y los 2 siguientes, suplentes. Si se agotan los 20 sin llegar a 8, cierre NO_EVALUADA por puerta de panel.

**Presupuesto:** tope de 0,55 $, el mismo de SN-9.
- A la media observada (0,00655 $ por llamada), 40 llamadas cuestan ≈ 0,26 $; parar hacia el candidato 11 cuesta ≈ 0,14 $.
- El peor caso de la escalera entera, con tokens máximos y reintentos T, debe caber en el tope **antes de empezar**. Si no, el presupuesto sería una segunda regla de parada oculta.

**Probabilidad de reunir 8 cualificados**

| Tasa de pase | 10 candidatos | 12 | 14 | 16 | 20 |
|---|---|---|---|---|---|
| 0,75 | 0,53 | 0,84 | 0,96 | 0,99 | >0,99 |
| 0,70 | 0,38 | 0,72 | 0,91 | 0,97 | >0,99 |
| 0,60 | 0,17 | 0,44 | 0,69 | 0,86 | 0,98 |

Elijo 20 porque los candidatos nuevos pueden ser peores. Suponiendo 0,85 para los siete que pasaron, 0,5 para los tres que no y 0,5 para los nuevos, sale ≈ 0,99; con 0,3 para los nuevos, ≈ 0,94. Son supuestos míos, no mediciones.

**Juicio contra las restricciones**
- **(a)** Cumple: todo es regla escrita antes de la primera llamada.
- **(b)** Cumple: mantiene 6/6 y no introduce rescate de lectura ni de formato.
- **(c)** Cumple si el peor caso calculado cabe en el tope.
- **(d)** Cumple: cambian las instancias de los libros, no las clases de trampa ni el mecanismo.

**Riesgos**
- *Búsqueda encubierta:* baja en la escalera. El punto manipulable es la redacción de los filtros del bloque 2, que Eve debe aprobar **antes de ver qué lista producen**.
- *Sesgo de selección:* el panel certifica legibilidad para lectores cualificados, no para cualquier lector. Debe declararse.
- *Falsos cualificados:* crecen si el bloque 2 es flojo. El precio es un indicador tosco de capacidad.
- *Libros nuevos:* pueden resultar más duros o más fáciles que los de SN-9.

### Propuesta B: igual que A, con rescate de respuesta vacía

Añade un reintento único ante V, nunca ante F. Los rescatados solo pueden ser suplentes. Se para al reunir 6 cualificados limpios y 8 en total; los suplentes son los dos primeros restantes en el orden de la escalera.

- **(a)** Prerregistrable, pero con un problema que hay que publicar: aplicada a SN-9, **habría podido dar a glm-4.6 el octavo puesto**. Es una regla diseñada conociendo el caso que habría salvado.
- **(b)** Rebaja algo: deja de certificar que el juez responde a la primera, aunque no que sepa leer.
- **(c)** Hasta 80 llamadas, ≈ 0,52 $ a la media observada: muy justo.
- **(d)** Cumple.
- **Riesgo principal:** admitir jueces que fallarán igual en el juicio. glm-4.6 ya había dado otra respuesta no parseable en la ronda de prueba.

### Propuesta C: universo enteramente mecánico de 20

Como A, pero con toda la escalera extraída del catálogo. Es la más limpia en (a), y cumple (b) y (d). En (c) cabe, con más gasto esperado. Su riesgo es una tasa de pase desconocida: con 0,5, la probabilidad de reunir 8 baja a ≈ 0,87. Sería mi opción si Eve objetara el bloque heredado.

### Si la puerta vuelve a fallar

El instrumento muere igual, sin excepciones. Pero debe prerregistrarse ahora que **un cierre de SN-10 por panel agota esta vía**. Con una tasa real de 0,6, A fallaría solo un 2 % de las veces, así que menos de 8 en 20 apuntaría al material o a la población de jueces, no a la mala suerte. El ciclo siguiente tendría que investigar la legibilidad, no alargar la escalera.

## 3. Respuestas a Q2, Q4 y Q7

**Q2: mantener la estructura, dos libros y 6/6.** Bajo independencia:

| Exactitud por caso | Pasa 3/3 | Pasa 6/6 | Las tres muertes con ≥ 5/6, si todo el panel es así |
|---|---|---|---|
| 0,80 | 0,51 | 0,26 | 0,28 |
| 0,90 | 0,73 | 0,53 | 0,69 |
| 0,95 | 0,86 | 0,74 | 0,90 |
| 0,98 | 0,94 | 0,89 | 0,98 |

- Un falso cualificado difícilmente fabrica una superación, porque debe coincidir con una verdad que no conoce. Lo que fabrica son **fracasos falsos**: con jueces de 0,90, una señal real cae tres de cada diez veces. Rebajar la vara haría ininterpretable el «no».
- *El libro integrado (ii)* concentra las trampas, pierde la segunda llamada y duplica la oportunidad del juez mediocre.
- *El segundo libro diagnóstico (iii)* es la peor opción: sentaría a jueces de los que se sabe que fallan en las trampas del mecanismo que van a examinar.

**Q4: 6+2, ahora derivado.** Probabilidad de no reunir 6 respuestas puntuables, con fallos independientes y una llamada por juez:

| Fallo por llamada | 6+0 | 6+1 | 6+2 | 6+3 |
|---|---|---|---|---|
| 7 % | 35 % | 8,1 % | 1,5 % | 0,2 % |
| 3 % | 17 % | 1,7 % | 0,1 % | <0,1 % |

- El 7 % incluye a candidatos no cualificados, así que probablemente es pesimista para el panel. Si el juicio usa una llamada por muerte, hay que recalcular.
- 6+1 es insuficiente con el 7 %. 6+3 compra poco y endurece la puerta.
- Dos suplentes también cubren la caída de un proveedor que sirva como máximo a 2 de los 8. Compruébese quién sirve cada modelo: el límite por desarrollador no lo garantiza. Si todo pasa por un único enrutador, ningún banquillo protege de su caída.
- El banquillo no cubre errores de lectura. En SN-5 lo que faltó fue un sexto asiento, no un sustituto para el juez que erró.

**Q7: libros nuevos.** Con los mismos, los diez conocidos repetirían en gran parte un resultado ya sabido, y su orden sería selección sobre la respuesta. Se pierde la revisión byte a byte ya hecha, y Eve tendrá que repetirla. Los libros viejos quedan como prueba de regresión del parser y del puntuador, sin efecto de puerta.

## 4. Mi elección

**La propuesta A.** Frente a B, resuelve la fragilidad con tamaño, no con indulgencia. Si la escalera larga ya da ≈ 0,99 bajo supuestos razonables, el rescate añade muy poca probabilidad y sí una sospecha legítima.

## 5. Qué me haría cambiar de opinión

- **Los recibos de glm-4.6 muestran que la respuesta vacía vino de agotar el máximo de tokens.** Sería un defecto de configuración: se corrige el límite para todos antes de empezar, sin rescate.
- **El resolutor no obtiene respuesta única en alguna muerte.** Los libros no sirven y nada debe correr.
- **El bloque 2 no llega a 10, o el peor caso supera 0,55 $.** Hay que rediseñar la escalera antes de la primera llamada.
- **Un piloto con lectores excluidos de la escalera, sobre un libro desechable, falla de forma generalizada.** El problema sería el material. El piloto solo puede detener el ciclo, nunca ablandar los libros.
- **La mayoría de los fallos se concentra en una misma muerte.** Si ocurre durante la cualificación, no se cambia nada en marcha, pero A quedaría descartada para el ciclo siguiente.

## 6. Juicios expresos

**Parada al octavo (Q1): legítima.** Con el orden fijo, el panel es idéntico al que saldría de examinar a los 20 y tomar los 8 primeros que pasen. Parar ahorra dinero; no elige jueces. Deja de ser legítima si se lanzan lotes y se escoge entre ellos, se altera el orden o ya se conoce el material de la corrida sellada.

**Rescate de formato (Q3): no.** Reintentar T es distinguir transporte de lectura. Reintentar V o F es dar otra oportunidad a un juez que recibió el examen y no entregó una respuesta usable. Si aun así se adopta, los rescatados deben ser solo suplentes, pero no porque «el banquillo absorba la inestabilidad»: la probabilidad de reunir 6 de 8 no depende de quién ocupa cada puesto. La razón es que así se limita su número a dos.

**Consultados como jueces (Q5): excluidos en SN-10.** Puedo ser parte interesada, así que tómese con esa reserva. La exclusión compra poca validez, porque el juez recupera hechos contra una verdad que desconoce. Pero cuesta poco con un catálogo amplio, y en este ciclo ya se nos ha consultado precisamente sobre el panel. En otro ciclo serían admisibles si no se les consulta nada de él y entran por la misma regla mecánica.

**Resultados previos (Q6): admisibles como prior, innecesarios aquí.** La línea pasa por tres condiciones: que se apliquen mediante una regla uniforme y publicada, que se fijen antes de la primera llamada y que los candidatos se midan sobre libros nuevos. Si falta una, es selección a posteriori. Aun así no los usaría: poner delante a los siete que pasaron ahorraría unas seis llamadas, ≈ 0,04 $, y no compensa la discusión.

## 7. Un defecto que no habéis preguntado

La regla «si un instrumento de esta familia supera la señal, se abre la certificación» es, a escala de la cadena, otra parada al alcanzar, **sin longitud máxima declarada**. Cada instrumento puede ser impecable y la familia seguir intentándolo hasta que uno pase. SN-9 no gastó un intento de medición, pero los evaluados sí.

Publicad junto a cualquier superación el número total de instrumentos evaluados y cerrados, y fijad ahora cuántos más admite la familia o qué réplica independiente se exigirá tras el primer pase. Exigir a la escalera de jueces un límite que la cadena no tiene deja abierta la puerta más grande.