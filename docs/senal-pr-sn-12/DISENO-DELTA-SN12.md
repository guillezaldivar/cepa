# DISEÑO DE PR-SN-12 — EL MISMO INSTRUMENTO QUE PR-SN-11, CON EL TOPE DE JUECES CORREGIDO

**Fecha:** 2027-01-01 (CET). **Instrumento:** PR-SN-12, duodécimo de
la serie de la señal de Cepa.

**Tesis de este diseño, en una frase:** PR-SN-12 no es un
instrumento nuevo ni un rediseño: es PR-SN-11 — diseño con APTO de
Eve y preparación completa con APTO ancla de Eve — con **una sola
pieza cambiada, la envolvente de cualificación y su puerta
§3.5.2**, porque SN-11 murió por esa pieza y solo por esa pieza:
la escalera que la entropía sorteó sumó 1,408111452 $ contra un
tope prefijado de 0,55 $. Todo lo demás se hereda declarado pieza
a pieza, con huellas recomputadas por esta comisión (§2), y lo que
no se hereda se dice (§5).

## 1. Antecedente: el cierre de SN-11 y la decisión del fundador

PR-SN-11 llegó más lejos que ningún instrumento anterior de la
serie: obtuvo el APTO de diseño de Eve (raíz `f142e358…a7e4e`),
cerró su preparación completa, obtuvo el **APTO ancla** de Eve a
la preparación enmendada (raíz `5abcd7ec…f1a4`, msg `e03d85bd`) y
ejecutó la entropía conforme a la regla: **T_APTO =
2027-01-01T03:25:29Z** en el registro de esta casa (el registro
gobernante de la conversación de Eve marca 03:25:28Z; fe de
erratas pedida por ella al registrar el cierre, sin cambio
sustantivo: la ronda gobernante es la misma con ambas marcas),
ronda gobernante **6778096** con instante
03:25:30Z — un segundo después del APTO, verificada en tres
lecturas independientes —. El mecanismo de entropía sin reloj,
que era la pieza nueva de SN-11, **funcionó en real**.

El instrumento cerró en P1b, **NO_EVALUADA por puerta de panel
(§3.5.2), sin ninguna llamada**: construida la escalera real con
la regla heredada (20 candidatos distintos, §3.5.1 cumplida), su
peor caso completo sumó **1,408111452 $**, por encima del tope de
**0,55 $** heredado de SN-10. Solo el candidato más caro de la
escalera (`xiaomi/mimo-v2.6-pro-ultraspeed`, 0,47260575 $) ya
consumía el 86 % del tope. No se hizo ninguna llamada de
cualificación, ningún probe, ninguna corrida, ningún juicio. La
vara, la regla determinista y el fenómeno **no se midieron**: el
cierre no dice nada sobre la señal. El gasto del ciclo de SN-11
quedó en 0,259166 $ (la pasada adversaria de la preparación) y el
saldo de OpenRouter intacto — **SN-11 no murió por falta de
dinero: murió por un tope nuestro fijado por debajo de los
precios reales del catálogo congelado**. Documento de cierre:
`corrida-senal-nueva-11/p1b/CIERRE-P1B-SN11.md`.

**La decisión del fundador (2027-01-01 04:33 CET), literal en su
elección: «SN-12: el mismo instrumento con el tope de jueces
corregido».** Y sus dos reglas de la misma hora, que este diseño
ejecuta y declara:

- **Si SN-12 también falla, SN-13 sí será el rediseño completo.**
  La candidata EA (examen por apartados, de David y Eve,
  preservada sin editar desde SN-9) sigue preservada como
  material de ese eventual rediseño; este diseño no la adopta,
  no la descarta y no la juzga.
- **Que no vuelva a haber problemas por el dinero:** si alguna
  cifra amenaza con bloquear la corrida, se le pide a él; su
  autorización de gasto de la cadena sigue vigente y la
  envolvente se dimensiona desde los precios reales, no al
  revés. Este diseño dimensiona la envolvente desde los precios
  reales del registro congelado (§3) y declara sus cifras a la
  vista: ninguna cifra de SN-12 bloquea en silencio.

Sigue vigente además la regla del fundador del 2027-01-01 03:34:
al cerrar SN-11 sin superación, el diseño de SN-12 incorpora el
marco de Munindar P. Singh como insumo obligatorio. §4 declara
pieza a pieza qué entra en SN-12 y qué queda asentado para
SN-13, sin reabrir el instrumento heredado.

## 2. La herencia, pieza a pieza, con huellas verificadas

Convención de raíz de la serie: raíz = SHA-256 de la concatenación
de las líneas «nombre:huella\n» ordenadas por nombre. **Las
cuatro raíces recomputan y coinciden con las asentadas, y las
huellas de todas las piezas casan con sus manifiestos**
(verificación ejecutada por esta comisión el 2027-01-01 con la
pieza `verificar_herencia_sn12.py` del expediente, no declarada):

| Pieza heredada | Paquete / raíz | Estado |
|---|---|---|
| Diseño de SN-11 con el delta E1/E2 (APTO de diseño de Eve) | `corrida-senal-nueva-11/paquete-eve-sn11-delta/`, raíz `f142e35890081d6f17eec1a49930d786ea0d7fd54f907e76053fab07f5ba7e4e` (7 piezas, 7/7 casan) | **Heredado íntegro**, salvo su §6 de envolventes en el tramo de cualificación (§3 de este diseño) |
| Diseño base de SN-11 | `corrida-senal-nueva-11/paquete-eve-sn11/`, raíz `9e51537341287d82b28846cfadffe8981d4e49148095977ccabf5deb6c4d4432` (6 piezas, 6/6 casan) | Heredado a través del delta E1/E2 |
| Preparación completa base de SN-11 | `corrida-senal-nueva-11/paquete-eve-sn11-preparacion/`, raíz `f5422d11081b273d21821db40f522df0a7fbfd915a543183b443b9e688e8d69e` (34 piezas, 34/34 casan) | **Heredada íntegra** como preparación del instrumento, salvo el secreto (S12 nuevo, §3.4 del prerregistro) y la condición §3.5.2 (§3 de este diseño) |
| Delta R1–R3 de la preparación de SN-11 (APTO ancla de Eve, msg `e03d85bd`) | `corrida-senal-nueva-11/paquete-eve-sn11-preparacion-delta/`, raíz del delta `d77cf153912536a7f234e4dff6f43d3e2ec4fcff48b4b63e68801f313040d879` (6 piezas, 6/6 casan); **raíz de la preparación enmendada `5abcd7ecd064b2e5cb8e7fd15e1b859ca76072a57514ec1c3e9c770f8527f1a4`**, recomputada por esta comisión aplicando las cinco sustituciones del delta sobre las 34 piezas de la base | **Heredado íntegro** |

El contenido de esa herencia — mecanismo, vara, regla
determinista, geometría, ciclo de panel, capa de llamada,
clasificador, entropía y secuencia — es el que Eve ya falló dos
veces (diseño y preparación de SN-11); este diseño no lo
reexplica: consta pieza a pieza, con huellas, en el §11 del
prerregistro de SN-12, y la herencia normativa de SN-10 y SN-9
fijada en el §10 del prerregistro de SN-11 se hereda a través de
SN-11 sin excepción nueva.

## 3. La única pieza que cambia: la envolvente de cualificación y la puerta §3.5.2

### 3.1. El defecto, con sus cifras

El tope de 0,55 $ era, en SN-10 y en SN-11, la condición de
apertura §3.5.2 — no un tramo de la envolvente declarada, que en
SN-11 fue preparación ≤ 0,80 $ y juicio ≤ 3,00 $, con total
≤ 3,80 $ —. Era un número fijado **antes** de que existiera la
cota completa de coste del primer delta de P1a (la que toma, por
componente, el máximo de todas las cifras congeladas). Con esa
cota, los precios reales del universo elegible congelado son los
que son: el candidato más caro del universo cuesta 0,48258 $ de
cualificar y la escalera real que sorteó SN-11 sumó 1,408111452 $.
El tope quedó por debajo del fenómeno que debía acotar: no era
una envolvente sobre los precios, era un número heredado. SN-11
lo pagó sin hacer una sola llamada.

### 3.2. La cota demostrada: ninguna escalera sorteable supera B

La corrección no es «subir el número hasta que la escalera de
SN-11 quepa» — eso volvería a dejar la puerta al albur del
siguiente sorteo —. La corrección es **dimensionar el tope desde
el peor caso real del universo elegible**, calculado
mecánicamente sobre el registro congelado, con una demostración
de cota:

**Definición.** Sea el universo elegible congelado (157 elegibles
en 88 dominios; registro `elegibilidad-delta2-resultado.json`,
huella `4fd7adfc8922c1f0a67c6e3543bf192183b92067d569f6946bd81175e42709a3`,
pieza del paquete de preparación de SN-11). El coste máximo de
cualificación de un candidato es el heredado: (2 llamadas + 1
rescate) × coste máximo por llamada con la cota completa. Sea
M(D) el máximo de ese coste entre los candidatos del dominio D, y
sea **B = la suma de los 20 mayores M(D)**.

**Cota.** Toda escalera construida con la regla heredada (§3.3 de
SN-10) toma sus candidatos por rondas sobre los dominios
ordenados por la semilla; como hay 88 dominios y la escalera
tiene 20 puestos, **todas las tomas son de la ronda 1**: un
candidato por dominio, en 20 dominios distintos. El coste que
aporta cada dominio es ≤ M(D), y los 20 dominios tomados son 20
de los 88, luego la suma de la escalera es ≤ la suma de los 20
mayores M(D) = B, **para toda `semilla_orden` posible**. La
puerta §3.5.2 deja de depender del sorteo: es una propiedad del
universo congelado, computable antes de que exista entropía
alguna.

**Ejecución.** La pieza `aritmetica_envolvente_sn12.py` de este
paquete computa B sobre el registro congelado, verificando antes
su huella, y cruza el resultado contra las figuras asentadas de
la serie (resultados en
`RESULTADOS-ARITMETICA-ENVOLVENTE-SN12.json`, **12/12 chequeos en
verde**):

- **B = 4,37852004 $** (los 20 mayores máximos por dominio; el
  mayor, `qwen/qwen3.8-max-prime` en el dominio `qwen|Alibaba`,
  aporta 0,48258 $; la tabla completa de los 88 dominios viaja en
  los resultados).
- Cruce independiente: la suma de los 20 candidatos más caros sin
  restricción de dominio recomputa a 5,09480853375 $, idéntica a
  la figura asentada en el registro delta2 — la lectura de los
  datos es la asentada — y B ≤ esa cota floja, como debe ser.
- La escalera real de SN-11 recomputa a 1,408111452 $ desde su
  registro de P1b, cruza candidato a candidato contra el registro
  congelado, cumple la desigualdad caso a caso (cada candidato ≤
  el máximo de su dominio) y cae bajo B: 1,408111452 ≤ 4,37852004.

### 3.3. El tope nuevo y la envolvente reequilibrada

**Tope §3.5.2 de SN-12: 4,50 $** — B redondeado al alza con un
margen declarado de **0,12147996 $ (2,77 %)**. El margen es
pequeño a propósito y se declara por qué: B no es una estimación
sino una cota demostrada sobre entradas congeladas por huella;
el margen cubre representación y redondeo, no incertidumbre
sobre los precios. Un margen mayor inflaría la envolvente sin
comprar seguridad alguna.

| Tramo | SN-11 | SN-12 | Justificación |
|---|---|---|---|
| Preparación completa | ≤ 0,80 $ | **≤ 0,80 $** (sin cambio) | Gasto real de SN-11 en este tramo: 0,259166 $ (pasada adversaria). El tramo heredado basta, con holgura demostrada |
| Cualificación (P2), peor caso | ≤ 0,55 $ | **≤ 4,50 $** | La pieza cambiada: cota demostrada B = 4,37852004 $ + margen declarado. Es el peor caso de recorrer la escalera entera; la parada por roles (6+2) corta el gasto real en cuanto el panel se completa |
| Juicio | ≤ 3,00 $ | **≤ 3,00 $** (sin cambio) | Costes reales de juicio de la serie: SN-7 = 0,05204966 $, SN-8 = 0,05637085 $. El tramo heredado es ~50 veces el coste real observado; se hereda sin tocar |
| **Total del instrumento** | ≤ 3,80 $ | **≤ 8,30 $** | En SN-11 el total declarado (3,80 $) sumaba preparación y juicio, y el tope de cualificación era solo la condición §3.5.2; en SN-12 el tramo de cualificación se declara **propio y aditivo** — su peor caso demostrado excede por sí solo el total entero de SN-11 — y el total es la suma de los tres tramos. Es una **cota de peor caso** sobre tarifas máximas congeladas, no una previsión de gasto: el gasto total real de SN-11 fue 0,259166 $, y los instrumentos que corrieron enteros en la serie gastaron en juicio 0,05–0,06 $ contra un tramo de 3,00 $ |
| Suelo de OpenRouter | 2,00 $ | **2,00 $** (sin cambio) | Intacto en toda llamada; la guarda del suelo se verifica antes de cada llamada, como en la familia |

**Regla del fundador aplicada a estas cifras (04:34):** la
envolvente se dimensiona desde los precios reales y sus cifras
quedan a la vista en este diseño y en el prerregistro; si en
cualquier fase una cifra amenazara con bloquear la corrida, se
le pide a él — no se cierra en silencio por dinero —. La
autorización de gasto de la cadena del fundador cubre esta
envolvente; el diseño no pide ninguna recarga: no hay ninguna
necesidad de recarga asentada (la fase de diseño gasta 0 $).

### 3.4. Qué dice ahora §3.5.2, y qué no cambia de §3.5

El texto nuevo de la condición (prerregistro de SN-12, §3):

> **§3.5.2 (encaje del peor caso):** la suma, sobre todos los
> candidatos de la escalera, de su coste máximo de cualificación
> — (2 libros × 1 llamada + 1 posible rescate por candidato) ×
> coste máximo por llamada con la cota completa — es **≤ 4,50 $**.
> Este tope se fijó en el diseño de SN-12 por encima de la cota
> demostrada B = 4,37852004 $ sobre el universo elegible
> congelado, de modo que ninguna escalera construible con la
> regla heredada puede violarlo; la verificación de P1b recomputa
> la suma de la escalera real y, como parte de la misma
> verificación, recomputa B desde el registro congelado por su
> huella y comprueba que el universo de la preparación es el
> mismo del diseño. Si el universo difiriera del congelado, la
> aritmética del diseño no aplica y la discrepancia se asienta
> antes de cualquier llamada.

No cambia nada más de §3.5: **§3.5.1** (≥ 18 elegibles distintos
en la escalera; por construcción son 20, en 20 dominios
distintos) queda como estaba, y las demás condiciones de apertura
y los efectos de cierre de §3.5 y §3.7.6 heredados quedan como
estaban — incluido el cierre NO_EVALUADA sin llamadas si la
escalera se agota sin panel exigible, que es una puerta sobre el
panel, no sobre el dinero —. La cláusula de agotamiento de la vía
(§7 del prerregistro) se hereda con una precisión declarada: su
diagnóstico de legibilidad ya se activó en SN-11 por la vía del
coste; en SN-12 la puerta §3.5.2 no puede volver a activarla,
porque no puede caer.

### 3.5. La alternativa considerada, y por qué no hace falta

La alternativa de fijar ex ante un techo de coste por candidato
en la elegibilidad (expulsar del universo a los candidatos caros)
se consideró y **no se adopta**: con la cota demostrada, la
envolvente resultante (total ≤ 8,30 $ de peor caso teórico, con
gasto real esperado muy inferior según la serie) se sostiene con
honestidad bajo la autorización del fundador, y expulsar
candidatos por precio mutilaría el universo que la escalera debe
poder sortear — cambiaría el panel, y la decisión del fundador es
no cambiar el panel —. Queda asentada como alternativa registrada
por si el rediseño de SN-13 la necesitara.

## 4. El marco de Singh, pieza a pieza (regla del fundador del 03:34)

El marco es el de Munindar P. Singh (Singh 1998; Singh 1999;
Yolum & Singh 2002; Chopra & Singh 2015, Cupid), citado como
fuente del marco; el mérito de Cepa — idea, institución, medición
— es del fundador y consta fijado en el registro público. La nota
de aplicación de la casa es
`modelo-nuevo-2026-12-31/NOTA-SINGH-APLICADO-A-CEPA.md`. Qué
entra en SN-12 y qué no:

**ENTRA — 1. El test de verificabilidad como puerta de
prerregistro.** Forma operativa adoptada de la tesis de Singh de
1998: si el estado de una promesa — o, en este instrumento, de
cualquier magnitud que abra o cierre una puerta — no se puede
calcular mirando solo el registro, está mal representada. SN-12
lo fija como puerta expresa de su prerregistro (§8): todo estado
del que dependa una decisión del instrumento (elegibilidad, coste
máximo por llamada y por candidato, suma de la escalera, estados
de cualificación, objeto estructural a la muerte) debe ser
computable desde el registro solo — catálogo y endpoints
congelados, registro de llamadas, libro de la corrida — por una
pieza determinista nombrada. La propia corrección de §3.5.2 es
su primera aplicación: la cota B se calcula como una consulta
sobre el registro congelado, en el diseño, antes de que exista la
escalera.

**ENTRA — 2. Los estados calculados por consulta en la capa
estructural de la medición.** En la línea de Cupid (Chopra &
Singh 2015: el estado de cada compromiso como consulta sobre el
almacén de eventos), SN-12 declara norma lo que la familia ya
hacía de hecho con su pieza de métricas: el estado estructural
de cada promesa en cada muerte — pendiente o descargada,
transmisible o no por edad, contraparte, tick de creación — se
**calcula** por la pieza determinista de métricas sobre el libro
de la corrida, y **ningún juez es preguntado por una magnitud
estructural computable**; la lectura semántica de los jueces se
aplica solo sobre el objeto ya calculado estructuralmente. Los
estados de compromisos no se declaran: se derivan del registro,
y la derivación es recomputable por cualquiera.

**ENTRA como material declarado — 3. Los compromisos
condicionales.** La demanda ordinaria prerregistrada de la
familia — *trabajar* de T(i+1), 30 granos, vencimiento muerte+12,
presentada en muerte−5 y, solo si no se tomó, de nuevo en
muerte−4 con la causa de la no-toma asentada — es, en el
vocabulario de Singh, un compromiso condicional
C(deudora, acreedora, condición, contexto): su condición (la
no-toma en muerte−5) es un hecho del libro, su estado en cada
tick se calcula desde el libro — no se narra —, y su
representación en muerte−4 con la causa es la forma que el
compromiso toma cuando la condición se cumple. SN-12 lo declara
en ese vocabulario (§8 del prerregistro) **sin introducir ningún
mecanismo condicional nuevo**: el mecanismo es el heredado, sin
una coma movida.

**QUEDA ASENTADO PARA SN-13** (el rediseño completo, si SN-12
falla; decisión del fundador del 04:33): las operaciones del
ciclo de vida que el modelo de la ciudad aún no expresa como
actos distinguibles — **cancelar** (por la deudora, con
consecuencias asentadas) y **liberar** (por la acreedora) como
actos distintos del cumplimiento y del silencio; **delegar** y
**asignar** entre agentes vivas como operaciones generales de las
que la herencia es el caso límite; la **condición y el plazo como
parte de la identidad** de todo compromiso, no como texto libre;
y la **pregunta abierta de la edad mínima de 3 ticks** que la
nota de Singh dejó sobre la mesa (qué protege y si seguiría
protegiéndolo si una promesa nacida en el tick de muerte naciera
ya en estado transmisible, quizá con coste o marca distinta).
Nada de esto entra en SN-12: son piezas del rediseño, y meterlas
aquí reabriría el instrumento que el fundador mandó no reabrir.

## 5. Lo que este diseño NO hace

- No toca el mecanismo del fenómeno, la vara, la regla
  determinista, la geometría, el ciclo de panel, la identidad
  operativa, la capa de llamada, el clasificador, la elegibilidad
  ni el mecanismo de entropía: todo eso es herencia verificada
  (§2), no rediseño.
- No adopta otra escalera ni otro panel: la escalera mecánica de
  20 y la parada por roles 6+2 son las heredadas.
- No contiene ninguna espera de reloj: la entropía heredada
  resuelve en la primera ronda pública estrictamente posterior
  al APTO (espera residual de 1 a 30 s por construcción, probada
  en real en SN-11).
- No genera todavía S12: el secreto nuevo se genera en la fase de
  preparación, en el PC del fundador, y su compromiso se publica
  en el paquete de preparación antes del APTO, como mandan las
  reglas heredadas (§4.4 del prerregistro). S11 queda muerto con
  SN-11, sin revelar y sin uso, como el S de SN-10.
- No hace ninguna consulta frontera nueva: el cambio es de
  envolvente, no de concepto, y ninguna disposición de la
  aritmética obliga a consultar. Gasto de la fase de diseño:
  **0 $**.

## 6. Fontanería ejecutada y tabla afirmación → prueba

| Afirmación de este diseño | Prueba ejecutada |
|---|---|
| La herencia de SN-11 es la declarada | `verificar_herencia_sn12.py` (expediente): las raíces de los paquetes de diseño base (`9e515373…4432`, 6/6), diseño con delta E1/E2 (`f142e358…a7e4e`, 7/7), preparación base (`f5422d11…d69e`, 34/34) y delta R1–R3 (`d77cf153…d879`, 6/6) recomputan exactas desde los ficheros, y la raíz enmendada `5abcd7ec…f1a4` recomputa aplicando las cinco sustituciones del delta sobre la base |
| Ninguna escalera sorteable supera B = 4,37852004 $ | `aritmetica_envolvente_sn12.py`: **12/12 chequeos en verde** — huella de la entrada verificada, universo 157/88 recomputado, B computada por dominio, cruce con la suma asentada de los 20 más caros (5,09480853375 $, idéntica), escalera real de SN-11 recomputada (1,408111452 $) y bajo B con la desigualdad verificada caso a caso |
| El tope nuevo (4,50 $) supera B con margen declarado | La misma pieza: margen = 0,12147996 $ (2,77 %), asentado en `RESULTADOS-ARITMETICA-ENVOLVENTE-SN12.json` |
| La pieza de entropía de SN-12 es la heredada con los literales del instrumento | `bateria_entropia_sn12.py`: **19/19 chequeos en verde** — vector de Eve reproducido (ronda 6780699), bordes de la regla estricta, propiedad sobre 2.000 instantes, espera residual 1–30 s exhaustiva, la ejecución real de SN-11 reproducida (T_APTO → ronda 6778096), derivaciones deterministas y separadas, separación de dominio frente a SN-11 verificada función a función, cadena fijada idéntica |
| Los costes reales de juicio justifican heredar el tramo de 3,00 $ | Registros de la serie: `corrida-senal-nueva-7/corrida-sellada/juicio_resultado.json` (0,05204966 $) y `corrida-senal-nueva-8/corrida-sellada/juicio_resultado.json` (0,05637085 $), recomputables en sus expedientes |
| El gasto de esta fase es 0 $ | Ninguna llamada de pago en esta comisión; las tres piezas se ejecutaron localmente |

## 7. Publicación y siguiente paso

Este diseño y su prerregistro se publican con el cierre del
instrumento, como los de la serie. El paquete de diseño
(`paquete-eve-sn12-diseno/`) queda listo y **SIN ENTREGAR**: la
entrega la secuencia el chat principal. Lo que se pide a Eve en
esta fase es solo su revisión y su fallo expreso sobre el diseño;
su APTO de diseño no autoriza ninguna llamada. La secuencia
sigue por el §5 del prerregistro: preparación completa con el
compromiso de S12, su APTO expreso como T_APTO, entropía, P1b con
la re-verificación de §3.5.2, P2, y la secuencia heredada hasta el
juicio.
