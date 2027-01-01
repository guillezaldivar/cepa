# PREPARACIÓN COMPLETA DE PR-SN-12 — PAQUETE PREVIO AL APTO ANCLA

> **Estado: paquete cerrado el 2027-01-01, previo al APTO ancla de Eve.**
> El diseño gobernante de SN-12 — el paquete de diseño juzgado (raíz
> `d2168d37…9ffb`) con el delta R1–R5 aplicado (raíz `d75b6049…1b0c`) —
> tiene el APTO de diseño de Eve (su informe
> `cepa-sn12-delta-diseno-veredicto-eve.md`). Este paquete asienta ese
> diseño con APTO (§1), publica el compromiso del secreto nuevo S12
> antes del APTO (§4), asienta la verificación de financiación del
> ciclo con su resultado (§5: cobertura NO a las 05:56; recarga
> efectuada y reverificación con cobertura SÍ a las 06:06) y
> cierra la pasada adversaria de otra familia sobre las
> declaraciones nuevas (§6d, con su pieza). Lo que se pide a Eve es su
> APTO expreso a ESTE paquete nombrando su raíz (la del manifiesto que
> lo acompaña): ese mensaje, y solo ese, será T_APTO, con la definición
> enmendada del §4.2 del prerregistro — la marca registrada en la
> conversación de Eve.

## Qué es este paquete

Es la preparación completa de PR-SN-12, construida sobre la
preparación de SN-11 enmendada (raíz `5abcd7ec…f1a4`, APTO ancla de
Eve sobre ella, con T_APTO = 2027-01-01T03:25:28Z en el registro
gobernante de su conversación; el identificador `e03d85bd` es del
lado de Noa), cuyo instrumento murió en P1b por la puerta §3.5.2
(la escalera sorteada sumó 1,408111452 $ contra el tope prefijado de
0,55 $), sin ninguna llamada y con el saldo de OpenRouter intacto.
SN-12 es el mismo instrumento con la envolvente de cualificación
redimensionada desde los precios reales: la cota demostrada del peor
caso construible es B = 4,37852004 $ y el tope nuevo de la puerta es
4,50 $ (decisión del fundador del 2027-01-01 04:33, asentada en el
diseño). Las envolventes de cualificación (4,50 $) y de juicio
(3,00 $) son topes duros prefijados, no estimaciones: ninguna
llamada puede ejecutarse si el asiento acumulado de la fase más el
coste asentado de la propia llamada supera su tope, y tras T_APTO
ningún tope se mueve (§3.5.2 enmendado, §3c de este documento).

La identificación del ancla es la del §4.2 enmendado del prerregistro
(corrección R1 del delta de diseño): T_APTO es la marca temporal del
mensaje de Eve con su APTO expreso a la preparación completa,
nombrando la raíz del paquete de preparación, tal como quede
registrada en la conversación de Eve. El acuse de recibo, el APTO de
diseño y un APTO condicionado o parcial no anclan. Los
identificadores de mensajes del lado de Noa se citan etiquetados
como tales y no gobiernan. La derivación de T0 corre desde esa
marca, y la batería de entropía (§2) la reproduce sobre el
antecedente real de SN-11 con la marca gobernante.

**Diseño gobernante:** `PRERREGISTRO-SN12.md` en su versión enmendada
(el juzgado con el delta R1–R5 aplicado; las dos raíces, en §1), con
sus piezas de código gobernantes: `entropia_sn12.py` en la versión
del delta y `aritmetica_envolvente_sn12.py`. Donde el texto juzgado
y el delta difieran, gobierna el delta.

**Cómo se lee este paquete:** §1 asienta la herencia completa por
raíces recomputadas, incluido el diseño de SN-12 con su APTO. §2
lista las piezas propias de SN-12 que viajan en el paquete. §3 cita
las secciones del prerregistro que cambian frente a SN-11 (el resto
se hereda sin una coma y se recomputa en §1). §4 publica el
compromiso de S12. §5 asienta la verificación de financiación y lo
que P1b, la puerta de revisión y P2 asentarán antes de la primera
llamada. §6 trae las puertas de verificación de la casa ejecutadas
sobre este paquete. §7 es la tabla afirmación → prueba. §8 asienta
el gasto. §9 cierra con la secuencia desde el APTO.

## 1. Herencia asentada por recomputación

Recomputadas en esta preparación (sección A de
`RESULTADOS-VERIFICACIONES-SN12.json`, generada por
`ejecutar_verificaciones_sn12.py`, que viaja en el paquete):

- Diseño de SN-10 con su delta: raíz
  `bee4f487178785e514a5c4c505b4132aaa62ac9abfdfe0500c489ca3303b181a`,
  8 piezas, huellas y raíz recomputadas exactas.
- P1a de SN-10: raíz
  `16c88b91e30eaa2b1234fe13ebd58722bde42cf35de111cd0acb52706860a8c1`,
  10 piezas.
- Primer delta de P1a: raíz
  `21bdd7608b66a7131632447bdd139fde3c801e2b37033445337dae079955929b`,
  8 piezas.
- Segundo delta de P1a: raíz
  `08d2951ff970cd8b8f9c9e8cdf57e32ca62fbf1fbf576b7e428ca2ca1dc59d45`,
  9 piezas.
- Diseño de SN-11 base: raíz
  `9e51537341287d82b28846cfadffe8981d4e49148095977ccabf5deb6c4d4432`,
  6 piezas.
- Diseño de SN-11 con el delta E1/E2: raíz
  `f142e35890081d6f17eec1a49930d786ea0d7fd54f907e76053fab07f5ba7e4e`,
  7 piezas.
- Preparación de SN-11 base: raíz
  `f5422d11081b273d21821db40f522df0a7fbfd915a543183b443b9e688e8d69e`,
  34 piezas.
- Delta R1–R3 de la preparación de SN-11: raíz propia
  `d77cf153912536a7f234e4dff6f43d3e2ec4fcff48b4b63e68801f313040d879`,
  6 piezas; y la **raíz enmendada de la preparación de SN-11**,
  recomputada aplicando sus sustituciones sobre la base:
  `5abcd7ecd064b2e5cb8e7fd15e1b859ca76072a57514ec1c3e9c770f8527f1a4`
  — la preparación que recibió el APTO ancla de Eve.
- La huella suelta del prerregistro de SN-10 en su versión del delta:
  `5a424a3c2be825f97d2dd74c5bb0f54fded89f920d43bef98b071b7f47be3338`,
  recomputada exacta (sección A3).
- **El diseño de SN-12 juzgado por Eve:** paquete
  `paquete-eve-sn12-diseno/` (7 piezas, `MANIFIESTO-SN12-DISENO.json`), raíz
  `d2168d3743672eee3e8f2359672c95d52829cfa0b6fe5c689cefa5c0001c9ffb`
  — fallado NO APTO todavía, con APTO de fondo condicionado al delta
  R1–R5 (informe `cepa-sn12-diseno-veredicto-eve.md`).
- **El delta de diseño R1–R5 de SN-12:** paquete
  `paquete-eve-sn12-diseno-delta/` (7 piezas,
  `MANIFIESTO-SN12-DISENO-DELTA.json`), raíz
  `d75b60498e7570bc9fd351982fa3d25951b82ba84a9cb85b88d4be47c9de1b0c`
  — con el APTO de diseño de Eve (su informe
  `cepa-sn12-delta-diseno-veredicto-eve.md`). **El diseño gobernante
  de SN-12 es el juzgado con el delta aplicado**; el prerregistro
  gobernante es el del delta (SHA-256
  `6d2e9a03b0334f6d59faa5f0f50aebcefcbe2efb6eb1cd5aa1bda38d5ce2e06b`).

El diseño enmendado queda unívocamente determinado por el par de
manifiestos: las piezas del delta sustituyen a las del mismo nombre
del paquete juzgado y las no enmendadas conservan las huellas del
manifiesto juzgado; no hay un tercer artefacto que asentar. Las dos
raíces de diseño se recomputan en la sección A5 de los resultados
de verificación, exigible para el verde de la corrida.

## 2. Piezas propias de SN-12 que viajan en este paquete

| Pieza | SHA-256 (prefijo…sufijo) | Qué es |
|---|---|---|
| `entropia_sn12.py` | `6dfb43a6…1678` | La entropía de SN-12 en su versión del delta de diseño R1–R5 (cabecera enmendada por R1 con la marca gobernante; el código ejecutable es byte a byte el juzgado, verificado por Eve en su informe). Mismo mecanismo que SN-11 (E de drand, ronda estrictamente posterior a T_APTO, cadena de reservas R+1…R+30, derivaciones por HMAC-SHA256); el literal de instrumento es `SN12-*`. |
| `bateria_entropia_sn12.py` | `20e0c033…9d8` | Su batería diferencial (19 chequeos), en la versión del delta: reproduce la ejecución real de SN-11 desde la marca gobernante de Eve (03:25:28Z; la ronda gobernante 6778096 cae dos segundos después). |
| `RESULTADOS-BATERIA-ENTROPIA-SN12.json` | `7df6c85b…c1e5` | Sus resultados: 19/19 en verde; la pieza es idéntica en el paquete juzgado y en el del delta, y la batería la regenera byte a byte desde los bytes gobernantes. |
| `aritmetica_envolvente_sn12.py` | `984c4bbe…c829` | La aritmética ejecutada de la envolvente: cota B sobre todo el universo elegible, sin constantes escritas a mano (precios del registro congelado, formato del prompt y conteos de la escalera real de SN-11). |
| `RESULTADOS-ARITMETICA-ENVOLVENTE-SN12.json` | `89b7f039…aa34` | Sus resultados: 12/12 en verde; B = 4,37852004 $ ≤ 4,50 $, margen 0,12147996 $. |
| `verificar_herencia_sn12.py` | `2f5b41ed…35f6` | La verificación de herencia de la fase de diseño (las cuatro raíces de SN-11 recomputadas); el script vive en este paquete y las raíces que reporta se recomputan independientemente en las secciones A–A2 del runner. |
| `RESULTADOS-VERIFICACION-HERENCIA-SN12.json` | `25af7dfd…fb46` | Sus resultados: todo coincide; la pieza casa con la del expediente. |

Las demás piezas del paquete son las heredadas de la preparación
enmendada de SN-11, byte a byte (25 piezas verificadas contra la
raíz enmendada `5abcd7ec…f1a4` al construir este paquete; la
integridad de las copias propias de SN-12 contra sus fuentes
gobernantes se verifica en la sección A4 de los resultados).

## 3. Lo que cambia frente a SN-11 (texto gobernante)

El prerregistro citado en esta sección es el gobernante: el juzgado
con el delta R1–R5 aplicado. Todo lo no citado se hereda de SN-11
sin una coma (prerregistro, mecánica de la corrida, libros,
predicados, juicio, publicación).

### 3a. §1.1 — identidad del instrumento (sustitución)

> «El instrumento es PR-SN-12. Hereda de PR-SN-11 (preparación
> enmendada con raíz
> `5abcd7ecd064b2e5cb8e7fd15e1b859ca76072a57514ec1c3e9c770f8527f1a4`,
> APTO ancla de Eve sobre ella) todo lo no sustituido
> expresamente en este prerregistro. SN-11 cerró NO_EVALUADA por
> la puerta §3.5.2 en P1b: la escalera sorteada sumó 1,408111452 $
> contra el tope prefijado de 0,55 $; no hubo ninguna llamada y el
> saldo quedó intacto. Lo que SN-12 sustituye: el §3.5.2 (la
> envolvente de cualificación, redimensionada en el diseño de
> SN-12 con cota demostrada sobre el universo elegible completo),
> el §3b (el secreto gobernante pasa a ser el compromiso de S12,
> publicado en la preparación de SN-12) y el instrumento de
> entropía (el de SN-12, con sus literales). Todo lo demás — la
> mecánica de la corrida, los libros, los predicados, el juicio,
> la publicación — se hereda sin una coma.»

### 3b. §3b — secreto gobernante (sustitución)

> «El secreto gobernante de SN-12 es S12, generado para este
> instrumento. Su compromiso SHA-256 se publica en la preparación
> completa de SN-12 (§4 de ese documento) antes del APTO ancla, y
> es el único compromiso que gobierna la derivación de la semilla
> de corrida de SN-12. Los compromisos de S (SN-10) y de S11
> (SN-11) no gobiernan nada en SN-12: ambos secretos quedaron sin
> revelar y sin usar en sus instrumentos, y así se quedan. La
> mecánica de derivación es la heredada sin una coma: semilla de
> corrida = HMAC-SHA256(clave = S12, mensaje = E en hexadecimal
> minúscula de 64 caracteres).»

### 3c. §3.5.2 — envolvente de cualificación (sustitución)

La condición 2 del §3.5 gobernante (el §3.5.2 de esta serie),
literal:

> «**Encaje del peor caso — TEXTO NUEVO, la única pieza cambiada
> del instrumento:** la suma, sobre todos los candidatos de la
> escalera, de su coste máximo de cualificación — (2 libros × 1
> llamada + 1 posible rescate por candidato, §3.6 heredado) ×
> coste máximo por llamada con la cota completa — es
> **≤ 4,50 $**. Este tope se fijó en el diseño de SN-12 por
> encima de la cota demostrada **B = 4,37852004 $** sobre el
> universo elegible congelado (suma de los 20 mayores máximos
> por dominio del coste máximo por candidato; demostración y
> ejecución en el diseño-delta de SN-12, §3.2, y en
> `RESULTADOS-ARITMETICA-ENVOLVENTE-SN12.json`), de modo que
> **ninguna escalera construible con la regla heredada puede
> violarlo**. La verificación de P1b recomputa la suma de la
> escalera real y, como parte de la misma verificación,
> recomputa B desde el registro congelado identificado por su
> huella (`4fd7adfc…09a3`) y comprueba que el universo de la
> preparación de SN-12 es el mismo del diseño; si el universo
> difiriera del congelado, la aritmética del diseño no aplica,
> la discrepancia se asienta y se detiene antes de cualquier
> llamada. **Alcance de la regla del dinero (corrección R2):**
> un cambio de envolvente, de tope o de universo solo puede
> hacerse **antes de T_APTO**, por delta de diseño o de
> preparación con APTO expreso de Eve. **Tras T_APTO**, una
> discrepancia de universo o una cifra que rompa el tope cierra
> el ciclo conforme a la regla prefijada (§3.7 heredado) o
> exige un instrumento nuevo: el fundador **no** rescata SN-12
> subiendo el tope con la escalera ya conocida. Lo que el
> fundador sí puede hacer sin tocar el instrumento es aportar
> liquidez para el suelo de OpenRouter, asentado como tal
> (aportación de liquidez, no cambio de envolvente ni de
> tope).»

El alcance de la regla del dinero va dentro de la propia
condición citada (corrección R2), no en un texto aparte.

Qué cambia y qué no: el tope pasa de 0,55 $ a 4,50 $ porque el de
SN-11 se fijó sin la aritmética del peor caso y el diseño de SN-12
lo redimensiona con la cota B ejecutada sobre el universo elegible
completo (157 modelos en 88 dominios, precios del registro
congelado, el formato exacto del prompt de cualificación y los
conteos de la escalera real ejecutada en SN-11). Las condiciones
del §3.5 siguen pudiendo cerrar el instrumento en P1b sin ninguna
llamada (escalera corta, libros, entropía, discrepancia de
universo); lo que no puede caer sobre el universo congelado es la
condición 2, en palabras del propio §3.5 gobernante: «Con el tope
nuevo, la condición 2 no puede ser la que caiga sobre el universo
congelado: es una propiedad demostrada del universo, no una
esperanza sobre el sorteo». Las envolventes de fase del §6
gobernante (cualificación ≤ 4,50 $; juicio ≤ 3,00 $) siguen siendo
topes duros sobre el gasto real. El juicio conserva su envolvente
de 3,00 $ y su regla de comprobación previa por llamada, sin
cambios.

Distinción que el §7 enmendado (corrección R4) obliga a dejar
asentada aquí: SN-11 activó la cláusula §7 solo formalmente — su
cierre fue por una envolvente mal dimensionada, sin ninguna llamada
y sin evidencia alguna sobre legibilidad — y por tanto **no
establece diagnóstico de legibilidad**. Si SN-12 no lograra asentar
el panel o cayera por banquillo o legibilidad, el diagnóstico de la
§7 se aplicaría entonces, sobre la evidencia de SN-12. La regla del
fundador sobre el instrumento siguiente (si SN-12 falla, SN-13 será
el rediseño completo con la candidata EA como núcleo de juicio)
gobierna el paso siguiente sin convertir el fallo de envolvente de
SN-11 en un hallazgo de legibilidad.

### 3d. §3d — marco de Singh incorporado (sección nueva del diseño)

> «Por la regla del fundador del 2027-01-01 03:34, este
> instrumento incorpora del trabajo publicado de Munindar P.
> Singh dos piezas, y solo dos, declaradas aquí para que su
> incorporación sea comprobable y no decorativa: (1) el test de
> verificabilidad como disciplina de prerregistro — todo estado
> de promesa del instrumento (panel asentado, envolventes,
> veredictos) es calculable desde el libro y los asientos
> publicados, sin apelar a estado fuera del registro; SN-12 lo
> cumple por construcción heredada: cada puerta se decide sobre
> asientos que se publican íntegros — y (2) los estados de los
> compromisos calculados por consulta sobre el registro — el
> estado de cada compromiso del instrumento (la envolvente
> consumida, la escalera, el panel) se obtiene consultando los
> asientos, no de un contador separado que pudiera divergir. Los
> compromisos condicionales de Singh quedan citados como material
> de mecanismo para instrumentos futuros; no se incorporan a la
> mecánica de SN-12, que no cambia. El mérito de Cepa sigue
> siendo de su fundador; Singh se cita como fuente de estas dos
> piezas.»

### 3e. Lo que no cambia

La mecánica de la corrida (libros, predicados, tipificación,
clasificación de respuestas crudas, llamada y su batería), la
elegibilidad por etapas (202 → 159 → 157 en 88 dominios), el censo
de campos de cargo, el juicio y la publicación se heredan de SN-11
sin una coma. La concatenación de la escalera es la heredada y
ejecutada en SN-11, escrita exacta en el §3 del prerregistro
gobernante (corrección R3): `semilla_orden` ‖ "modelo" ‖ `id` para
el orden de candidatos y `semilla_orden` ‖ "dominio" ‖ `dominio`
para el orden de dominios, con los campos `id` y `dominio` del
registro congelado; ninguna pieza gobernante usa otra forma. SN-12
no introduce esperas fijadas por reloj: la entropía se resuelve por
la primera ronda pública tras el APTO, como en SN-11, y la única
espera residual es la de esa ronda — entre 1 y 30 segundos por
construcción, como declara el propio §4.2 gobernante —, que es el
mecanismo de entropía y no una espera de diseño; las demás esperas
posibles son revisiones de personas.

## 4. Compromiso de S12, publicado antes del APTO

El secreto S12 se generó en el PC del fundador el 2027-01-01, a las 05:22:22 +0100 (hora del PC)
con el generador preparado para esta fase: 32 bytes aleatorios
(`secrets.token_hex(32)`) escritos como su hexadecimal minúscula de
64 caracteres; el fichero guarda exactamente esa cadena (64 bytes
UTF-8) y el compromiso es el SHA-256 sobre esos 64 bytes. Vive solo
allí:
`C:\Users\guill\cepa-senal-nueva-12\S12-secreto-sn12.txt` (64 bytes;
no sale del PC, no viaja en este paquete ni se revela hasta la fase
de revelado, con la confirmación expresa previa de Eve). Su
compromiso, publicado en este paquete antes del APTO ancla:

**compromiso_sha256(S12) = `ee29930a333450223de92f7833f4953820b880180adb5959f1f06bc299925ea9`**

La pieza `compromiso-s12-sn12.json` viaja en este paquete con la
fecha de generación, la ruta declarada y la huella del generador
empleado. El orden queda así fijado y es comprobable: primero el
compromiso (este paquete), después el APTO (T_APTO), después la
entropía (la primera ronda pública estrictamente posterior), después
la derivación. S y S11 quedan muertos sin revelar: no se leen, no se
usan y no gobiernan nada en SN-12 (§3b sustituido).

## 5. Lo que P1b, la puerta de revisión y P2 asentarán antes de la primera llamada

Nada de lo que sigue se declara cumplido antes de tiempo: P1b (paso
5 de la secuencia del §5 del prerregistro), la revisión expresa de
Eve de P1b (paso 6, puerta expresa por la corrección R5) y la
primera llamada de P2 (paso 7) verificarán y asentarán, antes de
ejecutarse:

1. La escalera mecánica produce ≥ 18 candidatos bajo el §3.5.1,
   construida con la concatenación exacta del §3 del prerregistro
   gobernante (`semilla_orden` ‖ "modelo" ‖ `id`;
   `semilla_orden` ‖ "dominio" ‖ `dominio`, campos del registro
   congelado); la verificación §3.5 asienta la suma, sobre los
   candidatos de la escalera sorteada, de su coste máximo de
   cualificación contra el tope de 4,50 $ (condición 2 del §3.5
   gobernante), recomputando B desde el registro congelado y
   comprobando que el universo es el del diseño; los
   libros se generan con `construir_libros_cepa_sn9.py` y se
   tipifican con la equivalencia demostrada (40/40 contra la pieza
   heredada de SN-9).
2. El dominio de la semilla de corrida coincide con la derivación
   de la fase de entropía: semilla = HMAC-SHA256(clave = S12,
   mensaje = E), con E tomada de la primera ronda pública de drand
   cuyo `round_start` sea **estrictamente posterior** a T_APTO —
   la marca registrada en la conversación de Eve —, verificada en
   tres lecturas independientes del punto de anclaje público y de
   dos espejos, con la cadena de reservas R+1…R+30 fijada por la
   misma regla y la ronda gobernante identificada con la marca de
   Eve, como reproduce la batería de entropía sobre el antecedente
   de SN-11.
3. Los predicados estructurales de los libros (P1–P6) se evalúan
   antes de cualquier llamada, y todo el paquete P1b — escalera,
   verificación §3.5 con recomputación de B, derivaciones y
   compromiso público de la semilla de corrida, libros y
   predicados estructurales — pasa la puerta del paso 6: la
   revisión expresa de Eve. Sin esa revisión expresa, ninguna
   llamada.

   *Nota de lectura de la condición 3 del §3.5:* esa condición
   («los libros… han pasado la revisión expresa de Eve de la fase
   P1b, puerta expresa del §5 paso 6») es la puerta misma, y el
   propio §3.5 la anota así: «la exigencia ya estaba; el delta la
   declara puerta expresa de la secuencia». En el paso 5 se
   verifican las condiciones evaluables sin la revisión (1, 2 y 4)
   y se ensambla el paquete P1b completo; la condición 3 se cumple
   en el paso 6, con la revisión, antes de cualquier llamada. Si la
   revisión no llega o no aprueba, no hay llamada y el cierre se
   asienta por la puerta de revisión. Esta nota no enmienda el
   prerregistro: declara la lectura que su propia secuencia impone,
   a la vista de Eve por si la falla en otro sentido.

**Verificación de financiación** (paso 2 de la secuencia del §5 del
prerregistro; corrección R2): ejecutada el 2027-01-01 leyendo el
saldo de la cuenta de OpenRouter desde el PC del fundador (endpoint
de créditos de la API), con la clave que el propio instrumento
localiza con su búsqueda gobernante (la de `llamada_sn10.py`
heredada: entorno o barrido acotado del home); un censo interno
previo comprobó que en ese espacio de búsqueda hay una sola clave
y que es la del instrumento. El exigible del ciclo es **9,50 $**
(suelo de 2,00 $ + envolventes restantes: cualificación ≤ 4,50 $ y
juicio ≤ 3,00 $). **Resultado de la primera verificación
gobernante, a las 05:56 CET: cobertura NO.** La recarga se pidió
al fundador conforme a la regla de la casa — el dinero no bloquea
en silencio: se pide — y este paquete no se entregó ni se pidió
el APTO mientras tanto. **Reverificación tras la recarga,
repetida el 2027-01-01 a las 06:06 CET con la misma búsqueda
gobernante y la misma fuente: cobertura SÍ** del exigible de
9,50 $, con el suelo de 2,00 $ intacto (la lectura cubre también
el objetivo con el margen de la envolvente de preparación,
10,30 $). La cifra exacta
del saldo no consta en este paquete por regla de la casa; constan
la cifra exigible, la cobertura, la fecha y la fuente. Nota de
secuencia, a la vista: una primera lectura de las 05:21, hecha con
una búsqueda de clave sin acotar distinta de la gobernante, leyó
otra cuenta presente en el PC y dio cobertura SÍ; esa lectura no
gobierna — la cuenta del instrumento es la del censo — y queda
corregida por esta.

Las condiciones de apertura de la corrida (§3.5 del prerregistro
gobernante) no se declaran cumplidas por este paquete: se asentarán
una a una cuando ocurran.

## 6. Puertas de verificación ejecutadas sobre este paquete

### 6a. Equivalencias y herencia, ejecutadas (puertas 1 y 3)

`ejecutar_verificaciones_sn12.py` corre sobre este paquete y escribe
`RESULTADOS-VERIFICACIONES-SN12.json` (ambas piezas viajan). En
verde:

- **A–A3:** las raíces heredadas recomputan exactas (diseño de
  SN-10 con su delta, P1a, sus dos deltas, diseño de SN-11 base y
  con delta, preparación de SN-11 base y la raíz enmendada
  `5abcd7ec…f1a4` recomputada aplicando las sustituciones del delta
  R1–R3) y la huella suelta del prerregistro de SN-10 en su versión
  del delta casa.
- **A4:** las copias de las piezas propias de SN-12 casan con sus
  fuentes gobernantes: la entropía, su batería y sus resultados,
  contra el paquete del delta de diseño R1–R5; la aritmética de la
  envolvente y sus resultados, contra el paquete de diseño juzgado;
  los resultados de la verificación de herencia, contra el
  expediente (el script de esa verificación vive en este paquete y
  sus raíces se recomputan en A–A2).
- **A5 (exigible):** las raíces de los dos paquetes de diseño de
  SN-12 recomputan exactas contra sus manifiestos: la juzgada
  `d2168d37…9ffb` y la del delta `d75b6049…1b0c`.
- **B:** las baterías diferenciales se ejecutan como subprocesos:
  entropía de SN-12 **19/19** sobre los bytes gobernantes del delta,
  con los resultados regenerados byte a byte idénticos a la pieza
  (idéntica en el paquete juzgado y en el del delta); aritmética de
  la envolvente **12/12** (B = 4,37852004 $ ≤ 4,50 $, margen
  0,12147996 $), resultados regenerados byte a byte idénticos;
  llamada **22/22**; clasificador incorporado **22/22**;
  equivalencia de tipificación contra la pieza heredada de SN-9
  **40/40**.
- **C:** la elegibilidad se reproduce por etapas ejecutando el
  código gobernante en su carpeta (202 → 159 → **157** finales en
  **88** dominios), sin mutación del fichero de resultados.
- **D:** el censo mecánico de campos de cargo se regenera
  ejecutando la pieza generadora sobre una copia en carpeta
  temporal y se compara byte a byte con la pieza que viaja: idéntico
  (ver la declaración de sello en §6c).

### 6b. Lo que la batería de entropía demuestra (y lo que no)

La batería corre la implementación gobernante de la entropía contra
la ejecución real de SN-11 leída desde la marca gobernante de Eve
(03:25:28Z): reproduce E bit a bit desde la ronda gobernante
6778096, verifica la regla del estrictamente posterior (la ronda
que empieza exactamente en T_APTO no sirve; la anterior tampoco),
la cadena de reservas y las derivaciones HMAC con vectores
independientes. No demuestra nada sobre SN-12 que aún no ha
ocurrido: la ronda gobernante de SN-12 se fijará tras el APTO con
la misma regla y las mismas tres lecturas.

### 6c. El censo de campos de cargo (declaración de sello)

El censo que viaja (`CENSO-CAMPOS-COSTES.json`, generado por
`censo_campos_costes.py`) es el censo heredado de la preparación de
PR-SN-11: su sello interno dice «instrumento: PR-SN-11» porque se
generó en aquella fase, sobre el mismo universo y los mismos
ficheros de costes que SN-12 hereda sin cambios. En esta preparación
se ha verificado de las dos maneras ejecutables: la pieza casaba
byte a byte con la de la preparación enmendada de SN-11 al construir
el paquete, y la sección D del runner la regenera ejecutando el
generador y la compara byte a byte con la que viaja — idéntica. La
decisión al cierre de esta preparación, declarada también en la
carta: el censo viaja como **censo heredado de PR-SN-11**, con su
sello declarado en esta sección; no se regenera bajo raíz de SN-12
porque su objeto (el universo y los formatos heredados) no ha
cambiado, y regenerarlo produciría el mismo fichero con un sello de
otra fase. Si Eve prefiere el censo regenerado bajo raíz de SN-12,
es un delta de una pieza.

### 6d. Pasada adversaria independiente (puerta 4)

Ejecutada el 2027-01-01 desde el PC del fundador contra
**x-ai/grok-4.7**, modelo frontera de otra familia, por
OpenRouter: una llamada, sin continuaciones, con el prompt
construido por `construir_pasada_adversaria_sn12.py` (la huella
del prompt se asienta en la pieza de la pasada) sobre las declaraciones nuevas de SN-12:
la envolvente y la cota B, los cinco cierres del delta R1–R5 tal
como quedan plegados en este documento (ancla, alcance del dinero,
concatenación exacta, distinción de la §7, puerta de revisión de
P1b), la sustitución del secreto gobernante, la incorporación de
Singh y la verificación de financiación. Coste asentado desde
`usage.cost`: **0,333844 $**, dentro de la envolvente de
preparación (≤ 0,80 $). La pieza `PASADA-ADVERSARIA-SN12.md` trae el
modelo, la huella del prompt, el coste, la respuesta íntegra y el
cierre punto por punto de cada hallazgo; el lanzador
`pasada_adversaria_sn12.py` y el prompt viajan en el paquete.
La pasada falsó 8 de las 15 declaraciones. Cinco cazaban defectos
reales de este documento — raíces de §1 que no eran las
recomputadas, una cita del §3.5.2 que no era el texto gobernante,
el total de 8,30 $ mal desglosado, el formato de S12 mal descrito
y dos remisiones rotas (D1, D4, D15, D10, A2, A3) —, corregidos en
el texto antes de cerrar y asentados uno a uno en la pieza; las
demás se cierran punto por punto en ella con el texto gobernante
en la mano, y las tres «no verificables desde el texto» (D2, D7,
D12) dependen de ejecuciones que viajan en este paquete
(secciones B, C y D de los resultados de verificación; la
verificación del delta de diseño, 25/25). El resumen interno con saldos se queda en el PC;
de la llamada solo viajan modelo, huella, coste y respuesta.

## 7. Tabla afirmación → prueba

| Afirmación | Prueba ejecutada |
|---|---|
| La herencia de SN-12 es la aprobada, sin sustituciones mudas | §1; secciones A–A4 de `RESULTADOS-VERIFICACIONES-SN12.json` |
| El diseño gobernante (juzgado + delta R1–R5) tiene el APTO de diseño de Eve y sus dos raíces recomputan | §1; sección A5 (exigible); informe de Eve `cepa-sn12-delta-diseno-veredicto-eve.md` |
| La entropía de SN-12 deriva E y la semilla como se declara, con la regla del estrictamente posterior | Batería de entropía 19/19 sobre los bytes gobernantes, resultados byte-idénticos (§6a, §6b) |
| Ninguna escalera construible supera el tope de 4,50 $ | Aritmética de la envolvente 12/12: B = 4,37852004 $ sobre el universo completo (§3c, §6a) |
| T_APTO es solo el mensaje de APTO expreso a la preparación nombrando su raíz, registrado en la conversación de Eve | §4.2 del prerregistro gobernante (corrección R1); §3 de este documento |
| El alcance de la regla del dinero está fijado: sin rescate tras T_APTO; solo liquidez para el suelo | §3.5.2 y §6 del prerregistro gobernante (corrección R2); §3c y §5 de este documento |
| La concatenación de la escalera es la exacta heredada, sin formas alternativas en piezas gobernantes | §3 del prerregistro gobernante (corrección R3); §3e y §5 de este documento |
| SN-11 no establece diagnóstico de legibilidad; la §7 se aplicaría sobre evidencia de SN-12 | §7 del prerregistro gobernante (corrección R4); §3c de este documento |
| P1b no puede llegar a una llamada sin la revisión expresa de Eve | §5 del prerregistro gobernante, pasos 5–7 (corrección R5); §5 de este documento |
| El secreto gobernante es S12 y su compromiso precede al APTO | §4 de este documento; pieza `compromiso-s12-sn12.json` |
| La verificación de financiación se ejecuta antes de pedir el APTO y se asienta con su resultado | §5 de este documento: cobertura NO a las 05:56 del 2027-01-01 sobre la cuenta del instrumento; recarga pedida y efectuada; reverificación a las 06:06 con cobertura SÍ |
| La incorporación de Singh es la declarada y no otra | §3d de este documento contra el §3d del prerregistro gobernante |
| La elegibilidad cierra en 157 modelos / 88 dominios | Sección C de los resultados (reproducción por etapas) |
| El censo de campos está cerrado y se declara heredado | Sección D de los resultados (regenerado byte-idéntico); declaración en §6c |
| Ninguna declaración nueva sale sin intento de falsación independiente | Pasada adversaria de x-ai/grok-4.7 cerrada en §6d y en `PASADA-ADVERSARIA-SN12.md`; coste 0,333844 $ |

## 8. Gasto

Gasto del ciclo de SN-12 hasta este paquete: diseño 0 $; delta de
diseño 0 $; preparación: **0,333844 $** (la pasada adversaria
de la §6d, única llamada de pago de la fase). Total del ciclo hasta
aquí: **0,333844 $**. La generación de S12, la verificación de
financiación y las baterías son locales (0 $). El suelo de 2,00 $
queda intacto: el lanzador de la pasada lo guarda antes de llamar
(el saldo de la cuenta del instrumento queda por encima del suelo
tras la pasada) y la verificación de financiación de §5 se repitió
después de la pasada con el resultado que allí consta: cobertura
NO del exigible a las 05:56, recarga pedida y efectuada, y
reverificación tras la recarga con cobertura SÍ a las 06:06. La envolvente total de peor caso del
instrumento sigue siendo 8,30 $ (preparación ≤ 0,80 $ +
cualificación ≤ 4,50 $ + juicio ≤ 3,00 $, §6 del prerregistro
gobernante), con el suelo de 2,00 $ como línea aparte fuera de ese
total; el exigible de financiación de 9,50 $ es otra suma: suelo
(2,00 $) más las envolventes restantes tras la preparación
(4,50 $ + 3,00 $). La guarda contra el descubierto a mitad de
corrida es el paso 2 del §5 gobernante — antes del APTO, saldo o
compromiso de recarga que cubren el suelo más las envolventes
restantes — más la regla permanente del fundador del 2027-01-01
05:11: ninguna corrida empieza sin verificar antes que el saldo
cubre su exigible; si no cubre, la recarga se pide antes, no se
descubre a mitad.

## 9. Secuencia desde aquí

1. Entrega de este paquete a Eve por el chat principal.
2. Su APTO expreso a este paquete nombrando su raíz: ese mensaje,
   registrado en su conversación, es T_APTO y abre T0.
3. Entropía: la primera ronda pública de drand con `round_start`
   estrictamente posterior a T_APTO (sin esperas fijadas por reloj:
   la derrota del reloj de 24 h de SN-10 no se repite).
4. P1b (paso 5): escalera, verificación §3.5, derivaciones, libros y
   predicados, con su asiento completo.
5. Revisión expresa de Eve del paquete P1b (paso 6, puerta): sin
   ella, ninguna llamada.
6. P2 (paso 7): cualificación con la envolvente dura de 4,50 $ y
   confirmación expresa.
7. Probe único, revelado de S12 (Eve recomputa el compromiso desde E
   y S12 antes de confirmar), corrida sellada, juicio y publicación
   íntegra.

Si SN-12 cierra sin superación limpia, rige la decisión del fundador
del 2027-01-01 05:09: SN-13 será el rediseño completo con la
candidata EA (examen por apartados de David y Eve) como núcleo de
juicio.

Barrido propio de este paquete antes de copiarlo a la carpeta
compartida: **completo y limpio** — 0 menciones al proyecto
hermano privado (sin distinción de mayúsculas), 0 citas ni
resúmenes de conversaciones privadas, 0 segundo apellido del
fundador, 0 saldos exactos ni cifras deducibles, 0 claves, 0
correos; sin S12 (solo su compromiso) y sin semilla alguna (no
existe E ni semilla derivada en esta fase). La única ruta local
que aparece en el paquete es la del fichero del secreto en el
PC, declarada en el §4 de este documento (y citada con ella en
el prompt de la pasada): es la dirección del fichero, no su
contenido, y se declara aquí para que la afirmación del barrido
sea exacta. Las únicas apariciones del patrón de clave son la
expresión de localización de los lanzadores y las claves
sintéticas de las baterías, como en los paquetes anteriores de
la serie.
