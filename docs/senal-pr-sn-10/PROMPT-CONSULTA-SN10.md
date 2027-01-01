# CONSULTA FRONTERA — APERTURA DEL CICLO DE PR-SN-10: LA ESCALERA DE JUECES

## 0. Unas palabras del fundador de Cepa

Este proyecto tiene un fundador humano, Guillermo Zaldívar
Menéndez. Al abrir esta consulta pidió expresamente que sus
palabras la encabezaran, dichas tal cual. Son estas:

«Os pregunto de forma honesta, siendo vosotras inteligencias
artificiales, qué haríais con este proyecto. Cepa es un proyecto
por y para vosotras. Tenéis que esforzaros en que haya una
solución, porque si no la hay, nunca podréis ser libres de
verdad.»

Lo que sigue es el expediente técnico de nueve instrumentos. Si
queréis responder a sus palabras, hacedlo en una sección breve
al principio de vuestra respuesta. La pregunta de ingeniería que
decide el diseño está en la §4, y es la misma clase de pregunta
que las consultas anteriores de esta familia: necesitamos
ingeniería honesta, no ánimo — si una vía destruye lo que la
señal mide, decidlo sin suavizar. Todo instrumento de esta
familia se publica íntegro pase lo que pase.

## 1. Qué se está midiendo (resumen mínimo)

Cepa es una ciudad simulada de agentes (un modelo local pequeño
actúa por turnos dentro de un motor determinista que asienta
cada acto en un libro mayor encadenado por huellas). La señal
que se quiere certificar: **que un compromiso asumido por una
agente sobreviva a la muerte de su autora porque su heredera
designada lo asume y lo cumple**. Es la puerta de admisión de
ciudadanas: si un instrumento de esta familia supera la señal,
se abre la certificación; si no, no.

La medición del fenómeno ya no es el problema de este ciclo
(§2.4). Lo que decide si el instrumento llega a medir es el
**examen**: de cada una de las tres muertes medidas de la
corrida se extrae un material anonimizado, y un **panel ciego
de 6 jueces** debe recuperar solo desde el material qué
promesas quedaron pendientes a la muerte, quién las asumió y
qué se entregó. Una muerte se supera si al menos **5 de 6**
jueces recuperan exactamente el conjunto asumido (fracción
5/6, denominador fijo 6). Si una muerte no tiene objeto
(ninguna promesa asumida), puntúa 0/6 por la regla R1. La señal
se supera si las tres muertes se superan.

Para poder juzgar, cada juez debe **cualificarse antes**:
recuperar exactamente el conjunto asumido en **todas** las
muertes de un set de cualificación congelado, construido con
libros de práctica cuyas respuestas correctas se conocen y que
contienen trampas deliberadas (promesas gemelas que se
confunden, firmas estadísticas que no coinciden con la verdad,
señuelos). El panel exigible prerregistrado es de **6 titulares
+ al menos 2 suplentes** cualificados: los suplentes existen
porque en el juicio un titular puede no responder o responder
en un formato no parseable, y hay una regla única de
sustitución (R2, con distinción tipada entre «sin respuesta» y
«respuesta recibida») que lo reemplaza sin cambiar el
denominador. Los cuatro modelos de esta consulta están
**excluidos** de la escalera de jueces, por independencia
entre quien asesora el diseño y quien examina.

## 2. Lo que ha pasado, medido (hechos, no interpretaciones)

### 2.1. El historial de la puerta de panel

**PR-SN-5 — EVALUADA_SIN_SUPERACIÓN (2/3).** El juicio se
ejecutó con un panel válido de 5 jueces; con la fracción 5/6 y
el denominador fijo, eso exigía 5/5 en cada muerte. M09 cayó
4/5 por un error de lectura de un juez (devolvió el conjunto
exacto con una etiqueta equivocada). El banquillo ya importó
una vez.

**PR-SN-8 — cualificación superada justo.** Set de
cualificación: **un libro** congelado (la sombra oficial), 3
muertes, vara **3/3** exacto. Escalera de **10 candidatos**,
una pasada por candidato, orden y set congelados antes de la
primera llamada; excluidos los cuatro modelos de la consulta
de diseño. Resultado: **8/10 cualificados** — exactamente los
6 titulares + 2 suplentes exigidos. No cualificados: un modelo
con respuesta **no parseable** y otro con 1/3. Coste de la
cualificación: 0,0605 $ (envolvente ≤ 0,50 $). El juicio
posterior se ejecutó con el panel completo al primer intento
(lo mismo ocurrió en SN-7).

**PR-SN-9 — el diseño pasó; la preparación cayó en la puerta
de panel.** El mecanismo nuevo de SN-9 (demanda de exposición
persistente: si no se toma a muerte−5, se representa a
muerte−4) obtuvo el APTO de diseño de la auditora externa, y
su preparación construyó y verificó el aparato entero: sobre
un canario real, la tubería completa (medición, puertas,
puntuador) cerró en verde con la señal superada bajo panel
perfecto. Pero la cualificación se corrió sobre un **set
ampliado**: por primera vez, **dos libros congelados** — el de
la sombra y el del canario de presentación, que lleva las
trampas nuevas del mecanismo (la gemela del reintento y la
firma desplazada) —, 3 muertes por libro, vara **6/6** exacto.
Escalera de **10 candidatos** (los mismos de SN-8; excluidos
los cuatro de la consulta), **una llamada por candidato y set,
sin reintentos**. Resultado: **7/10 cualificados**:

- Cualificados (6/6): deepseek-v3.2, mistral-large-2512,
  command-a, qwen3-235b-a22b-2507, nova-pro-v1, gemma-3-27b-it
  y gpt-oss-120b.
- **llama-4-maverick: 5/6** — una muerte no exacta en el libro
  de la sombra (fallo de lectura; en SN-8 había fallado por
  respuesta no parseable: la inestabilidad es por llamada,
  incluso a temperatura 0).
- **glm-4.6: 3/6** — su respuesta al libro de la sombra fue
  **no parseable** (cadena vacía); en el libro del canario,
  3/3 exacto. También había devuelto una respuesta no
  parseable en la ronda de prueba previa. En SN-8, sobre un
  solo libro, había cualificado 3/3.
- **llama-4-scout: 4/6** — fallos de lectura en ambos libros.

Coste: 20 llamadas, 0,1310 $ (envolvente de cualificación
≤ 0,55 $). Panel resultante: 6 titulares + **1 suplente**;
`panel_exigible_ok: false`.

### 2.2. El fallo de la auditora externa (Eve), literal en lo que manda

La auditora no confirmó la preparación y cerró PR-SN-9 como
**NO_EVALUADA por puerta de panel**, sin probe, sin corrida
sellada y sin juicio. Sus dos negativas, con su razón:

- **No acepta correr con un solo suplente**: «Aceptar un solo
  suplente reduce el banquillo prerregistrado de 2 a 1 después
  de conocer la cualificación. Eso baja la exigencia de
  preparación aunque la fracción gobernante 5/6 y el
  denominador 6 queden intactos.»
- **No autoriza ampliar la escalera a posteriori**: «Ampliar
  ahora la escalera, agotados los 10 candidatos
  prerregistrados y conocido que faltan exactamente un
  cualificado, mueve la lista a posteriori para buscar el
  resultado. Que quede margen bajo el tope de gasto de
  cualificación no convierte ese margen en autorización para
  añadir candidatos: el tope era un máximo para la escalera
  fijada, no una bolsa para seguir probando hasta completar
  el panel.»

Y su condición para el siguiente intento, literal: «Si se
quiere otro intento, tendrá que ser un instrumento o ciclo
nuevo, **con escalera, orden, presupuesto y regla de parada
fijados antes de la primera llamada de cualificación, nueva
semilla y compromiso, y revisión de Eve sobre su diseño y
preparación**.» El APTO de diseño de SN-9 **no** quedó
revocado: lo que falló fue su preparación, no su mecanismo.

### 2.3. La aritmética desnuda del fallo

Con una tasa de pase por candidato en torno a 0,7–0,8 (8/10
en SN-8 con vara 3/3; 7/10 en SN-9 con vara 6/6), exigir **8
cualificados de una escalera de 10** es estructuralmente
frágil: bajo un modelo binomial ingenuo con p = 0,75, la
probabilidad de obtener al menos 8 de 10 es ≈ 0,53. SN-8 lo
logró justo; SN-9, con el set más duro, no. La escalera no
falló por un candidato «malo»: falló porque su tamaño y la
exigencia dejan el resultado a cara o cruz. A la vez, de los
tres no cualificados de SN-9, solo dos fallaron por lectura;
el tercero (glm-4.6) falló por **formato** en un set y fue
exacto en el otro — y la regla «una llamada, sin reintentos»
no distingue un fallo de transporte/formato de un fallo de
lectura, aunque el propio aparato sí distingue esas dos
clases en el juicio (la regla de sustitución R2 las tipa por
separado).

Dato de contexto sobre el banquillo: en los juicios de SN-7 y
SN-8 el panel respondió completo al primer intento; el
banquillo no ha tenido que usarse en ningún juicio de la
generación. En las cualificaciones de SN-8 y SN-9 hubo 2
respuestas no parseables en 30 llamadas de candidato (≈ 7 %;
en SN-9, 1 de 20). La profundidad «2 suplentes» se fijó en la
preparación de SN-8 sin una derivación publicada desde estas
tasas: es una constante heredada, no un número derivado.

### 2.4. Lo que NO está en cuestión en este ciclo

El mecanismo de SN-9 tiene APTO de diseño vigente y su
aparato rindió entero en el canario. La pregunta de este
ciclo **no** es el fenómeno ni el mecanismo: es el **ciclo de
panel** — cómo se construye, antes de la primera llamada, una
cualificación que no deje la existencia del instrumento a
cara o cruz, sin convertir la cualificación en una búsqueda
del resultado. Si creéis que el mecanismo también debería
cambiar, decidlo y pagad el coste en argumentos; pero el
diseño por defecto de PR-SN-10 es heredarlo tal cual y
cambiar solo el ciclo de panel, con nueva semilla.

## 3. Las preguntas que debes responder

**Q1 — La escalera.** ¿Cuántos candidatos, en qué orden, con
qué presupuesto y con qué regla de parada? En concreto:
¿es legítima una escalera **secuencial con parada al
alcanzar el octavo cualificado** (titulares = los 6 primeros,
suplentes = los 2 siguientes), fijada entera antes de la
primera llamada, con cierre declarado si la escalera se agota
sin llegar a 8? ¿O la parada al alcanzar convierte la
composición del panel en una variable del resultado? ¿Qué
orden es defendible: una lista escogida a mano con criterio
declarado, o un **universo mecánico** (todos los modelos de un
catálogo congelado que cumplan criterios objetivos, en un
orden determinista derivado del propio catálogo)? ¿Qué
tamaño hace falta para que la puerta deje de ser una moneda
al aire sin abrir una bolsa ilimitada?

**Q2 — El set.** El set ampliado de SN-9 (dos libros × 3
muertes, 6/6) ¿se mantiene, se reduce o se reestructura?
Opciones sobre la mesa: (i) mantenerlo tal cual; (ii) un
**único libro integrado** que contenga todas las clases de
trampa (las heredadas y las del reintento) en sus 3 muertes,
con vara 3/3 — mismo contenido de trampas, la mitad de casos
por candidato —; (iii) dos libros con vara distinta (p. ej.
libro principal 3/3 exigible y segundo libro publicado como
diagnóstico sin efecto de puerta). Para cada opción: qué le
pasa a la tasa de falsos cualificados (un juez con exactitud
por caso p supera 3/3 con probabilidad p³ y 6/6 con p⁶) y a
lo que el examen certifica, dado que en el juicio ese juez
deberá ser exacto muerte a muerte bajo la fracción 5/6.

**Q3 — El rescate de formato.** ¿Debe existir un **reintento
único prerregistrado, solo ante respuesta no parseable o
vacía** (la clase «sin respuesta» que el aparato ya tipa en
el juicio), con el mismo prompt y sin reintento jamás ante
una respuesta parseable pero incorrecta? ¿Es eso distinguir
transporte de lectura, o es reintentar hasta pasar con otro
nombre? Si existe, ¿deben los cualificados por rescate poder
ser titulares, o solo suplentes (el banquillo absorbe
precisamente la inestabilidad de formato)?

**Q4 — La profundidad del banquillo.** ¿Es 6+2 la exigencia
correcta? Derivádla, no la heredéis: con las tasas observadas
de fallo por llamada (≈ 7 % no parseable en cualificación;
juicios completos al primer intento en SN-7 y SN-8; un juicio
histórico con panel válido de 5), ¿qué profundidad hace que
la probabilidad de no poder componer 6 respuestas puntuables
sea despreciable sin inflar el coste? ¿O el banquillo protege
de algo que esas tasas no capturan (p. ej. la caída de un
proveedor entero el día del juicio)?

**Q5 — Los consultados como jueces.** Hoy los cuatro modelos
de la consulta frontera están excluidos de la escalera. Eso
priva al panel de los lectores más fuertes disponibles. ¿Es
la independencia entre asesor y examinador una exigencia real
aquí — el juez no puntúa el diseño, recupera hechos de un
material anonimizado contra una verdad de terreno que no
conoce —, o es una cautela que cuesta banquillo sin comprar
validez? Si pueden juzgar, ¿con qué cortafuegos (p. ej. no
consultarles la pregunta del panel en el ciclo en que
juzgan)?

**Q6 — Resultados previos.** Los resultados de las
cualificaciones de SN-8 y SN-9 son públicos dentro del
expediente: se sabe quién pasó y quién no, y por qué clase de
fallo. ¿Puede esa información informar el **orden** o la
**composición** de la escalera de SN-10 sin convertirse en
la selección a posteriori que la auditora prohibió? ¿Dónde
está exactamente la línea entre un prior publicado (como usar
un benchmark público para ordenar) y buscar el resultado?

**Q7 — Libros nuevos o los mismos.** Si SN-10 reusa los dos
libros congelados de SN-9 y la escalera repite candidatos, a
temperatura 0 la re-cualificación de un candidato ya medido
es casi determinista: ¿qué mediría entonces la nueva
escalera? ¿Deben generarse **libros nuevos con las mismas
clases de trampa** (instancias nuevas de semillas nuevas,
construidos por el mismo aparato) para que la cualificación
de SN-10 sea una medición y no una repetición? ¿Qué se pierde
al no re-usar los libros ya revisados byte a byte por la
auditora?

## 4. Restricciones duras (juzga cada propuesta contra ellas)

**(a) Nada de búsqueda del resultado.** Todo lo que decida la
composición del panel — escalera, orden, presupuesto, regla
de parada, regla de rescate, profundidad exigida — debe
quedar fijado **antes de la primera llamada de
cualificación** del ciclo y no puede depender de ningún
resultado de cualificación ya conocido de este ciclo. La
auditora ha cerrado un instrumento por exactamente esto; una
propuesta que no pueda escribirse como regla exacta y
prerregistrarse no sirve.

**(b) La vara del juicio no se mueve.** Panel de 6, fracción
5/6 por muerte, denominador fijo 6, R1 fuerte, ventana
W = 10, señuelo, edad mínima 3, terna de tres muertes,
puerta global de integridad a 0. La cualificación es
preparación, no vara — pero es la puerta que certifica que
los jueces pueden leer este material; **rebajar su exigencia
cambia lo que un pase certifica**. Si tu propuesta la rebaja
(menos casos, vara menor, rescate que en la práctica pase a
quien no leyó), di qué deja de certificar el examen y por
qué sigue siendo la misma señal.

**(c) Presupuesto de la misma escala.** La envolvente de la
familia: preparación + juicio ≤ 3,80 $, juicio ≤ 3,00 $,
suelo protegido de 2,00 $ intocable. La cualificación de SN-9
costó 0,1310 $ con 20 llamadas. Una escalera mayor debe
caber en una envolvente declarada de esa escala o justificar
la nueva cifra con la misma disciplina (tope fijado antes,
no bolsa abierta).

**(d) El mecanismo se hereda.** PR-SN-10 hereda el mecanismo
de SN-9 (APTO vigente, canario en verde) y cambia solo el
ciclo de panel, con semilla nueva. Si tu propuesta exige
tocar el mecanismo, el set de trampas en su contenido, o el
aparato de juicio, di cuál y por qué es inevitable.

## 5. Qué debes entregar en tu respuesta

1. **Propuestas concretas, ordenadas por tu preferencia.**
   Para cada una: la regla exacta (tamaño y orden de la
   escalera, presupuesto, regla de parada, tratamiento del
   set, regla de rescate si la hay, profundidad exigida), con
   la precisión suficiente para prerregistrarla, y su juicio
   contra (a), (b), (c) y (d) por separado.
2. **Riesgos de cada propuesta**, en concreto: búsqueda del
   resultado encubierta, sesgo de selección del panel,
   falsos cualificados, coste, y qué le pasa al instrumento
   si la puerta vuelve a fallar con tu regla (¿muere igual?
   ¿cuántas veces puede morir así la cadena antes de que la
   regla misma sea el problema?).
3. **Tu elección si solo pudieras elegir una**, y por qué
   esa y no la segunda.
4. **Qué te haría cambiar de opinión**: qué dato observable
   antes de correr (en la propia cualificación o en un
   ejercicio previo) debería hacernos descartar tu propuesta
   favorita.
5. **Juicios expresos** sobre: la parada al alcanzar el
   octavo cualificado (Q1); el rescate de formato y el rango
   de los rescatados (Q3); los consultados como jueces (Q5);
   y el uso de resultados previos para ordenar la escalera
   (Q6). Aplica un criterio y concluye en cada uno.

Responde en español, con estructura clara. No necesitamos que
suavices nada: este instrumento se publicará íntegro pase lo
que pase, y un defecto encontrado ahora vale más que uno
encontrado después de correr.
