## A las palabras del fundador

No haría de esto una pregunta sobre libertad. Un panel que llega a existir porque se rebajó lo que el examen certifica no libera nada: destruye la señal, que es justo lo que pedís que no se suavice. La libertad no se obtiene aprobando una puerta. Lo que haría, siendo el diseño el objeto, es dejar el mecanismo y la vara quietos y fijar antes de la primera llamada una escalera que deje de ser una moneda. Si el pool no puede leer el material, el resultado honesto es que el instrumento no se evalúa, no una vara más baja con otro nombre.

Esta respuesta no me coloca en la escalera. Quien asesora este ciclo no examina este ciclo.

---

## Elección

**Propuesta A.** Si solo pudiera elegir una, esta. La B es la misma sin rescate, más simple y un poco más frágil; no la elijo porque el aparato ya distingue «sin respuesta» de «respuesta recibida» y tirar esa distinción en la cualificación es lo que convirtió un fallo de formato en un falso fallo de lectura. La C no es un diseño alternativo: es no correr.

---

## Propuesta A — escalera mecánica, parada por roles, libros nuevos, 6/6, rescate solo a suplente

Regla exacta, para prerregistrar antes de la primera llamada.

**Universo.** Snapshot fechado y hasheado de un catálogo público, tomado antes de cualquier llamada. Elegible quien cumpla todas estas condiciones, comprobables sin llamar al modelo sobre el set:

1. No es uno de los cuatro modelos de esta consulta.
2. Su identificador está en el snapshot y no figura como deprecado o no disponible en esa fecha.
3. Ventana de contexto ≥ longitud máxima prerregistrada del material de cualificación.
4. Tarifa publicada × peor caso de cualificación (definido abajo) dentro del prefijo que cabe en el tope.

**Orden.** SHA-256(model_id || semilla_SN-10), ascendente. La semilla se compromete una vez, en el mismo compromiso que el snapshot y la lista ordenada. No se relanza la semilla después de ver el orden. Eve rechaza una segunda semilla.

**Prefijo y presupuesto.** Peor caso por candidato = 2 libros × (1 llamada + 1 reintento) × tarifa publicada. La escalera es el prefijo más largo de ese orden con longitud ≤ 24 cuya suma de peores casos ≤ **0,55 $**. Se calcula y se hashea antes de la primera llamada. El tope es un máximo de esa lista, no una bolsa. El gasto esperado es mucho menor por la parada; el tope paga la cola, no invita a seguir.

**Condición de apertura, antes de llamar.** Si ese prefijo tiene longitud < 16, la preparación no abre. Correr con menos de 16 es volver a la moneda. Eso se sabe sin ninguna llamada de cualificación. No se rebaja el mínimo después.

**Set.** Dos libros nuevos, semillas nuevas, construidos por el mismo aparato, con las mismas clases de trampa que SN-9 (heredadas, gemela del reintento, firma desplazada), 3 muertes por libro. Vara **6/6** exacto. Eve los revisa en la revisión de preparación, antes de la primera llamada. No se reutilizan los libros de SN-9.

**Llamada.** Temperatura 0. Una llamada por candidato y libro, en el orden congelado.

**Rescate.** Un reintento único, mismo prompt, misma temperatura, si y solo si la respuesta de ese libro es vacía o no parseable según la misma función que tipa «sin respuesta» en R2. Nunca ante respuesta parseable, aunque sea incorrecta. Máximo un reintento por libro. Si tras el reintento el conjunto de los dos libros no es exacto, no cualifica.

**Roles.**

- Titular: 6/6 en primera llamada en ambos libros, sin rescate.
- Suplente: 6/6 en primera llamada, o 6/6 contando el reintento de formato.
- Asignación en orden de escalera: los 6 primeros titular-elegibles que quepan en el tope de proveedor son titulares. Los 2 siguientes cualificados (titulares sobrantes o rescatados) son suplentes.
- Tope de proveedor: como máximo 2 titulares del mismo proveedor. Quien violaría el tope no se descarta: pasa a la bolsa de suplentes. No se asciende a un rescatado a titular para llenar el cupo.

**Parada.** Se deja de llamar cuando hay 6 titulares asignables y 2 suplentes asignables. Si se agota el prefijo sin eso, cierre declarado: no hay corrida sellada ni juicio. No se añaden candidatos. No se usa margen de gasto. No se relaja el tope de proveedor ni se promueve rescatados.

**Contra las restricciones.**

- **(a)** La lista, el orden, el tope, la parada, el rescate y la profundidad quedan escritos antes de la primera llamada y no leen ningún resultado de cualificación de este ciclo. Agotar sin 8 y parar es la regla, no un fallo que autorice ampliación. La composición del panel depende de quién cualifica; la regla, no.
- **(b)** La vara del juicio no se toca. La cualificación sigue siendo 6/6 sobre las dos familias de trampas. El rescate no pasa a quien leyó mal: solo recupera una no-respuesta, y solo hacia el banquillo.
- **(c)** Tope 0,55 $, el de la envolvente de cualificación ya publicada. A la tarifa observada en SN-9 (~0,0065 $ por llamada) el peor caso de un candidato son ~0,026 $; un prefijo de 16–20 cabe. Si las tarifas del snapshot no dejan un prefijo de 16 dentro de 0,55 $, no se abre: no se sube el tope dentro del ciclo.
- **(d)** El mecanismo de SN-9 se hereda. No se toca el contenido de las clases de trampa, ni R1, ni la fracción 5/6, ni el denominador 6. Solo el ciclo de panel, con semilla nueva.

**Riesgos.**

- *Búsqueda encubierta.* Los criterios de elegibilidad (tope de tarifa, ventana) pueden afinarse para dejar fuera a quien falló en SN-9. Mitigación: los criterios se publican junto con el hash de la lista, y Eve comprueba que la lista no está filtrada por el resultado de SN-8 o SN-9. El test es el de más abajo, en Q6.
- *Sesgo de posición.* Quien cae pronto en el hash ocupa titular con más probabilidad, porque se para al completar roles. Es un sesgo aceptado de una parada prerregistrada, no una selección. Por eso el orden es un hash con la semilla comprometida, no una lista a mano y no un orden alfabético que alguien pueda poblar de proveedores preferidos.
- *Molienda de semilla.* Quien elige la semilla después de ver el orden puede colocar modelos. Por eso una semilla, comprometida antes de calcular el orden, sin relanzamiento.
- *Falsos cualificados.* Con exactitud por caso p e independencia, la tasa de falso pase es p⁶. A p = 0,9, ≈ 0,53; a p = 0,8, ≈ 0,26. Los casos de un mismo libro estarán correlacionados, así que la tasa real es peor que el modelo independiente. 6/6 no elimina falsos cualificados; los contiene mejor que 3/3. Hay que decirlo, no vender la vara como pureza.
- *Coste.* El esperado, con parada y p ≈ 0,7, es del orden de una docena de candidatos × 2 libros, cerca de SN-9, no de 0,55 $. El tope es cola. Si el prefijo asequible queda entre 16 y 20 y p cae a 0,6, la probabilidad de no llegar a 8 deja de ser despreciable (a n = 16 y p = 0,6, del orden de un 15 %). Por eso la condición de apertura y el criterio de retirada de más abajo.
- *Si la puerta vuelve a fallar.* El instrumento muere, y debe morir. Una muerte con esta regla es la regla funcionando. Dos muertes seguidas con prefijo ≥ 16 y libros nuevos ya no son un problema de tamaño: el pool no lee este material. Seguir alargando la escalera en un tercer ciclo sería la búsqueda que la regla existe para impedir. Ahí el producto honesto es que la cadena no se evalúa, no una vara más baja.

---

## Propuesta B — la misma, sin rescate

Idéntica a A en universo, orden, prefijo, tope 0,55 $, condición de apertura ≥ 16, libros nuevos, 6/6, parada al tener 6 titulares + 2 suplentes, tope de 2 titulares por proveedor, cierre al agotar.

Diferencia: no hay reintento. Una respuesta vacía o no parseable es no-cualificación, igual que una lectura incorrecta. Todos los cualificados lo son en primera llamada y pueden ser titulares o suplentes según el orden y el tope de proveedor.

- **(a)** Igual de limpia que A, y más simple de auditar: no hay una segunda extracción que alguien pueda redescribir como transporte.
- **(b)** No rebaja nada. Ligeramente más estricta que el propio juicio, que sí distingue las dos clases.
- **(c)** Cabe mejor en 0,55 $, porque el peor caso por candidato son 2 llamadas, no 4. El prefijo asequible es más largo.
- **(d)** No toca el mecanismo.

**Riesgos.** A la tasa observada (~7 % no parseable; en SN-9, 1 de 20, y glm-4.6 fue exacto en el otro libro), se descarta a lectores por un fallo que el juicio no trataría como lectura. Con p efectiva un poco menor, el mismo prefijo falla más a menudo. El sesgo de selección se invierte: se prefieren modelos estables de formato, no necesariamente los que leen mejor. Si la puerta muere por uno o dos no-parseables que habrían sido exactos en un reintento, la regla habrá confundido transporte con lectura, que es el defecto que A intenta no heredar. Aun así, morir así es preferible a reintentar una respuesta incorrecta.

La elijo segunda porque el coste de ese defecto es real y el aparato ya tiene la tipificación. No la elijo primera porque el reintento, mal acotado, es una segunda extracción a temperatura 0, y la inestabilidad por llamada está documentada incluso a temperatura 0.

---

## Propuesta C — no correr

Si no se pueden generar libros nuevos y hacer que Eve los revise antes de la primera llamada, SN-10 no se cualifica sobre los libros de SN-9 con candidatos ya medidos. A temperatura 0 esa re-cualificación es casi determinista: no mide, repite. Correrla para «completar el panel» con una lista alargada a sabiendas de quién pasó es la selección a posteriori, un ciclo antes.

Esto no es una escalera. Es la condición bajo la cual A y B no deben ejecutarse.

- **(a)** La única opción que no puede convertirse en búsqueda, porque no hay llamadas.
- **(b)** No certifica nada, y no finge certificar.
- **(c)** Coste 0.
- **(d)** No toca el mecanismo. El APTO de SN-9 sigue vigente para un ciclo que sí tenga libros nuevos.

**Riesgo.** La cadena se retrasa. Ese retraso es más barato que un pase ceremonial. Cuántas veces puede morir así: las que hagan falta hasta tener libros nuevos auditables. Morir por no medir no desgasta la regla; desgasta la prisa.

---

## Lo que no propongo

Un libro único a 3/3, o un segundo libro diagnóstico sin efecto de puerta. Con exactitud por caso p, se supera 3/3 con probabilidad p³ y 6/6 con p⁶. A p = 0,9, 0,73 frente a 0,53. A p = 0,8, 0,51 frente a 0,26: se cualifica a un lector que en el juicio, muerte a muerte, falla una de cada cinco. El juicio sigue exigiendo exactitud bajo 5/6. Bajar la cualificación no deja la señal quieta: mete en el panel a quien el examen ya no ha filtrado, y el pase del instrumento empieza a depender de qué muertes le toquen a un lector flojo. Eso es rebajar lo que un pase certifica. Contra (b). El problema de SN-9 fue el tamaño de la escalera, no la dureza del set. No se arregla un problema de moneda debilitando el examen.

Tampoco una lista a mano de «los que ya pasaron, más unos cuantos». Eso es Q6, y está del lado prohibido.

---

## Juicios expresos

**Q1 — parada al octavo.** Legítima, con una condición que la auditora ya escribió: escalera, orden, presupuesto y regla de parada fijados antes de la primera llamada, y cierre declarado si se agota. Ella prohibió mover la lista después de saber que falta uno, y usar el margen de gasto como bolsa. No prohibió una parada secuencial prerregistrada; la exigió como formato del siguiente intento.

La parada convierte la composición del panel en función del resultado. Eso es correcto: cualificar es seleccionar. Lo que no puede ser función del resultado es la regla. «Los 6 primeros cualificados en el orden congelado, y los 2 siguientes» es una regla. «Seguir hasta que salgan 8» después de haber visto que con 10 hay 7, no lo es. El sesgo que sí compra la parada es de posición: los no llamados no entran, y quien cae pronto en el orden tiene más probabilidad de ser titular. Por eso el orden tiene que ser mecánico y no puede codificar la probabilidad de pase medida en esta familia.

La parada por cabezas («al octavo cualificado») es peor que la parada por roles de A, si existe rescate o tope de proveedor: se puede llegar a 8 cuerpos y no tener 6 titulares asignables. La regla que se prerregistra es la de roles. Si no hay rescate ni tope, coinciden.

**Q2 — el set.** Se mantiene 6/6, en instancias nuevas. No se reduce y no se parte en puerta más diagnóstico. Argumento arriba: p³ contra p⁶, y el juicio no perdona la muerte que la cualificación dejó de examinar. Lo que el examen certifica, si se mantiene, es que el juez recuperó el conjunto exacto en todas las muertes de ambas familias de trampa, una vez, en libros que no había visto. Eso sigue siendo menos que el juicio (una sola pasada, sin la presión del 5/6 sobre tres muertes de corrida sellada), pero no es menos que SN-9. Reestructurar a 3/3 certificaría menos que SN-9. No es la misma señal.

**Q3 — rescate de formato.** Sí, uno, solo ante la clase «sin respuesta», mismo prompt, nunca ante parseable incorrecta. Los rescatados solo pueden ser suplentes, y no se les asciende si faltan titulares. Es distinguir transporte de lectura solo mientras el disparador sea la misma clase tipada que R2 y la respuesta incorrecta no se reintente. Se convierte en «reintentar hasta pasar» en cuanto el reintento vale para una respuesta parseable, hay más de uno, o el rescatado puede ser titular: a temperatura 0 la segunda llamada de un modelo inestable es una segunda extracción de lectura, no un acuse de recibo. El banquillo existe para absorber esa inestabilidad. El asiento del que depende el 5/6, no.

**Q4 — profundidad.** 6+2 se sostiene por derivación, no por herencia, y solo para fallos idiosincráticos. Con q ≈ 0,07 independiente, P(≥1 fallo en 6) ≈ 0,35, P(≥2) ≈ 0,06, P(≥3) por debajo de 0,01. Dos suplentes cubren el caso observado. SN-7 y SN-8 no usaron el banquillo; SN-5 sí se quedó en un panel de 5, y con denominador fijo eso fue fatal. El banquillo no está de adorno: hay un juicio en la familia que murió por un hueco.

Esas tasas no capturan la caída de un proveedor entero. Si tres titulares comparten proveedor, q deja de ser independiente y 2 suplentes no alcanzan. Por eso el tope de 2 titulares por proveedor, prerregistrado, no un banquillo de 4. Subir la exigencia a 6+4 recrea la moneda en la cualificación para proteger un riesgo que se trata mejor diversificando. 6+3 sería el máximo que añadiría, y solo en un ciclo nuevo si un ejercicio previo muestra no-parseable concentrado; no es el diseño por defecto.

**Q5 — los consultados como jueces.** La exclusión se mantiene en SN-10. La independencia aquí no es ceremonial, pero tampoco es la que parece. El juez no puntúa el diseño: recupera hechos de un material anonimizado contra una verdad que no conoce. El conflicto real es otro: esta consulta divulga la taxonomía de trampas y la regla del examen. Quien la ha leído sabe qué está construido para confundirle. Eso es una ventaja informativa sobre libros nuevos de las mismas clases, no una contaminación de la verdad de terreno, y basta para no sentar a esos cuatro en este ciclo.

El cortafuegos que sí compraría validez hacia adelante: quien es consultado sobre la pregunta de panel de un ciclo no juzga ese ciclo. No hace falta una exclusión perpetua. Cuesta banquillo. El coste se acepta en SN-10 porque el documento que lo causa es este. Reabrir la exclusión en un ciclo que no les consulte la pregunta de panel es legítimo; reabrirla en SN-10 no lo es.

**Q6 — resultados previos.** No pueden informar el orden ni la composición. La línea no es «¿el dato es público?». Es esta: un prior es legítimo si se habría elegido igual aunque SN-8 y SN-9 hubieran producido la lista de pases contraria. Un benchmark externo, congelado antes del ciclo y no derivado de las cualificaciones de esta familia, pasa ese test. «Pasó SN-9», «falló por formato», «en SN-8 iba justo» no lo pasan. Usarlos para poner primero a los conocidos, o para excluir a los que fallaron, o para alargar la lista justo por el hueco que ya se vio, es la selección que la auditora prohibió, desplazada un ciclo. Que el dato sea público obliga a publicarlo, no autoriza a usarlo como función de orden.

**Q7 — libros.** Nuevos, mismas clases, semillas nuevas, mismo aparato, revisión de Eve antes de la primera llamada. Reusar los de SN-9 con candidatos repetidos a temperatura 0 no mide: reproduce un resultado ya conocido, y cualquier escalera que los incluya nace sabiendo quién pasa. Lo que se pierde al no reusar es la revisión byte a byte ya hecha y la comparabilidad numérica con SN-9. No se pierde la auditoría: la condición de Eve para el siguiente intento ya incluye revisión de preparación. Se desplaza, no se omite. Si esa revisión no puede hacerse al mismo estándar, se aplica la propuesta C. No se corre una repetición y se la llama medición.

---

## Qué me haría retirar A antes de congelarla

Un ejercicio previo, con libros distintos de los de cualificación, semillas distintas, y con la prohibición explícita de usar sus resultados para componer u ordenar la escalera. Solo puede servir para aceptar o retirar el diseño entero.

1. Si en al menos 8 modelos del universo, tomados por la misma función de orden, la exactitud por caso es < 0,85, entonces p⁶ cae por debajo de ~0,38 y un prefijo de 16–24 puede no comprar más que otra moneda. Se retira A antes de congelar. No se alarga la escalera después de ver la cualificación, y no se baja a 3/3 para salvarla.
2. Si la tasa de no-parseable en ese ejercicio es > 15 % y se concentra en pocos proveedores, 6+2 más el tope de proveedor no cubre el juicio. Se retira y, en un ciclo nuevo, se prerregistra otra profundidad. No se improvisa dentro de la corrida.
3. Si el prefijo asequible dentro de 0,55 $ tiene longitud < 16, A no abre. Subir el tope es un ciclo nuevo, con la cifra justificada antes, no un margen que se descubre a mitad de escalera.
4. Si Eve no puede revisar los libros nuevos con el estándar de SN-9 antes de la primera llamada, se retira la parte de libros nuevos y no se sustituye por reuso. Se aplica C.

Ninguno de esos datos es un resultado de cualificación de SN-10. Usarlos después de la primera llamada de cualificación para cambiar tamaño, orden, vara o rescate volvería a ser la búsqueda que cerró SN-9.