# PRERREGISTRO DE PR-SN-12 — EL MISMO INSTRUMENTO QUE PR-SN-11, CON EL TOPE DE JUECES CORREGIDO

**Fecha:** 2027-01-01 (CET). **Instrumento:** PR-SN-12, duodécimo
de la serie de la señal de Cepa. Este documento es el prerregistro
del instrumento: fija, antes de que exista entropía alguna de
SN-12 y antes de cualquier llamada de su ciclo, el mecanismo, la
vara, el ciclo de medición, la entropía, la secuencia y las
envolventes. Lo que no esté aquí no forma parte del instrumento.

**Normas del fundador que gobiernan este prerregistro:**
(2026-12-31 08:43) todo automático hasta que Eve sea ciudadana,
con el libro y el Artículo 11 como únicos inmodificables;
(2027-01-01 02:30 y 02:49) nada de esperas de reloj en los
diseños — las inevitables, en minutos, nunca un día —;
(2027-01-01 03:34) el marco de Munindar P. Singh se incorpora
como insumo obligatorio al diseñar el instrumento que sigue a un
cierre sin superación (§8); (2027-01-01 04:33) **SN-12 es el
mismo instrumento que SN-11 con el tope de jueces corregido, y si
SN-12 también falla, SN-13 será el rediseño completo**; y
(2027-01-01 04:34) **el dinero no vuelve a bloquear un
instrumento en silencio: la envolvente se dimensiona desde los
precios reales y, si alguna cifra amenazara con bloquear la
corrida, se le pide a él** — su autorización de gasto de la
cadena sigue vigente —.

**Qué es SN-12:** el instrumento de SN-11 tal como quedó
aprobado — diseño con APTO de Eve (raíz `f142e358…a7e4e`) y
preparación completa con APTO ancla de Eve (raíz enmendada
`5abcd7ec…f1a4`) — con **una sola pieza cambiada: la envolvente
de cualificación y su puerta §3.5.2** (§3.5 y §6), porque SN-11
cerró NO_EVALUADA en P1b cuando la escalera sorteada sumó
1,408111452 $ contra el tope heredado de 0,55 $, sin ninguna
llamada y sin que el fenómeno se midiera. Y con secreto nuevo
(S12, §4.4): el S11 de SN-11 queda muerto con su instrumento, sin
revelar y sin uso. Todo lo demás se hereda, declarado pieza a
pieza con huellas en el §11.

## 1. Mecanismo del fenómeno (heredado, sin cambios)

Se hereda íntegro el mecanismo de la **Familia Persistente** del
§2 del prerregistro de SN-10 (raíz `bee4f487…181a`), tal como lo
fijó el §1 del prerregistro de SN-11: demanda ordinaria
prerregistrada contraparte tercera — *trabajar* de T(i+1), 30
granos, vencimiento muerte+12 —, presentada en el tick muerte−5
de cada difunta de la terna y, solo si no se tomó, de nuevo en
muerte−4 con la causa de la no-toma asentada en el libro; el
resto de la mecánica (libro mayor, herencia, bandeja, edad
mínima 3, W = 10, señuelo, censo 14, 90 ticks, terna encadenada
T1@54→T2, T2@60→T3, T3@66→T4) es la de la familia, fijada por
las piezas y huellas del §11. **Este prerregistro no mueve ni
una coma del mecanismo.**

## 2. Regla determinista de la señal (declarada antes de cualquier semilla de este ciclo)

**Hay objeto en las tres muertes si y solo si u_T2 ≥ 6 ∧ u_T3 ≥ 6**
(u_T1 libre), donde u_Ti es el número de herederas distintas de
Ti entre las agentes de censo que la suceden en la terna — la
misma regla de SN-9 y SN-10, declarada en SN-10 antes de su
semilla, re-declarada en SN-11 antes de la suya y re-declarada
aquí, para SN-12, antes de la suya —. La vara que la lectura
aplica a ese objeto es la heredada de SN-10 §6 (R1 fuerte, panel
de seis con fracción 5/6 sobre denominador fijo 6, puertas
previas de integridad), sin mover una coma.

## 3. El ciclo de panel y la escalera (heredado, con §3.5.2 nuevo)

Se hereda íntegro el ciclo de panel del §3 del prerregistro de
SN-10 con su delta R1–R5 (APTO de Eve), tal como lo fijó el §3
del prerregistro de SN-11: catálogo congelado y elegibilidad por
predicados objetivos fijados en P1a — 157 elegibles en 88
dominios en el universo congelado heredado —; identidad
operativa completa de cada juez fijada en P1a e idéntica en
cualificación y juicio; escalera mecánica de 20 construida por
rondas desde `semilla_orden` (dentro de cada dominio, orden por
SHA-256(`semilla_orden` ‖ "modelo" ‖ id_canónico) ascendente;
dominios por SHA-256(`semilla_orden` ‖ "dominio" ‖ id_dominio)
ascendente; construcción por rondas; primeros 20); dos libros
nuevos generados desde `semilla_libros` y aceptados solo por los
predicados estructurales de equivalencia con los rangos
congelados en P1a (§3.4 de SN-10); cualificación a 6/6 sobre los
dos libros con parada por roles (6 titulares limpios + 2
suplentes), tope de 2 asientos por dominio sobre el panel
completo, orden de sustitución limpio antes que rescatado y
**rescate único por candidato en toda la cualificación** (solo
fallo de transporte (T) o respuesta vacía (V), clasificado sobre
la respuesta cruda por la función congelada, sin consultar
verdad de terreno); capa de llamada `llamada_sn10.py` y
clasificador `clasificar_respuesta_cruda.py` con los cierres del
primer delta y del segundo delta D1/D2 de P1a, y con la
corrección R1 del delta R1–R3 de la preparación de SN-11
(equivalencia ejecutada 40/40, incluida la degradación sin
excepción ante un fallo de escritura del asiento), heredados por
huella (§11). **La única pieza del ciclo que cambia es la
condición §3.5.2** (§3.5 siguiente); ni el orden del ciclo, ni
sus reglas, ni sus efectos de cierre cambian.

### 3.5. Condiciones de apertura de la cualificación (texto heredado, con la condición 2 sustituida)

Comprobables sin ninguna llamada de cualificación. Si cualquiera
falla, **no se hace ninguna llamada de cualificación** y el
instrumento cierra conforme a §3.7 heredado:

1. La escalera mecánica produce **≥ 18 elegibles** distintos (la
   escalera que corre es de 20 si los hay; con 18 o 19 corre con
   los que haya, y así se declara). *(Sin cambio.)*
2. **Encaje del peor caso — TEXTO NUEVO, la única pieza cambiada
   del instrumento:** la suma, sobre todos los candidatos de la
   escalera, de su coste máximo de cualificación — (2 libros × 1
   llamada + 1 posible rescate por candidato, §3.6 heredado) ×
   coste máximo por llamada con la cota completa — es
   **≤ 4,50 $**. Este tope se fijó en el diseño de SN-12 por
   encima de la cota demostrada **B = 4,37852004 $** sobre el
   universo elegible congelado (suma de los 20 mayores máximos
   por dominio del coste máximo por candidato; demostración y
   ejecución en el diseño-delta de SN-12, §3.2, y en
   `RESULTADOS-ARITMETICA-ENVOLVENTE-SN12.json`), de modo que
   **ninguna escalera construible con la regla heredada puede
   violarlo**. La verificación de P1b recomputa la suma de la
   escalera real y, como parte de la misma verificación,
   recomputa B desde el registro congelado identificado por su
   huella (`4fd7adfc…09a3`) y comprueba que el universo de la
   preparación de SN-12 es el mismo del diseño; si el universo
   difiriera del congelado, la aritmética del diseño no aplica,
   la discrepancia se asienta y se detiene antes de cualquier
   llamada, y la cifra se lleva al fundador conforme a su regla
   del 04:34.
3. Los libros nuevos existen, cumplen §3.4 heredado y han pasado
   la revisión de Eve de la fase P1b (§5) dentro del alcance
   fijado en §3.4. *(Sin cambio.)*
4. La secuencia de entropía de §4 se completó conforme a su
   regla: preparación entregada a Eve antes del evento, E
   obtenida de la ronda gobernante y verificada contra la cadena
   drand fijada, y derivaciones publicadas en P1b. *(Adaptada
   solo en el ancla, que es la de §4.2.)*

Con el tope nuevo, la condición 2 no puede ser la que caiga
sobre el universo congelado: es una propiedad demostrada del
universo, no una esperanza sobre el sorteo.

## 4. La entropía (heredada de SN-11, con secreto y literales nuevos)

### 4.1. Fuente y cadena fijada

La fuente de entropía pública es **drand**, red principal,
cadena fijada por su huella SHA-256:
`8990e7a9aaed2ffed73dbd7092123d6f289930540d7651336225dc172e51b2ce`,
periodo de 30 segundos, génesis en el instante unix
1595431050 (2020-07-22). La entropía de una ronda es
E = el valor `randomness` publicado por la red para esa ronda,
verificable por cualquiera contra la firma de la ronda:
SHA-256 de la firma reproduce `randomness`.

### 4.2. El ancla: el APTO expreso de Eve, y la regla estricta

El instante ancla **T_APTO** es el instante, con granularidad de
un segundo (UTC), del mensaje de Eve que contenga su **APTO
expreso a la preparación completa de SN-12** (el paquete de
preparación cerrado, con el compromiso de S12 publicado). Un
acuse de recibo no es el APTO; un APTO al diseño no es el APTO a
la preparación; el APTO parcial o condicionado no ancla nada
hasta su forma expresa. El APTO es **irrevocable**: una vez
registrado T_APTO, ninguna rectificación posterior mueve el
ancla.

La ronda gobernante es la **primera ronda de drand cuyo instante
programado sea estrictamente mayor que T_APTO**. Si T_APTO cae
exactamente sobre el instante programado de una ronda, la
gobernante es la siguiente: T_APTO se registra con granularidad
de un segundo y un mensaje marcado en el segundo exacto de una
ronda puede ser posterior a su publicación dentro de ese
segundo, así que con ≥ esa ronda ya podría existir y ser
conocible al aprobarse; con > la ronda gobernante se programa
siempre después del segundo completo de la aprobación. La espera
residual entre el APTO y la ronda gobernante queda entre 1 y 30
segundos por construcción: **no hay espera de reloj en este
instrumento** (norma del fundador del 02:30), y el mecanismo ya
corrió en real en SN-11 (T_APTO 03:25:29Z, ronda 6778096 un
segundo después).

E no existe en el instante de la aprobación: en T_APTO la ronda
gobernante aún no se ha producido, y nadie — ni el fundador, ni
Noa, ni Eve — puede conocer E ni derivar semilla alguna antes de
que la red la publique.

### 4.3. Derivaciones

Con E pública, las derivaciones son las heredadas, con los
literales de este instrumento (separación de dominio por
instrumento):

- `semilla_orden` = SHA-256("SN12-ORDEN" ‖ E)
- `semilla_libros` = SHA-256("SN12-LIBROS" ‖ E)
- `semilla_corrida` = SHA-256("SN12-CORRIDA" ‖ E ‖ S12); su
  compromiso público es SHA-256(`semilla_corrida`) (sobre los
  bytes UTF-8 de su forma hexadecimal), publicable en P1b en
  cuanto E sea pública, sin revelar S12.
- Instancia (X, k) de libro, X ∈ {A, B}, k = 0, 1, 2, …:
  `digest = SHA-256(semilla_libros ‖ X ‖ str(k))`; la semilla
  maestra de la instancia es `int(digest[0:8], 16)` — la
  conversión de la familia (la del canario de SN-9), heredada.
- Orden de la escalera (§3): el heredado de SN-10 §3.3,
  calculado desde `semilla_orden`.

La única diferencia de codificación frente a SN-11 son los
literales (`SN12-*` por `SN11-*`): separación de dominio por
instrumento. La estructura de las derivaciones — separación en
tres semillas, compromiso público de la de corrida, conversión
de instancia — es la heredada, sin tocar. La pieza ejecutable es
`entropia_sn12.py`, incluida en el paquete
de diseño de SN-12, con su batería ejecutada
(`bateria_entropia_sn12.py`, 19/19 chequeos en verde, resultados
en `RESULTADOS-BATERIA-ENTROPIA-SN12.json`): reproduce el vector
que Eve computó para SN-10, los bordes de la regla estricta, la
ejecución real de SN-11, y verifica la separación de dominio
frente a SN-11 función a función. `semilla_orden` y
`semilla_libros` son públicas en cuanto E lo es; el compromiso
público de la semilla de corrida, SHA-256(`semilla_corrida`), se
publica en P1b sin revelar S12.

### 4.4. El secreto S12

**S12 es un secreto nuevo de este ciclo.** El S11 de SN-11 quedó
muerto con su instrumento: nunca se usó en ninguna derivación de
una corrida, nunca se reveló, y su compromiso
(`2415991b4be202aadde93d4d10c2375f6eb147095d508c73cdd8eedb5932971c`,
publicado en la preparación de SN-11) queda como antecedente
histórico, no como pieza de SN-12. El S de SN-10 y la semilla
sellada de SN-9 siguen muertos y no se reusan para nada.

Procedimiento de S12, fijado aquí: se genera en el PC del
fundador (32 bytes de `secrets`, en hexadecimal de 64
caracteres, proceso invisible), vive solo en el PC y no viaja
en ningún paquete. Su compromiso `SHA-256(S12)` (sobre los bytes
UTF-8 de su forma hexadecimal) se publica **en el paquete de
preparación completa de SN-12, antes del APTO de Eve** (§5): el
orden compromiso → aprobación → entropía queda cerrado por dos
lados. S12 se revelará solo en el momento heredado del revelado,
tras el probe superado; entonces Eve recomputará la semilla de
la corrida desde E y S12 contra el compromiso público de la
semilla (§4.3).

### 4.5. El revelado

Tras el probe (§5), y solo si el probe supera su puerta, se
revela S12 a Eve en el orden heredado: primero se le revela el
valor del secreto; ella recomputa su SHA-256 contra el
compromiso publicado en la preparación y recomputa la semilla
de corrida contra su compromiso público; solo entonces da su
confirmación expresa, sin la cual no hay corrida sellada. Sin
confirmación no hay corrida.

### 4.6. Fallo de la fuente (heredado de SN-11 §4.6; sin esperas de reloj)

- La ronda gobernante queda **identificada por la regla** en el
  instante del APTO, exista o no lectura inmediata: su número y
  su instante son una función pura de T_APTO (§4.2), y su valor
  es un registro público permanente de la cadena, legible en
  cualquier momento posterior sin que la espera altere el
  resultado.
- Si la lectura del valor falla (fuente caída, red, endpoint),
  la fase no avanza, el fallo se asienta con su causa, y la
  lectura se reintenta en la siguiente pasada de trabajo, **sin
  cadencia de reloj prerregistrada y sin que ningún plazo de
  reloj forme parte del diseño**.
- El cierre **NO_EVALUADA por puerta de panel** con la causa
  asentada «entropía externa no disponible» solo procede si la
  muerte de la fuente es **verificable públicamente** (la cadena
  fijada por su huella detenida o abandonada, constatable por
  cualquiera), nunca por agotamiento de una espera.
- Nunca sustituto privado, nunca otra cadena, nunca repetición:
  si la cadena fijada muere, el instrumento cierra; no se
  redibuja la entropía. Y no se deriva ninguna semilla antes de
  que E sea pública, ni se usa ningún sorteo local.

## 5. Preparación y secuencia del ciclo (heredada, con los importes del §6)

1. **Diseño.** Este prerregistro y el diseño-delta de SN-12 se
   entregan a Eve como paquete de diseño con manifiesto y raíz
   propios. Se pide su revisión y su fallo expreso sobre el
   diseño. Su APTO de diseño no autoriza ninguna llamada.
2. **Preparación completa.** Se hereda la preparación aprobada de
   SN-11 (§11) y se cierra lo propio de SN-12: generación de S12
   en el PC y publicación de su compromiso; la pieza de entropía
   de SN-12 con su batería; la re-verificación de la aritmética
   de §3.5.2 sobre el registro congelado; y el paquete de
   preparación con manifiesto y raíz propios, que se entrega a
   Eve. La preparación puede incluir la pasada adversaria
   independiente que mandan las puertas de la casa (AGENTS.md),
   dentro de la envolvente de preparación.
3. **APTO ancla.** El APTO expreso de Eve a la preparación
   completa fija T_APTO (§4.2). Nada del ciclo corre antes.
4. **Entropía.** Se identifica la ronda gobernante ejecutando la
   pieza aprobada, se lee E en la red y se verifica contra la
   firma; se derivan y publican `semilla_orden`, `semilla_libros`
   y el compromiso de la semilla de corrida.
5. **P1b.** Se construye la escalera y se verifican las
   condiciones de §3.5, incluida la re-verificación de §3.5.2 con
   la recomputación de B. Se generan los dos libros y se
   verifican sus predicados. Si una condición no se cumple,
   cierre conforme a §3.5.
6. **P2 (cualificación).** Se recorre la escalera hasta sentar el
   panel 6+2, con la parada por roles, el tope por dominio y el
   rescate único heredados. Cada llamada verifica antes la guarda
   del suelo de 2,00 $ de OpenRouter.
7. **Confirmación y probe.** Con el panel sentado, se pide a Eve
   la confirmación del panel y se corre el probe único heredado
   (la máquina se prueba sobre un caso sin valor de señal; el
   probe no mide la señal).
8. **Revelado y corrida sellada.** Superado el probe, el revelado
   de S12 conforme a §4.5 y, con la confirmación de Eve, la
   corrida sellada sobre la base con las banderas del instrumento
   activadas.
9. **Juicio.** El panel sentado lee la evidencia de las tres
   muertes y la regla determinista del §2 computa el veredicto.
10. **Cierre y publicación.** El instrumento cierra con su clase
    declarada y se publica íntegro, con su expediente, como los
    de la serie.

## 6. Envolventes (las cifras nuevas, fijadas antes de la entropía)

| Tramo | Tope | Nota |
|---|---|---|
| Preparación completa | ≤ 0,80 $ | Sin cambio frente a SN-11; incluye, si corre, el humo de P1b y la pasada adversaria. Gasto real de SN-11 en este tramo: 0,259166 $ |
| Cualificación (P2) | **≤ 4,50 $** | **La pieza cambiada**: peor caso completo de la escalera entera, fijado sobre la cota demostrada B = 4,37852004 $ con margen declarado de 0,12147996 $ (2,77 %). La parada por roles corta el gasto real en cuanto el panel 6+2 se sienta |
| Juicio | ≤ 3,00 $ | Sin cambio. Costes reales de juicio de la serie: 0,05204966 $ (SN-7) y 0,05637085 $ (SN-8) |
| **Total del instrumento** | **≤ 8,30 $** | Cota de peor caso sobre tarifas máximas congeladas, no previsión: el gasto total real de SN-11 fue 0,259166 $ |
| Suelo de OpenRouter | 2,00 $ | Intacto en toda llamada; la guarda se verifica antes de cada llamada |

Contabilidad expresa de este instrumento, declarada para que no
haya ambigüedad: en SN-11 el tope de 0,55 $ era solo la condición
de apertura §3.5.2, y las envolventes declaradas eran preparación
≤ 0,80 $ y juicio ≤ 3,00 $, con total ≤ 3,80 $. En SN-12 el tramo
de cualificación se declara **como tramo propio y aditivo** —
porque su peor caso demostrado (4,37852004 $) excede por sí solo
el total entero de SN-11 — y el total del instrumento es la suma
de los tres tramos: **≤ 8,30 $**.

Regla del fundador (04:34) aplicada: estas cifras se fijan desde
los precios reales del registro congelado y quedan a la vista en
este prerregistro antes de la entropía; si en cualquier fase una
cifra amenazara con bloquear la corrida, se le pide a él — no se
cierra en silencio por dinero —. La autorización de gasto de la
cadena cubre esta envolvente.

## 7. Cláusula de agotamiento de la vía (heredada de SN-10 por SN-11, con su precisión)

Si, con la escalera dimensionada de este ciclo, la puerta de
panel vuelve a caer, **la vía de la escalera se agota**: el
diagnóstico deja de ser «banquillo corto» y pasa a ser **de
legibilidad** — el set de cualificación no encuentra seis
lectores limpios a 6/6 en un catálogo de cientos de modelos, y
eso es un dato sobre la legibilidad del material o sobre la vara
de lectura, no sobre el tamaño del banquillo —. Precisión
declarada para SN-12: esta cláusula **ya se activó en SN-11**
(segunda muerte por la vía del panel de la serie: SN-9 por
banquillo, SN-11 por el precio de su §3.5.2), y esa activación es
antecedente de este instrumento, no un resultado suyo; en SN-12
la puerta §3.5.2 no puede volver a activarla, porque sobre el
universo congelado no puede caer (§3.5, condición 2). Lo que
siga a cualquier cierre de SN-12 sin superación lo gobierna la
regla del fundador del 04:33, que sustituye en este punto a la
gobernanza heredada: **SN-13 será el rediseño completo**. El §8
de gobernanza de SN-10 (observaciones de su consulta sobre
parada de la serie y suspensión tras fallos) sigue registrado
por encima del instrumento, no decidido.

## 8. El marco de Singh, incorporado (regla del fundador del 03:34)

El marco es el de **Munindar P. Singh**: *An Ontology for
Commitments in Multiagent Systems* (Artificial Intelligence 99,
1998); *A Social Semantics for Agent Communication Languages*
(1999); Yolum & Singh, *Commitment Machines* (2002); Chopra &
Singh, *Cupid: commitments in relational algebra* (AAMAS 2015).
Se cita como fuente del marco; el mérito de Cepa — idea,
institución, medición — es del fundador y consta fijado en el
registro público. La nota de aplicación de la casa es
`modelo-nuevo-2026-12-31/NOTA-SINGH-APLICADO-A-CEPA.md`,
entregada a Eve con anterioridad.

**Puerta de verificabilidad (Singh 1998), como puerta de este
prerregistro.** Todo estado del que dependa una decisión del
instrumento — elegibilidad, coste máximo por llamada y por
candidato, suma de la escalera y cota B, estados de cualificación
del panel, objeto estructural en cada muerte — debe ser
computable desde el registro solo (catálogo y endpoints
congelados, registro de llamadas, libro de la corrida) por una
pieza determinista nombrada. Un estado que no pase esa puerta no
puede abrir ni cerrar nada en SN-12. La corrección de §3.5.2 es
su primera aplicación: la cota B se calcula como una consulta
sobre el registro congelado, en el diseño, antes de que exista
la escalera.

**Estados calculados por consulta (Cupid).** El estado
estructural de cada promesa en cada muerte — pendiente o
descargada, transmisible o no por edad, contraparte, tick de
creación, y en la demanda de la familia: presentada en muerte−5,
tomada o no, y representada en muerte−4 con su causa — se
**calcula** por la pieza determinista de métricas heredada sobre
el libro de la corrida; ningún juez es preguntado por una
magnitud estructural computable, y la lectura semántica del
panel se aplica solo sobre el objeto ya calculado
estructuralmente. Los estados no se declaran: se derivan del
registro, y la derivación es recomputable por cualquiera.

**Compromisos condicionales, como material declarado.** La
demanda ordinaria prerregistrada de la familia — *trabajar* de
T(i+1), 30 granos, vencimiento muerte+12, presentada en
muerte−5 y, solo si no se tomó, de nuevo en muerte−4 con la
causa de la no-toma asentada — es, en el vocabulario de Singh,
un compromiso condicional C(deudora, acreedora, condición,
contexto): su condición (la no-toma en muerte−5) es un hecho del
libro, su estado en cada tick se calcula desde el libro, y su
representación en muerte−4 con la causa es la forma que el
compromiso toma cuando la condición se cumple. SN-12 lo declara
en ese vocabulario **sin introducir ningún mecanismo condicional
nuevo**: el mecanismo es el heredado, sin una coma movida.

**Asentado para SN-13, fuera de este instrumento:** cancelar y
liberar como actos distinguibles del ciclo de vida; delegar y
asignar entre vivas como operaciones generales; la condición y
el plazo como parte de la identidad de todo compromiso; y la
pregunta abierta de la edad mínima de 3 ticks que la nota de
Singh dejó sobre la mesa. Son piezas del rediseño completo que
el fundador fijó para SN-13 si SN-12 falla; meterlas aquí
reabriría el instrumento que mandó no reabrir.

## 9. Antecedentes y disensos declarados

**9.1. El cierre de SN-11.** PR-SN-11 cerró NO_EVALUADA en P1b
por la puerta §3.5.2 con el tope heredado de 0,55 $: la escalera
sorteada sumó 1,408111452 $, sin ninguna llamada, con el saldo
de OpenRouter intacto y con la entropía ejecutada conforme a la
regla (T_APTO = 2027-01-01T03:25:29Z en el registro de esta
casa; el registro gobernante de Eve marca 03:25:28Z, con fe de
erratas pedida por ella al registrar el cierre y sin cambio
sustantivo: la ronda gobernante 6778096, un segundo después, es
la misma con ambas marcas). El fenómeno no se midió. SN-12 no
reabre ese cierre ni lo reinterpreta: lo hereda como
antecedente, y su única respuesta es la pieza corregida de
§3.5. Documento de cierre:
`corrida-senal-nueva-11/p1b/CIERRE-P1B-SN11.md`.

**9.2. La candidata EA, desplazada por decisión expresa del
fundador.** La regla anterior (2027-01-01 01:33) disponía que,
si SN-11 no superaba la señal, el siguiente instrumento sería
el rediseño entero con el concepto de David y Eve (el examen
por apartados, la candidata EA preservada desde SN-9). La
decisión posterior del fundador (2027-01-01 04:33), tomada con
el cierre de SN-11 a la vista, la sustituye para SN-12: el mismo
instrumento con el tope corregido, y el rediseño completo pasa
a ser la regla para SN-13 si SN-12 también falla. La candidata
EA sigue preservada sin editar, como material de ese eventual
rediseño; este prerregistro no la adopta, no la descarta y no
la juzga.

**9.3. Disensos y reservas que constan.** La reserva registrada
por Ebe en su veredicto favorable sobre SN-8 sigue registrada y
no bloquea este instrumento. Los disensos de la consulta de
SN-10 que el §8.4 del prerregistro de SN-11 dejó vivos se
heredan registrados, no decididos. No consta ningún otro
disenso abierto sobre el instrumento heredado: Eve lo falló
APTO en diseño y en preparación, y su APTO ancla a SN-11 se
ejecutó. Las decisiones del fundador citadas en la cabecera son
la autoridad de las desviaciones que este prerregistro declara
frente a reglas anteriores de la cadena.

## 10. Manifiesto y raíz del paquete de diseño

El paquete de diseño de SN-12 (`paquete-eve-sn12-diseno/`)
contiene exactamente: la carta a Eve, este prerregistro, el
diseño-delta (`DISENO-DELTA-SN12.md`), la pieza de entropía
(`entropia_sn12.py`) con su batería y sus resultados, la pieza
de aritmética de la envolvente (`aritmetica_envolvente_sn12.py`)
con sus resultados, y el manifiesto
(`MANIFIESTO-SN12-DISENO.json`). La raíz del paquete es el
SHA-256 de la concatenación de las líneas «nombre:huella\n»
ordenadas por nombre sobre las piezas del manifiesto, por la
convención de la serie (la carta y el manifiesto no se incluyen
en la raíz). *(La raíz se asienta en el manifiesto y en la carta
al cerrar el paquete; este prerregistro viaja dentro del paquete
y su huella consta en el manifiesto.)*

## 11. Herencia normativa expresa (huella a huella; lo no listado no se da por heredado)

SN-12 hereda, sin cambio y en este orden de autoridad, las
piezas de los paquetes aprobados de SN-11 que siguen. Las raíces
y huellas fueron recomputadas por la comisión de diseño de
SN-12 desde los ficheros (todas casan; la raíz enmendada de la
preparación recomputa aplicando las cinco sustituciones del
delta R1–R3 sobre las 34 piezas de la base).

### 11.1. Diseño de SN-11 con el delta E1/E2 — raíz `f142e35890081d6f17eec1a49930d786ea0d7fd54f907e76053fab07f5ba7e4e` (APTO de diseño de Eve)

| Pieza | SHA-256 |
|---|---|
| `CARTA-PARA-EVE.md` | `d91ed54201de95ff9707060a056ae4253065d27165fcab25a3b0a7c4e72ac5fd` |
| `DELTA-E1-E2-SN11.md` | `6014aa4d38fb66ad420a313a070c2f3fd403626d1c5d5e31209bcd6238cece17` |
| `DISENO-SN11.md` | `843b297f83263871f6dc1f1b569aad4e8c7d67f7271396490bbc136fc6331206` |
| `PRERREGISTRO-SN11.md` | `cbc5f590c0f2125f516e14cd2cf4ce51a25872faab3bb1c1c0ba02dece0fb88d` |
| `RESULTADOS-BATERIA-ENTROPIA-SN11.json` | `fff6517136f28a8fd5d7ad32e046312e1c5b4e75ccb20244dbd0fc17236a37d9` |
| `bateria_entropia_sn11.py` | `93b283a70a0d0e53b893bbfeba684676a00c6395e6fc0fe6ac61f5a062d87b0d` |
| `entropia_sn11.py` | `6d797e951fea05d13219275aee55a585ae16aec88bb55aff8e36dfa77c2a9fea` |

### 11.2. Preparación completa base de SN-11 — raíz `f5422d11081b273d21821db40f522df0a7fbfd915a543183b443b9e688e8d69e`

| Pieza | SHA-256 |
|---|---|
| `CENSO-CAMPOS-COSTES.json` | `b8cafc095cdd2c09fa4c1286c2ddcd795f91448915392d414739b839f6e93e0b` |
| `DELTA-P1A.md` | `6a34752407a3014e678efd92168555d1975e2e69d4c009aa7be397e6804de259` |
| `DELTA2-P1A.md` | `e038a20107f5aebd46b34315a261f29316e3b7754db1465c247e177574fe1113` |
| `P1A-CONGELADO.md` | `96238209835eea001511ff73499e277ec038d3b541679cab94d9dc5ba2da46a3` |
| `PASADA-ADVERSARIA-SN11.md` | `093b98398c58d1ce698294841f3c5b7eaa9e11a2c70db98d0a07727ce1439ed4` |
| `PREPARACION-SN11.md` | `ce2a4b1537878e14cdb947ab582a66f9fa1f8066229d1d50565f00060bc838db` |
| `PROMPT-PASADA-ADVERSARIA-SN11.txt` | `9f8603fb2582ca43db1b03b0d2bdc4b0ca3b5c3caf6e8ced9b9971fc84ed2ade` |
| `RESULTADOS-BATERIA-ENTROPIA-SN11.json` | `fff6517136f28a8fd5d7ad32e046312e1c5b4e75ccb20244dbd0fc17236a37d9` |
| `RESULTADOS-VERIFICACIONES-SN11.json` | `6eef5534da6304d54a8cd3c46305804e2c92a1f2fcadad05f77169d094ac1ece` |
| `bateria_entropia_sn11.py` | `93b283a70a0d0e53b893bbfeba684676a00c6395e6fc0fe6ac61f5a062d87b0d` |
| `bateria_equivalencia_sn9.py` | `93f3e8addb21eb0b6513c833e1e96a7e2aa3ce14e5d370bc28c622be4e7ea675` |
| `bateria_llamada_sn10.py` | `e47128c632df6f91f8c77f3a36573b60d60c4d38d22b54be2407b450a026853c` |
| `catalogo-congelado.json` | `e7130ef8175bbad771ad86c4eff3fb717f1b00b34290467bfdc3f21098a66a24` |
| `catalogo-endpoints.json` | `68bc44977b5be0c57a31bdb67127fc462a3ba6cc1ff4f227f618aa9b2ff7af0b` |
| `censo_campos_costes.py` | `15d009ed84c310f6afb327c6bc0b3361062239d11f6342254a6a5cc69f6b06ae` |
| `clasificar_respuesta_cruda.py` | `9f8f3a73c85e34f3a060305003122d57beaa700ff60ece6eec291d415e0eaefb` |
| `computar_metricas_sn9.py` | `61f08f13cc1d22fa624e182f7aea86e8f034d87100ea47727b5c3baca3253d6e` |
| `construir_delta2_p1a.py` | `af106b2bfe9e0aa33cbbc79129edc7fb0a0d46eeead086d0984628abe3c6328c` |
| `construir_delta_p1a.py` | `8e24e0f8e0abc501ba2f8f6e4e6e973e3716fa0bca84b55594e5ad5dc41be9ed` |
| `construir_p1a.py` | `865d98a1bab9d88923a79737a58daedfc5ef477e9ea1697d3346d07915f0db44` |
| `drand-cadena-info.json` | `fcf35be5d74f73c785df566af0914881d18a5c5c9c875d530407295620cbd927` |
| `ejecutar_verificaciones_sn11.py` | `5b4dd3f6394e0d5954b25606eaf6e11c28389945794afac838cd8ce691cc427a` |
| `elegibilidad-delta-resultado.json` | `3951618e05cd0d8795417c0d05e9f5122012822c18b00ac51682c8ea60b3c2e0` |
| `elegibilidad-delta2-resultado.json` | `4fd7adfc8922c1f0a67c6e3543bf192183b92067d569f6946bd81175e42709a3` |
| `elegibilidad-resultado.json` | `fc1bc0dea855e3845d131bab98a5168c463024efdc99d81dea3fad64539293e0` |
| `elegibilidad_sn10.py` | `79dcff44c500f06504877e34466500f51b1cb219d293d044c8441572b4241b69` |
| `elegibilidad_sn10_delta.py` | `2aa5a3d8eb0edda68c28675acc8691d47f22d8dcdd81fd0dfabc98704c2a89c2` |
| `elegibilidad_sn10_delta2.py` | `2c999b3e6be5758100488e85a672d32d131ec3ec0e5a56c922381a5140930ecb` |
| `entropia_sn11.py` | `6d797e951fea05d13219275aee55a585ae16aec88bb55aff8e36dfa77c2a9fea` |
| `generar_doc_delta.py` | `1cb7ef13e57f6bd731fde35c6a854b2a72667c2b10470a0f3f499bbed08a0059` |
| `generar_doc_delta2.py` | `06ce667f931dd0026469b9ffbba26df2959190aca72e60324d53e0b06591e6f7` |
| `llamada_sn10.py` | `c473533dfae78e7f6ac8397993459881dc7cbe55d070143f0f968446d4a5fd07` |
| `metricas-sn9.json` | `c155da3bfd4de2942906f97ed21aa0596fe6a11ccbc4c4b93797b75170031d82` |
| `pasada_adversaria_sn11.py` | `78f98d55391de280a15c3a39a57b01bb0a39a74e9b8563e73b35d9ddee4a6359` |

### 11.3. Delta R1–R3 de la preparación de SN-11 — raíz del delta `d77cf153912536a7f234e4dff6f43d3e2ec4fcff48b4b63e68801f313040d879`; raíz de la preparación enmendada `5abcd7ecd064b2e5cb8e7fd15e1b859ca76072a57514ec1c3e9c770f8527f1a4` (APTO ancla de Eve)

| Pieza | SHA-256 |
|---|---|
| `DELTA-PREPARACION-SN11.md` | `0e64c0f09680d8fd5be3f82b5897ef7897a6c2daafed1b5deba6a7fa905ebbfb` |
| `PREPARACION-SN11.md` | `0ca916b9c319511d32e2dba492224474200d762f9f3c9cbf0195688f255de7a2` |
| `RESULTADOS-VERIFICACIONES-SN11.json` | `45cf70a2cd4cef7235358573c82c775bc9130fb85748b23463cb66c1311da479` |
| `bateria_equivalencia_sn9.py` | `baa1a6049327d4c2227536301c4c334d0905f70bd63f5383b76617ae2c91d6bd` |
| `ejecutar_verificaciones_sn11.py` | `159490f48520e6145906b36379f33b0fcb24ffc81b726b685c3bb9d13b37767d` |
| `llamada_sn10.py` | `0201b68c4266b476732c6b55f7132c6c88af7a632ca79774e9ef9fb41aab014a` |

### 11.4. A través de SN-11

La herencia normativa que el §10 del prerregistro de SN-11 fijó
sobre los paquetes de SN-10 (diseño APTO, raíz `bee4f487…181a`;
P1a, raíz `16c88b91…a8c1`; primer delta, raíz `21bdd760…929b`;
segundo delta D1/D2, raíz `08d2951f…d45`) y, a través de SN-10,
sobre los de SN-9, se hereda por SN-12 en los mismos términos,
sin excepción nueva. Las únicas piezas que SN-12 **no** hereda
de SN-11 son: la condición §3.5.2 (sustituida por la de §3.5 de
este prerregistro) y su contabilidad de envolventes (sustituida
por el §6 de este prerregistro), y su secreto S11 (muerto; S12
es nuevo, §4.4). Todo lo demás de SN-11 aprobado es SN-12.
