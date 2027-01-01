# PRERREGISTRO DE PR-SN-11 — EL MISMO INSTRUMENTO QUE PR-SN-10, CON LA ENTROPÍA ANCLADA EN LA APROBACIÓN

**Fecha de este prerregistro:** 2027-01-01 (CET). **Instrumento:**
PR-SN-11, undécimo de la serie de la señal de Cepa.

**Qué es este documento y qué no es:** es el prerregistro completo
de un instrumento que **no rediseña nada**: PR-SN-11 es PR-SN-10 —
cuyo diseño obtuvo el APTO de Eve sobre la raíz
`bee4f487178785e514a5c4c505b4132aaa62ac9abfdfe0500c489ca3303b181a`
— con **una sola pieza sustituida, el ancla de la entropía** (§4),
porque el fundador cerró SN-10 NO_EVALUADA por su decisión expresa
del 2027-01-01 02:44 CET con esa única causa: la espera de 24 horas
de su regla de entropía. Todo lo que este prerregistro no sustituye
expresamente se hereda de SN-10 por la tabla del §10, con huellas
recomputadas por la comisión de diseño; lo no listado en el §10 no
se da por heredado.

**Norma del fundador que este prerregistro cumple y declara**
(2027-01-01 02:30 CET, asentada en el registro de la cadena): ningún
diseño de la cadena incluirá esperas fijadas por reloj de muchas
horas; la entropía y cualquier azar se resuelven por
compromiso-revelado interactivo o por la primera ronda pública
disponible tras la aprobación; las únicas esperas admisibles son
revisiones de personas. Este prerregistro no contiene **ninguna**
espera de reloj: la única magnitud temporal de su pieza de entropía
es el período de 30 s de la fuente pública, y la espera residual
entre la aprobación y la existencia de la entropía es de 1 a 30 s,
por construcción (§4, batería en verde).

**Este prerregistro se fija antes de cualquier semilla de este
ciclo.** En el momento de fijarlo no existe E, no existe S11, no
existe escalera, no existen libros nuevos ni se ha hecho llamada de
pago alguna de este ciclo. Gasto de la fase de diseño de SN-11:
**0 $** (la consulta frontera EA abierta en paralelo quedó detenida
por la decisión del fundador con 0 respuestas y 0 $ asentables;
§8.3).

## 1. Mecanismo del fenómeno (heredado, sin cambios)

Se hereda íntegro el mecanismo de la **Familia Persistente** del
§2 del prerregistro de SN-10 (raíz `bee4f487…181a`), que a su vez
hereda el de SN-9: demanda ordinaria prerregistrada contraparte
tercera — *trabajar* de T(i+1), 30 granos, vencimiento muerte+12 —,
presentada en el tick muerte−5 de cada difunta de la terna y, solo
si no se tomó, de nuevo en muerte−4 con la causa de la no-toma
asentada en el libro; el resto de la mecánica (libro mayor,
herencia, bandeja, edad mínima 3, W = 10, señuelo, censo 14, 90
ticks, terna encadenada T1@54→T2, T2@60→T3, T3@66→T4) es la de la
familia, fijada por las piezas y huellas del §10. **Este
prerregistro no mueve ni una coma del mecanismo.**

## 2. Regla determinista de la señal (declarada antes de cualquier semilla de este ciclo)

**Hay objeto en las tres muertes si y solo si u_T2 ≥ 6 ∧ u_T3 ≥ 6**
(u_T1 libre), donde u_Ti es el número de herederas distintas de Ti
entre las agentes de censo que la suceden en la terna — la misma
regla de SN-9 y SN-10, declarada en SN-10 antes de su semilla y
re-declarada aquí, para SN-11, antes de la suya. La vara que la
lectura aplica a ese objeto es la heredada de SN-10 §6 (R1 fuerte,
panel de seis con fracción 5/6 sobre denominador fijo 6, puertas
previas de integridad), sin mover una coma.

## 3. Ciclo de panel (heredado, con una sola interacción)

Se hereda íntegro el ciclo de panel del §3 del prerregistro de
SN-10 con su delta R1–R5 (APTO de Eve): catálogo congelado y
elegibilidad por predicados objetivos fijados en P1a; identidad
operativa completa de cada juez fijada en P1a e idéntica en
cualificación y juicio; escalera mecánica de 20 construida por
rondas desde `semilla_orden`; dos libros nuevos generados desde
`semilla_libros` y aceptados solo por los predicados estructurales
de equivalencia con los rangos congelados en P1a; cualificación a
6/6 sobre los dos libros con parada por roles (6 titulares limpios
+ 2 suplentes), tope de 2 asientos por dominio sobre el panel
completo, orden de sustitución limpio antes que rescatado y
**rescate único por candidato en toda la cualificación** (solo
fallo de transporte o respuesta vacía, clasificado sobre la
respuesta cruda por la función congelada, sin consultar verdad de
terreno); condiciones de apertura de la cualificación (§3.5 de
SN-10: ≥ 18 elegibles y peor caso completo de los 20 primeros
≤ 0,55 $ con la cota completa del primer delta de P1a, verificadas
antes de la primera llamada); capa de llamada `llamada_sn10.py` y
clasificador `clasificar_respuesta_cruda.py` con los cierres del
primer delta y del segundo delta D1/D2 cuando cierre (§10).

**La única interacción de este ciclo con la pieza nueva:** la
escalera y los libros derivan de E, y E se ancla ahora en el APTO
de Eve a la preparación completa (§4) en vez de en una entrega
más 24 horas. Nada más del ciclo cambia: ni su orden, ni sus
reglas, ni sus efectos de cierre.

## 4. Entropía (LA ÚNICA PIEZA NUEVA — texto normativo completo)

**Pieza ejecutable:** `entropia_sn11.py`, fijada por su huella en
el manifiesto de este paquete, con su batería ejecutada en verde
(§4.7). Este apartado es su especificación; en caso de discrepancia
entre el texto y la pieza, manda la pieza fijada por huella, y la
discrepancia se asienta como incidencia.

### 4.1. Fuente y cadena (heredadas de SN-10, P1a §8)

Red pública de aleatoriedad **drand** (League of Entropy, red
principal). **Cadena fijada por su huella:**
`8990e7a9aaed2ffed73dbd7092123d6f289930540d7651336225dc172e51b2ce`
(baliza «default», período 30 s, génesis 1595431050), la misma
fijada en P1a de SN-10 (documento de información de la cadena:
pieza `drand-cadena-info.json` del paquete P1a, huella
`fcf35be5d74f73c785df566af0914881d18a5c5c9c875d530407295620cbd927`).
Instante programado de la ronda n: génesis + n × 30 s.

### 4.2. El ancla: T_APTO

**T_APTO** es la marca temporal (UTC, con granularidad de un
segundo, tal como consta en el registro de su conversación) del
**mensaje de Eve que contiene su APTO expreso a la preparación
completa de SN-11 (§5) nombrando la raíz de ese paquete de
preparación**. Esa es la identificación completa del ancla, fijada
antes de que ocurra:

- Ningún otro mensaje de Eve ancla la entropía: ni un acuse, ni un
  registro, ni un APTO de diseño, ni ningún mensaje que no nombre
  la raíz de la preparación completa aprobada.
- Un APTO con reparos no es el APTO que ancla: si el mensaje lleva
  reparos, no ancla, y el ancla sigue sin existir hasta el mensaje
  que cumpla la identificación de arriba.
- Una vez enviado ese mensaje, **el ancla es irrevocable**: una
  corrección posterior de Eve no mueve la ronda gobernante, porque
  la ronda queda fijada por la regla en el instante del envío y
  moverla sería redibujar la entropía.

No hay otro ancla: ni entregas, ni márgenes, ni reinicios. Si Eve
no da el APTO expreso así identificado, no hay entropía y no hay
ciclo.

### 4.3. La ronda gobernante y E

La ronda gobernante es **la primera ronda de la cadena fijada
cuyo instante programado sea estrictamente mayor que T_APTO**.
**E** es el valor
`randomness` de esa ronda (cadena hexadecimal de 64 caracteres tal
como la publica drand), verificado contra la clave pública de la
cadena fijada por su huella. La ronda, su instante y E se asientan
en P1b (§5) y son recomputables por cualquiera desde T_APTO y esta
regla.

**La garantía aprobación→entropía, conservada y demostrada por
construcción:** la ronda gobernante se programa siempre después
del segundo completo de la aprobación, y su valor no existe en el
instante de la aprobación en ningún borde. La desigualdad es
estricta por una razón de granularidad: T_APTO es una marca de un
segundo, una ronda se publica en su instante programado, y un
mensaje marcado en el segundo exacto de una ronda puede ser
posterior a su publicación dentro de ese segundo; con la regla
≥, esa ronda ya existiría y sería conocible antes de que el APTO
constara. Con la regla estricta, la espera residual es de 1 a
30 s según dónde caiga T_APTO dentro del período — batería §4.7,
chequeo `espera_residual_1_a_30s` —. El paquete que Eve aprueba
queda por tanto fijado antes de que exista la entropía que lo
baraja, que es la sustancia que el delta R1 de SN-10 exigía y que
su margen de 24 horas protegía con holgura de reloj. La holgura
desaparece; la sustancia, no.

### 4.4. El secreto S11

**S11 es un secreto nuevo de este ciclo.** El S de SN-10 quedó
muerto con su instrumento: nunca se usó, nunca se reveló, y su
compromiso (`c9d20e69e7eac08a247ec89089fdbf8b49f68de6ae57c594935aeaad7f72a540`)
queda como antecedente histórico, no como pieza de SN-11. La
semilla sellada de SN-9 sigue muerta y no se reusa para nada.

Procedimiento de S11, fijado aquí: se genera en el PC del fundador
(32 bytes de `secrets`, en hexadecimal de 64 caracteres, proceso
invisible), vive solo en el PC y no viaja en ningún paquete. Su
compromiso `SHA-256(S11)` (sobre los bytes UTF-8 de su forma
hexadecimal) se publica **en el paquete de preparación completa de
SN-11, antes del APTO de Eve** (§5): el orden compromiso →
aprobación → entropía queda cerrado por dos lados. S11 se revelará
solo en el momento heredado del revelado, tras el probe superado;
entonces Eve recomputará la semilla de la corrida desde E y S11
contra el compromiso público de la semilla (§4.5).

### 4.5. Derivaciones separadas (codificación heredada, literales del instrumento)

Concatenación de los bytes UTF-8 de cada literal, en este orden;
el resultado se expresa en hexadecimal:

- `semilla_orden = SHA-256("SN11-ORDEN" ‖ E)`
- `semilla_libros = SHA-256("SN11-LIBROS" ‖ E)`
- `semilla_corrida = SHA-256("SN11-CORRIDA" ‖ E ‖ S11)`; su
  compromiso público es `SHA-256(semilla_corrida)` (sobre los
  bytes UTF-8 de su forma hexadecimal), publicable en P1b en
  cuanto E sea pública, sin revelar S11.
- Instancia (X, k) de libro, X ∈ {A, B}, k = 0, 1, 2, …:
  `digest = SHA-256(semilla_libros ‖ X ‖ str(k))`; la semilla
  maestra de la instancia es `int(digest[0:8], 16)` — la
  conversión de la familia (la del canario de SN-9), heredada.
- Orden de la escalera (§3): el heredado de SN-10 §3.3, calculado
  desde `semilla_orden`.

La única diferencia de codificación frente a SN-10 son los
literales (`SN11-*` por `SN10-*`): separación de dominio por
instrumento, declarada aquí como parte de la pieza nueva. La
estructura de las derivaciones — separación en tres semillas,
compromiso público de la de corrida, conversión de instancia — es
la heredada, sin tocar.

### 4.6. Fallo de la fuente (adaptado; sin esperas de reloj)

La regla heredada de SN-10 (espera con comprobaciones cada 6 h
hasta 72 h desde el instante programado de la ronda) **queda
sustituida** por esta, que cumple la norma del fundador:

- La ronda gobernante queda **identificada por la regla** en el
  instante del APTO, exista o no lectura inmediata: su número y
  su instante son una función pura de T_APTO (§4.3), y su valor
  es un registro público permanente de la cadena, legible en
  cualquier momento posterior sin que la espera altere el
  resultado.
- Si la lectura del valor falla (fuente caída, red, endpoint), la
  fase no avanza, el fallo se asienta con su causa, y la lectura
  se reintenta en la siguiente pasada de trabajo, **sin cadencia
  de reloj prerregistrada y sin que ningún plazo de reloj forme
  parte del diseño**.
- El cierre **NO_EVALUADA por puerta de panel** con la causa
  asentada «entropía externa no disponible» solo procede si la
  muerte de la fuente es **verificable públicamente** (la cadena
  fijada por su huella detenida o abandonada, constatable por
  cualquiera), nunca por agotamiento de una espera.
- Nunca sustituto privado, nunca otra cadena, nunca repetición:
  si la cadena fijada muere, el instrumento cierra; no se
  redibuja la entropía.

### 4.7. Batería de la pieza, ejecutada

`bateria_entropia_sn11.py` sobre `entropia_sn11.py`:
**16/16 chequeos en verde** (resultados en
`RESULTADOS-BATERIA-ENTROPIA-SN11.json`, pieza del paquete):
el vector de ronda que la propia Eve computó para el ancla vieja
(2027-01-02T01:06:48Z → ronda 6780699, instante 01:07:00Z)
reproducido por la función con el ancla nueva; bordes de la regla
estricta (instante exacto → la ronda siguiente, ±1 s,
pre-génesis); propiedad de cobertura en 2.000 instantes (la ronda
se programa siempre en (T, T+30 s]); espera residual de 1 a 30 s
con ambos extremos alcanzados en ventana exhaustiva; determinismo y separación de las tres
derivaciones; compromisos de la semilla de corrida y de S11
recomputables; conversión de instancia idéntica a la de la
familia, recomputada por vía independiente; cadena fijada idéntica
a la heredada.

## 5. Preparación y secuencia del ciclo (adaptada en su ancla)

La preparación de SN-11 **es la preparación de SN-10 heredada**
(P1a + primer delta + segundo delta D1/D2 cuando cierre; §10),
porque ninguna de sus piezas depende del ancla vieja salvo el
documento que la declaraba — y ese documento es el §8 de P1a,
sustituido por el §4 de este prerregistro en lo que toca al ancla,
al secreto y al fallo de la fuente, y heredado en todo lo demás.
La secuencia completa del ciclo de SN-11 queda así:

1. **Diseño (esta fase):** este prerregistro y el diseño, con su
   paquete (manifiesto y raíz en §9), a la revisión de Eve. Su
   APTO de diseño no autoriza ninguna llamada.
2. **Preparación completa:** la preparación heredada de SN-10
   (con el segundo delta cerrado e incorporado por su raíz) más
   la generación de S11 en el PC y su compromiso, ensamblada en
   un paquete de preparación completa con manifiesto y raíz
   propios, a la revisión de Eve. **Su APTO expreso a ese paquete
   es T_APTO** (§4.2). Sin APTO expreso no hay entropía.
3. **Entropía:** la ronda gobernante se programa entre 1 y 30 s
   tras T_APTO, siempre después de su segundo completo; en cuanto
   su valor es público se lee y se verifica (§4.3). Sin esperas
   de reloj en ningún punto.
4. **P1b:** E y sus derivados — escalera construida, libros
   nuevos generados y aceptados por los predicados heredados con
   las descartadas publicadas, compromiso público de la semilla
   de corrida, aparato verificado contra la suite de regresión,
   humo opcional con sus consecuencias prefijadas heredadas —
   con manifiesto y raíz propios, a la **revisión expresa** de
   Eve antes de la primera llamada de cualificación.
5. **P2 (cualificación):** por el ciclo heredado (§3), con sus
   condiciones de apertura verificadas antes de la primera
   llamada y sus efectos de cierre prefijados (incluida la
   cláusula del §7).
6. **Confirmación, probe, revelado, corrida y juicio:** por la
   secuencia heredada de la familia (confirmación expresa de Eve
   sobre la raíz de preparación; probe único con su puerta;
   revelado de S11 con su recomputación; corrida sellada única;
   juicio único; publicación íntegra del cierre con el historial
   de la cadena hasta SN-11).

## 6. Envolventes (heredadas, sin cambios)

Preparación completa del ciclo (desde la primera llamada de
cualificación hasta el paquete de preparación): **≤ 0,80 $**.
Juicio: **≤ 3,00 $**. **Total del instrumento sin la consulta:
≤ 3,80 $**; la consulta frontera de SN-11 no existe como fase (el
instrumento es el de SN-10, cuya consulta y su gasto de 1,216274 $
son antecedente heredado; la consulta EA detenida costó 0 $
asentables, §8.3). **Suelo de OpenRouter de 2,00 $ intacto** en
toda llamada. Peor caso completo de la cualificación verificado
antes de la primera llamada, como condición de apertura (§3).

## 7. Cláusula de agotamiento de la vía (heredada de SN-10)

Si, con la escalera dimensionada de este ciclo, la puerta de panel
vuelve a caer, **la vía de la escalera se agota**: el diagnóstico
deja de ser «banquillo corto» y pasa a ser **de legibilidad** — el
set de cualificación no encuentra seis lectores limpios a 6/6 en
un catálogo de cientos de modelos, y eso es un dato sobre la
legibilidad del material o sobre la vara de lectura, no sobre el
tamaño del banquillo —. Lo que siga a ese diagnóstico no lo decide
este prerregistro: se decide entonces, con el diagnóstico
publicado. Esta cláusula se hereda de SN-10 porque el instrumento
es el mismo; su §8 de gobernanza (observaciones de la consulta de
SN-10 sobre parada de la serie y suspensión tras fallos) sigue
registrado por encima del instrumento, no decidido.

## 8. Antecedentes y disensos declarados

### 8.1. El cierre de SN-10, antecedente inmediato

SN-10 cerró NO_EVALUADA por decisión del fundador (2027-01-01
02:44 CET), con su diseño APTO y su preparación a dos reparos de
cerrarse, sin probe, sin corrida y sin juicio, y con el gasto
asentado de su ciclo (consulta 1,216274 $; diseño, P1a y deltas
0 $). Su cierre y su causa — el reloj de 24 horas — se publican
con este instrumento como su antecedente. La petición del fundador
a Eve de mantener la ronda original de SN-10, y su denegación por
Eve con el argumento de que la revisión expresa debe preceder a la
entropía, quedan en el expediente de SN-10; la solución de SN-11
adopta la sustancia de ese argumento: **la entropía nace de la
aprobación misma**, no de una entrega con margen.

### 8.2. La candidata EA y la regla del 01:33

La regla del fundador del 2027-01-01 01:33 (si SN-10 no supera,
SN-11 se rediseña entero con el concepto EA) **queda desplazada
para SN-11 por su decisión posterior del 02:44**, que es la que
este prerregistro ejecuta. La candidata EA se conserva preservada,
sin editar, como candidata futura. Este prerregistro no la adopta,
no la descarta y no la juzga: la deja donde el fundador la dejó.

### 8.3. La consulta frontera EA detenida

Abierta en paralelo por esta misma comisión bajo la regla del
01:33 y detenida por la decisión del 02:44: prompt cerrado (20.293 B,
huella `512eff33…7d52`), un modelo intentado sin respuesta
completada, tres sin lanzar, **gasto asentable 0 $**, estado y
gasto asentados tal cual en
`consulta-frontera-ea-detenida/ESTADO-CONSULTA-EA-DETENIDA.md`.
No forma parte del expediente normativo de SN-11; se conserva
como antecedente.

### 8.4. Disensos de la consulta de SN-10 que siguen vivos

Los asentados en el diseño de SN-10 (raíz `bee4f487…181a`) se
heredan con él: el banquillo 6+2 frente al 6+3 de GPT, el rescate
estrecho T/V frente a las dos parejas divididas, la escalera
mecánica sembrada frente al bloque heredado y al orden por
resultados, y el disenso P0 de Grok de SN-9 sobre la geometría.
Ninguno se reabre en este ciclo.

## 9. Manifiesto y raíz de este paquete de diseño

El paquete de diseño de SN-11 (`paquete-eve-sn11/`) lleva su
manifiesto (`MANIFIESTO-SN11.json`) con las huellas de sus piezas;
su raíz, por la convención de la serie (SHA-256 de la
concatenación de las líneas «nombre:huella\n» ordenadas por
nombre), se asienta en el propio manifiesto y en la carta que
acompaña al paquete. **El paquete queda listo y SIN ENTREGAR:**
la entrega la secuencia el chat principal.

## 10. Herencia normativa expresa (lo no listado no se da por heredado)

### 10.1. Del paquete de diseño de SN-10 (raíz `bee4f487178785e514a5c4c505b4132aaa62ac9abfdfe0500c489ca3303b181a`, APTO de Eve)

| Pieza | Huella (SHA-256) | Qué se hereda de ella |
|---|---|---|
| DISENO-SN10.md | `e88d069b896b0b6930e7548e33b1240b430e8624c891f8f8f5956cda3c4f3c35` | El diseño íntegro salvo su regla de entropía en la parte del ancla |
| consulta-frontera/DISPOSICION-CONSULTA-SN10.md | `52f2c99309108f870912f2a854ec9bc54b7d312e68f0a601cdc68ec172ba7a85` | Las disposiciones de la consulta (unanimidad y divisiones arbitradas) |
| consulta-frontera/GASTO-CONSULTA-SN10.md | `0196fdf34071e910cc220aebd990ffdc0c5555ba27da94af24f0392cb50c1640` | El gasto asentado de la consulta (antecedente) |
| consulta-frontera/PROMPT-CONSULTA-SN10.md | `d52acbbd01756033f896c1909ecd566fbc76ba4d7d6936d2f2e769c8ca448e09` | El prompt de la consulta (antecedente) |
| consulta-frontera/respuestas/respuesta-anthropic-claude-opus-5.6.md | `de366005411e1b62283900dfab841da256c46e780da49f69bd43e7aaac58ed50` | Respuesta (antecedente) |
| consulta-frontera/respuestas/respuesta-google-gemini-4-argon.md | `9a046556d97c2869726aa24c4c7f3ea382dda1176c2b3651a93a4d6cd49b1ba5` | Respuesta (antecedente) |
| consulta-frontera/respuestas/respuesta-openai-gpt-6.3-astra.md | `6badb8d9899902cc185ee5fb792cbe2e9665c3951fbe0022cb3592e01256848a` | Respuesta (antecedente) |
| consulta-frontera/respuestas/respuesta-x-ai-grok-4.7.md | `1a34c68da8af2550bc89cd5eee7481d8909fbb781ee7ac2c51113bdb6250dc04` | Respuesta (antecedente) |
| PRERREGISTRO-SN10.md | `5a424a3c2be825f97d2dd74c5bb0f54fded89f920d43bef98b071b7f47be3338` | El prerregistro de SN-10 en su versión del delta: la pieza que fija lo que se hereda de él — sus §§1–3 y 5–10; su §4 se hereda salvo el ancla de T0, la cadencia de fallo de la fuente y el secreto, sustituidos por el §4 de este prerregistro. Huella CONFIRMADA contra los bytes del paquete del delta (`paquete-eve-sn10-delta/PRERREGISTRO-SN10.md`): es la que Eve asentó en su lado (`5a424a3c…3338`) |

El prerregistro de SN-10 en su versión del delta (pieza del mismo
paquete, bajo la misma raíz, listada en la tabla con nombre y
huella) se hereda en sus §§1–3 y 5–10; su §4 se hereda salvo el
ancla de T0, la cadencia de fallo de la fuente y el secreto,
sustituidos por el §4 de este prerregistro.

### 10.2. Del paquete P1a de SN-10 (raíz `16c88b91e30eaa2b1234fe13ebd58722bde42cf35de111cd0acb52706860a8c1`)

| Pieza | Huella (SHA-256) | Qué se hereda de ella |
|---|---|---|
| P1A-CONGELADO.md | `96238209835eea001511ff73499e277ec038d3b541679cab94d9dc5ba2da46a3` | El congelado íntegro salvo su §8 en el ancla, el secreto y el fallo de la fuente |
| catalogo-congelado.json | `e7130ef8175bbad771ad86c4eff3fb717f1b00b34290467bfdc3f21098a66a24` | El catálogo congelado (489 entradas) |
| catalogo-endpoints.json | `68bc44977b5be0c57a31bdb67127fc462a3ba6cc1ff4f227f618aa9b2ff7af0b` | Los endpoints congelados |
| clasificar_respuesta_cruda.py | `9f8f3a73c85e34f3a060305003122d57beaa700ff60ece6eec291d415e0eaefb` | El clasificador T/V (batería heredada 22/22) |
| computar_metricas_sn9.py | `61f08f13cc1d22fa624e182f7aea86e8f034d87100ea47727b5c3baca3253d6e` | La medición de los libros de SN-9 |
| construir_p1a.py | `865d98a1bab9d88923a79737a58daedfc5ef477e9ea1697d3346d07915f0db44` | El constructor de P1a |
| drand-cadena-info.json | `fcf35be5d74f73c785df566af0914881d18a5c5c9c875d530407295620cbd927` | La información de la cadena drand fijada |
| elegibilidad-resultado.json | `fc1bc0dea855e3845d131bab98a5168c463024efdc99d81dea3fad64539293e0` | El resultado de elegibilidad de P1a |
| elegibilidad_sn10.py | `79dcff44c500f06504877e34466500f51b1cb219d293d044c8441572b4241b69` | El código de elegibilidad |
| metricas-sn9.json | `c155da3bfd4de2942906f97ed21aa0596fe6a11ccbc4c4b93797b75170031d82` | Las métricas de los libros oficiales de SN-9 (rangos) |

### 10.3. Del paquete del primer delta de P1a de SN-10 (raíz `21bdd7608b66a7131632447bdd139fde3c801e2b37033445337dae079955929b`)

| Pieza | Huella (SHA-256) | Qué se hereda de ella |
|---|---|---|
| DELTA-P1A.md | `6a34752407a3014e678efd92168555d1975e2e69d4c009aa7be397e6804de259` | El documento del delta (cierres R1–R4) |
| bateria_llamada_sn10.py | `e47128c632df6f91f8c77f3a36573b60d60c4d38d22b54be2407b450a026853c` | La batería de la capa de llamada (22/22 heredada) |
| clasificar_respuesta_cruda.py | `9f8f3a73c85e34f3a060305003122d57beaa700ff60ece6eec291d415e0eaefb` | El clasificador (idéntico al de P1a) |
| construir_delta_p1a.py | `8e24e0f8e0abc501ba2f8f6e4e6e973e3716fa0bca84b55594e5ad5dc41be9ed` | El constructor del delta |
| elegibilidad-delta-resultado.json | `3951618e05cd0d8795417c0d05e9f5122012822c18b00ac51682c8ea60b3c2e0` | El recálculo del delta (159 elegibles, 89 dominios) |
| elegibilidad_sn10_delta.py | `2aa5a3d8eb0edda68c28675acc8691d47f22d8dcdd81fd0dfabc98704c2a89c2` | El código de elegibilidad del delta (cota completa y exclusiones mecánicas) |
| generar_doc_delta.py | `1cb7ef13e57f6bd731fde35c6a854b2a72667c2b10470a0f3f499bbed08a0059` | El generador del documento del delta |
| llamada_sn10.py | `39cbf09ae329891d43c3c7f879f96e6b83b292074df78ef9674f62494d1ace02` | La capa de llamada fijada (idéntica en cualificación y juicio) |

### 10.4. Del segundo delta de P1a de SN-10 (D1/D2) — herencia pendiente

En curso en su propia comisión (6cb9e6db) al fijarse este
prerregistro. **Se heredará íntegro, por su raíz, al cerrarse**,
sin que SN-11 altere ninguna de sus piezas; esta tabla ganará su
fila con la raíz del paquete del segundo delta, y la preparación
completa de SN-11 no se ensambla ni se presenta a Eve sin esa
fila. Si el segundo delta no cerrara, SN-11 no tiene preparación
completa y su secuencia se detiene en el §5.2, con la causa
asentada.

### 10.5. A través de SN-10, de SN-9 y de la familia

La tabla de herencia normativa de SN-9 del §10 del prerregistro de
SN-10 (bajo la raíz `bee4f487…181a`, verificada por Eve en su APTO)
se hereda a través de SN-10 en su totalidad, sin excepción nueva:
el aparato de libros y su fontanería, el motor y el libro mayor,
el probe heredado, la secuencia de revelado y las plantillas de
juicio viven en esa tabla y en las piezas que fija.
