# PASADA ADVERSARIA DE LA PREPARACIÓN DE PR-SN-12 (puerta 4 de la casa)

**Qué es esta pieza:** el cierre de la pasada adversaria
independiente sobre las declaraciones nuevas de SN-12, exigida por
la puerta 4 de la casa (toda afirmación de equivalencia o herencia
y toda declaración semántica nueva sale con un intento de
falsación ejecutado por un modelo frontera de otra familia). Trae
el modelo, la huella del prompt, el coste, el cierre punto por
punto de cada hallazgo y, al final, la respuesta íntegra.

## La llamada

- **Modelo:** `x-ai/grok-4.7` (otra familia), por OpenRouter,
  desde el PC del fundador. Una llamada, sin continuaciones;
  `finish_reason: stop`; duración 777,9 s.
- **Prompt:** construido por `construir_pasada_adversaria_sn12.py`
  (viaja en el paquete como `PROMPT-PASADA-ADVERSARIA-SN12.txt`):
  63.095 bytes, SHA-256
  `7979bd470ec0b1efc8556dc4cc79102cc5f6a5c785424f68e0fb00eb9b11fad3`.
  Su encargo: falsar las 15 declaraciones nuevas de SN-12 (la
  envolvente y la cota B, los cinco cierres del delta R1–R5 tal
  como quedan plegados en el documento de preparación, la
  sustitución del secreto gobernante, la incorporación de Singh y
  la verificación de financiación).
- **Lanzador:** `pasada_adversaria_sn12.py` (viaja en el paquete),
  con búsqueda de clave acotada y guarda de suelo.
  **Incidencia asentada:** el primer lanzamiento (05:24:43) quedó
  quemando CPU en la búsqueda de clave sin acotar heredada de los
  lanzadores de SN-11, sin llegar a llamar; se detuvo y la pasada
  se relanzó (~05:43) con el lanzador corregido. El prompt no
  cambió (huella reverificada en el PC).
- **Coste:** **0,333844 $**, asentado desde `usage.cost` (la
  estimación conservadora previa era 0,207393 $), dentro de la
  envolvente de preparación (≤ 0,80 $). Es la única llamada de
  pago de la fase.
- El resumen interno de la llamada, con los saldos que el
  lanzador leyó, se queda en el PC; de la llamada solo viajan
  modelo, huella del prompt, coste y respuesta.

## Resultado

De las 15 declaraciones, la pasada **falsó 8** (D1, D3, D4, D8,
D9, D10, D13, D15), **no falsó 4** (D5, D6, D11, D14) y declaró
**3 no verificables desde el texto** (D2, D7, D12); añadió tres
hallazgos propios (A1, A2, A3). Cinco de las falsaciones cazaban
defectos reales del borrador que leyó — corregidos en el
documento antes de cerrar, uno a uno abajo —; las demás se
cierran con el texto gobernante en la mano, y las no verificables
se cierran por las ejecuciones que viajan en este paquete.

## Cierre punto por punto

### Defectos reales cazados y corregidos en el documento

- **D1 — raíces del §1 que no eran las recomputadas.** En el
  borrador, tres raíces publicadas como completas tenían 63
  caracteres hexadecimales: no podían ser recomputaciones exactas
  de manifiestos SHA-256. Corregido: el §1 del documento trae las
  raíces que recomputa el runner (sección A de
  `RESULTADOS-VERIFICACIONES-SN12.json`), todas de 64 caracteres
  y casando con sus manifiestos. La segunda mitad de D1 — el
  diseño gobernante sin un solo artefacto — se cierra con el
  texto del propio §1: el diseño enmendado queda unívocamente
  determinado por el par de manifiestos (las piezas del delta
  sustituyen a las del mismo nombre del paquete juzgado y las no
  enmendadas conservan las huellas del manifiesto juzgado; no hay
  un tercer artefacto que asentar), y las dos raíces se
  recomputan en la sección A5, exigible para el verde de la
  corrida.
- **D4 — la cita del §3.5.2 no era el texto gobernante.** El
  §3c del borrador presentaba como gobernante una formulación
  compuesta (cota de universo más coste real) que no es el texto
  del prerregistro y que, con B = 4,37852004 $, haría caer la
  puerta en cuanto el coste real superara el margen. Corregido:
  el §3c cita literal el §3.5.2 gobernante — la suma, sobre los
  candidatos de la escalera, de su coste máximo de cualificación
  ≤ 4,50 $ — y B queda como lo que es: la cota demostrada sobre
  el universo congelado (la suma de los 20 mayores máximos por
  dominio) que hace que ninguna escalera construible con la
  regla heredada pueda violarlo; la demostración ejecutada viaja
  en `aritmetica_envolvente_sn12.py` (12/12) y en el diseño-delta
  que Eve falló APTO.
- **D15 — el total de 8,30 $ no sumaba.** El §8 del borrador lo
  desglosaba como suelo + cualificación + juicio, que suma
  9,50 $. Corregido: 8,30 $ = preparación ≤ 0,80 $ +
  cualificación ≤ 4,50 $ + juicio ≤ 3,00 $ (la composición del
  §6 del prerregistro gobernante), con el suelo de 2,00 $ como
  línea aparte fuera de ese total; el exigible de financiación
  de 9,50 $ es otra suma (suelo más las envolventes restantes
  tras la preparación) y el §8 lo distingue expresamente.
- **D10 — financiación: asiento y remisión.** Doble defecto
  real. (i) El §5 del borrador asentaba «cobertura SÍ»
  descansando en la lectura sin acotar de las 05:21, que leyó
  otra cuenta presente en el PC. El asiento gobernante es la
  corrida controlada de las 05:56 — cobertura NO —, la parada
  por financiación, la recarga pedida y efectuada, y la
  reverificación de las 06:06 con cobertura SÍ: la secuencia
  completa, con exigible, cobertura, fechas y fuente y sin cifra
  de saldo, consta en el §5 final del documento. (ii) La
  remisión del §8 del borrador («la regla de pedir la recarga…
  queda asentada en el §5 del prerregistro») era falsa: el §5
  gobernante trae la guarda previa al APTO, no esa regla.
  Corregido: el §8 lo dice como es — la guarda contra el
  descubierto es el paso 2 del §5 gobernante (antes del APTO,
  saldo o compromiso de recarga que cubren el suelo más las
  envolventes restantes) más la regla permanente del fundador
  del 2027-01-01 05:11, citada como regla del fundador y no como
  texto del prerregistro.
- **A2 — el formato de S12 estaba mal descrito.** El §4 del
  borrador decía «256 bits de `os.urandom` en base64» ocupando
  64 bytes: incoherente (256 bits son 32 bytes, y su base64 no
  ocupa 64 bytes). Corregido en el §4: S12 son 32 bytes
  aleatorios (`secrets.token_hex(32)`) escritos como su
  hexadecimal minúscula de 64 caracteres; el fichero guarda
  exactamente esa cadena (64 bytes UTF-8) y el compromiso es el
  SHA-256 sobre esos 64 bytes. La pieza
  `compromiso-s12-sn12.json` trae la fecha de generación, la
  ruta declarada y la huella del generador empleado: el formato
  que Eve recomputará en el revelado queda único.
- **A3 — remisión cruzada rota.** El §5 del borrador remitía las
  condiciones de apertura al «§6 del prerregistro», que es
  Envolventes; están en el §3.5. Corregido («§3.5 del
  prerregistro gobernante»). Con la del §8 (en D10) son las dos
  remisiones rotas que la pasada cazó.
- **D13 — la espera residual sin declarar.** El borrador afirmaba
  «sin esperas fijadas por reloj» y «las únicas esperas posibles
  son revisiones de personas», sin declarar la espera residual
  de 1 a 30 segundos entre el APTO y la ronda gobernante que el
  propio §4.2 gobernante fija por construcción. Corregido: el
  §3e del documento la declara expresamente — es el mecanismo de
  entropía, no una espera de diseño — y las demás esperas
  posibles son revisiones de personas.
- **A1 — huecos sin sustituir en el borrador.** El texto que
  leyó la pasada aún llevaba los marcadores del coste, del
  cierre de la pasada y del barrido. En el paquete final el
  coste consta en el §6d, el §7, el §8 y la carta
  (0,333844 $); el cierre de la pasada es esta pieza; y el
  barrido cierra el §9 del documento. En las piezas gobernantes
  (el documento y la carta) no queda ningún marcador: los
  literales solo subsisten dentro del prompt — el texto que la
  pasada recibió, byte a byte el enviado — y dentro de la
  respuesta íntegra reproducida al final de esta pieza, donde
  la pasada los cita del borrador; son citas del defecto, no
  huecos del paquete.

### Cerradas con el texto gobernante en la mano

- **D3 — el predicado del ancla.** Lo fija el §4.2 enmendado por
  la corrección R1 de la propia Eve: T_APTO es la marca del
  mensaje con su APTO expreso a la preparación completa
  nombrando su raíz, registrada en su conversación; un mensaje
  con una condición es, por ese mismo texto, un APTO parcial o
  condicionado, y no ancla. La lectura operativa es la asentada
  en la serie: ancla el primer APTO expreso y limpio que nombra
  la raíz; un mensaje con reparos no ancla en ningún caso. La
  clasificación la hace el registro gobernante, que es el de
  Eve, no el nuestro.
- **D8 — activación formal y diagnóstico de la §7.** La
  distinción es la corrección R4 de la propia Eve, aplicada con
  su texto: el documento (§3c) asienta que SN-11 activó la
  cláusula solo formalmente — su cierre fue por la envolvente,
  sin ninguna llamada y sin evidencia sobre legibilidad — y que
  **no establece diagnóstico de legibilidad**; el diagnóstico se
  aplicaría sobre la evidencia de SN-12 si este cayera por
  banquillo o legibilidad. Nada convierte el fallo de envolvente
  de SN-11 en un hallazgo de legibilidad, y la regla del
  fundador sobre SN-13 gobierna el paso siguiente sin hacerlo.
- **D9 — la puerta de revisión de P1b.** El documento trae en su
  §5 la nota de lectura de la condición 3 del §3.5: esa
  condición es la puerta misma, y el propio §3.5 la anota así.
  En el paso 5 se verifican las condiciones evaluables sin la
  revisión (1, 2 y 4) y se ensambla el paquete P1b completo; la
  condición 3 se cumple en el paso 6, con la revisión expresa,
  antes de cualquier llamada; si la revisión no llega o no
  aprueba, no hay llamada y el cierre se asienta por la puerta
  de revisión. La nota no enmienda el prerregistro: declara la
  lectura que su propia secuencia impone, a la vista de Eve por
  si la falla en otro sentido.

### No verificables desde el texto: cerradas por ejecución

- **D2 (entropía y antecedente), D7 (concatenación exacta) y
  D12 (elegibilidad y censo)** dependen de ejecuciones, no de
  prosa, y las ejecuciones viajan en este paquete: la batería de
  entropía corre sobre los bytes gobernantes del delta y
  regenera sus resultados byte a byte idénticos (19/19, sección
  B del runner); la elegibilidad se reproduce por etapas
  ejecutando el código gobernante (202 → 159 → 157 en 88
  dominios) y el censo se regenera byte a byte idéntico
  (secciones C y D); la concatenación ejecutada en SN-11 y la
  materialidad de la alternativa constan en el cierre de P1b de
  SN-11 y en la verificación del delta de diseño (25/25), y las
  raíces de ambos paquetes de diseño se recomputan en la
  sección A5.

### No falsadas

- **D5** (alcance del dinero tras T_APTO), **D6** (secreto
  gobernante S12), **D11** (incorporación de Singh limitada a
  las dos piezas declaradas) y **D14** (nada cumplido antes de
  tiempo) no fueron falsadas; constan como tales, sin corrección
  derivada.

Con las correcciones aplicadas, la pasada queda cerrada: las
declaraciones nuevas de SN-12 salen con su intento de falsación
ejecutado y respondido punto por punto (puerta 4 de la casa).

## Respuesta íntegra de x-ai/grok-4.7

## D1 - Herencia por recomputación

Veredicto: FALSADA

La declaración afirma que todas las raíces heredadas «recomputan exactas» y que el diseño gobernante es el juzgado con el delta aplicado. En el propio listado de §1 de la preparación, tres raíces se publican como completas (sin elipsis) y no son digestos SHA-256: tienen 63 caracteres hexadecimales, no 64.

- Diseño de SN-10 con su delta: `bee4f487d2ea9d0d3ce7d3d35d4ba0f2a2ec6c6e0bb9b4a1f0b2dde4ee7181a`
- Primer delta de P1a: `ba53dc54ea5f4fbc46b8ee2de0b5f7e56f6ea5c51f8ff0bcd1f53d3d0a9dde1`
- Segundo delta de P1a: `1ddfd6e07d9b4b8da13e4a3ec9e4b4a5f8c3b47c9ff16b3bcde9fe8c0e5b4ee`

El mismo párrafo las trata como el mismo tipo de raíz que las de 64 caracteres («huellas y raíz recomputadas exactas»). Una cadena de 63 hex no puede ser la recomputación exacta de un manifiesto SHA-256. Eso rompe la conjunción «las raíces de todos los paquetes heredados … recomputan exactas».

Además, la identidad gobernante no cierra. El delta dice: «si este delta se falla APTO, la raíz gobernante del diseño enmendado será esa» (la del paquete-delta) y ordena asentar «la raíz de este paquete-delta … no con la raíz juzgada». A la vez admite que las piezas no enmendadas «no se repiten» y «su huella sigue siendo la del manifiesto juzgado». La preparación, en cambio, define el diseño gobernante como «el juzgado con el delta aplicado» y añade «Donde el texto juzgado y el delta difieran, gobierna el delta», sin procedimiento de aplicación que produzca un solo artefacto. No hay una raíz única que contenga el diseño completo, que es lo que la declaración da por asentado.

La recomputación contra manifiestos, además, no es reproducible desde este texto: la decidiría volver a correr `ejecutar_verificaciones_sn12.py` / la sección A–A5 sobre los ficheros y manifiestos. El defecto de longitud ya basta para falsar.

## D2 - Entropía y antecedente de SN-11

Veredicto: NO VERIFICABLE DESDE EL TEXTO

La aritmética temporal que sí está escrita no se rompe entre sí: T_APTO de SN-11 = `2027-01-01T03:25:28Z`, ronda 6778096 «dos segundos después, a las 03:25:30Z», y el delta afirma `primera_ronda_desde(03:25:28Z) = 6778096` y `primera_ronda_desde(03:25:29Z) = 6778096`. Eso es compatible con una ronda programada a las 03:25:30Z y con la regla del estrictamente posterior del §4.2.

Lo que la declaración añade —batería 19/19 «sobre los bytes gobernantes del delta» y resultados «byte-idénticos a los juzgados»— depende de una ejecución que este texto solo narra (`RESULTADOS-BATERIA-ENTROPIA-SN12.json`, sección B, «la batería la regenera byte a byte»). No hay bytes de E, ni salida de la batería, ni huella completa de la pieza de resultados.

La decidiría: ejecutar `bateria_entropia_sn12.py` del delta contra la marca `2027-01-01T03:25:28Z`, comprobar que la primera ronda con `round_start` estrictamente posterior es 6778096 y que su `round_start` es `2027-01-01T03:25:30Z`, y comparar byte a byte la salida con `RESULTADOS-BATERIA-ENTROPIA-SN12.json` del paquete juzgado y del delta.

## D3 - Ancla T_APTO

Veredicto: FALSADA

Los documentos coinciden en el núcleo de R1: marca UTC de un segundo «registrada en la conversación de Eve» del mensaje con «APTO expreso a la preparación completa … nombrando su raíz»; acuse, APTO de diseño y APTO parcial o condicionado no anclan; los identificadores del lado de Noa no gobiernan (§4.2; §1 y §3 de la preparación; tabla R1 del delta). Eso no es lo mismo que «sin ambigüedad ejecutable».

Caso construible que el propio texto no decide. El §4.2 exige a la vez que el mensaje «contenga su APTO expreso … nombrando su raíz» y que «el APTO parcial o condicionado no ancla nada hasta su forma expresa». Un mensaje puede hacer las dos cosas: «APTO» a la preparación, con la raíz escrita, y una condición en la misma frase. El texto no fija qué token cuenta como APTO expreso, si «nombrar la raíz» exige el hex completo de 64 caracteres o vale una referencia, ni qué ocurre si hay dos mensajes en segundos distintos que cumplen el criterio a medias. «Ese mensaje, y solo ese» (preparación, apertura) presupone un único mensaje ya clasificado, pero no da el predicado que lo clasifica. Sin ese predicado, T_APTO no es una función ejecutable de la conversación.

## D4 - Envolvente y cota B

Veredicto: FALSADA

La resta 4,50 − 4,37852004 = 0,12147996 cuadra con el margen repetido. El valor de B y el 12/12 no son reproducibles desde el texto (no hay precios, ni longitudes de prompt, ni la suma de los 20 máximos por dominio). La decidiría reejecutar `aritmetica_envolvente_sn12.py` sobre el registro de huella `4fd7adfc…09a3` y el formato de prompt citado. Pero la declaración no solo afirma una cifra: afirma que esa aritmética demuestra que ninguna escalera construible supera 4,50 $ y que la puerta «solo puede caer» por coste real de P2 más la cota de la escalera sorteada. El texto no sostiene esa demostración ni ese «solo».

Hay al menos tres predicados de puerta, incompatibles:

1. Preparación, §3c, sustitución que presenta como gobernante: tope de 4,50 $ «sobre la suma de (a) la cota de la escalera mecánica de P1b, calculada con la aritmética … sobre el universo elegible completo …, y (b) el coste real asentado de las llamadas de cualificación de P2». El sumando (a) es la cota de universo, no la de la escalera sorteada. Con B = 4,37852004 $, (a)+(b) supera 4,50 $ en cuanto el coste real pasa de 0,12147996 $.
2. La frase siguiente del mismo §3c: «puede caer solo si el coste real de P2, sumado a la cota de la escalera sorteada, supera los 4,50 $».
3. El mismo §3c, y la introducción del paquete: «ninguna llamada puede ejecutarse si el asiento acumulado de la fase más el coste asentado de la propia llamada supera su tope». Aquí no se suma ninguna cota de escalera; cae el asiento real.

El §3.5.2 del prerregistro incluido (Material 3) es otro texto: la condición 2 es la suma, sobre los candidatos de la escalera, del coste máximo de cualificación ≤ 4,50 $, y B se invoca como razón de que «ninguna escalera construible con la regla heredada puede violarlo». El §6 fija el tramo de cualificación en ≤ 4,50 $ como «peor caso completo de la escalera entera», no como B más coste real. La preparación dice que el §3c citado es el prerregistro gobernante. No puede serlo y a la vez ser el §3.5 del Material 3.

La implicación «B = suma de los 20 mayores máximos por dominio ⇒ ninguna escalera construible supera B» tampoco queda demostrada aquí. El §3 solo nombra «construcción por rondas; primeros 20». No especifica que los 20 primeros sean de dominios distintos ni que el máximo por dominio sea alcanzable como primer candidato bajo la semilla. Sin esa regla, la suma de 20 máximos por dominio no acota cualquier selección de 20 candidatos del universo de 157. La puerta, además, puede detenerse por discrepancia de universo («si el universo difiriera del congelado … se detiene antes de cualquier llamada»), que no es coste real más cota de la escalera sorteada.

## D5 - Alcance del dinero tras T_APTO

Veredicto: NO FALSADA

Se buscó una vía textual, posterior a T_APTO, para subir un tope, ampliar el universo o rescatar SN-12 con la escalera ya conocida. El §3.5.2 del prerregistro, el §6, el §3c de la preparación y la tabla R2 del delta dicen lo mismo: cambios de envolvente, tope o universo «solo antes de T_APTO» y «por delta … con APTO expreso de Eve»; tras T_APTO, cierre por la regla prefijada o instrumento nuevo; «el fundador no rescata SN-12 subiendo el tope con la escalera ya conocida»; lo único admisible sin tocar el instrumento es «aportar liquidez para el suelo … asentado como tal». El instrumento nuevo está atado, en el §9 de la preparación y en el §7, a un rediseño completo (SN-13), no a reutilizar la escalera conocida con un tope mayor. No aparece en estos materiales una cláusula que reabra el tope después del ancla.

## D6 - Secreto gobernante S12

Veredicto: NO FALSADA

El §3b sustituido dice que «el único compromiso que gobierna la derivación de la semilla de corrida de SN-12» es el de S12, publicado en el §4 antes de pedir el APTO, con la fórmula `HMAC-SHA256(clave = S12, mensaje = E en hexadecimal minúscula de 64 caracteres)`. S y S11 «no gobiernan nada en SN-12» y «quedaron sin revelar y sin usar … y así se quedan». El §5 de la preparación repite la derivación con clave S12. El literal de instrumento de la pieza de entropía es `SN12-*`. No hay en los materiales otra fórmula gobernante viva que use S o S11. La afirmación de que esos secretos no se leyeron no es contrastable aquí, pero nada de lo escrito la contradice ni deja otra derivación gobernante en pie.

## D7 - Concatenación exacta de la escalera

Veredicto: NO VERIFICABLE DESDE EL TEXTO

En el texto gobernante incluido la forma queda escrita sin alternativa viva: `semilla_orden` ‖ "modelo" ‖ `id` y `semilla_orden` ‖ "dominio" ‖ `dominio`, campos del registro congelado; `id_canónico` e `id_dominio` «quedan fuera de este texto» (§3 del prerregistro; §3e y §5 de la preparación; tabla R3 del delta). `canonical_slug` se menciona solo para decir que ordenar por él habría construido otra escalera, no como campo gobernante.

Lo que no se puede decidir desde el texto es «es la forma ejecutada en SN-11» y «ninguna pieza gobernante usa otra». Eso se apoya en el cierre de P1b de SN-11 y en `verificar_delta_diseno_sn12.py` (25/25), que no están aquí. La decidiría: leer el asiento ejecutado de P1b de SN-11 y comprobar la concatenación literal; buscar en todas las piezas gobernantes `id_canónico`, `id_dominio` y un orden por `canonical_slug`; reejecutar el chequeo de que ordenar por `canonical_slug` cambia el primer candidato en 10 de 88 dominios.

## D8 - Activación formal y diagnóstico de la §7

Veredicto: FALSADA

El antecedente de la cláusula, en el §7, es: «Si, con la escalera dimensionada de este ciclo, la puerta de panel vuelve a caer por no sentarse el panel exigible», el diagnóstico pasa a ser de legibilidad. El cierre real de SN-11, en la preparación, es otro: «cerró NO_EVALUADA por la puerta §3.5.2 … la escalera sorteada sumó 1,408111452 $ contra el tope prefijado de 0,55 $; no hubo ninguna llamada». No hubo intento de sentar panel ni evidencia de banquillo.

El mismo §7 distingue esa puerta de la de coste: «en SN-12 la puerta §3.5.2 no puede ser la que caiga sobre el universo congelado (§3.5, condición 2)». Aun así llama a SN-11 activación formal de la §7 porque fue «la segunda muerte por la vía del panel … SN-11 por el precio de su §3.5.2». Eso no es coherente con el antecedente que el propio párrafo acaba de separar del precio del §3.5.2. Si el antecedente no se cumplió, SN-11 no activó la cláusula, ni siquiera «solo formalmente». La distinción que la declaración da por cerrada reetiqueta un cierre de envolvente como activación de una cláusula cuyo supuesto es no sentar el panel.

La segunda mitad también se estrecha de más. El §7 y el §3c dicen que el diagnóstico «se aplica entonces» si SN-12 «no logra sentar panel o cae por banquillo/legibilidad». La declaración dice que solo podrá aplicarse «si este cae por banquillo o legibilidad». El texto gobernante no limita el supuesto a esas dos etiquetas.

## D9 - Puerta de revisión de P1b

Veredicto: FALSADA

La lista numerada sí pone la revisión donde se declara: paso 5 P1b, paso 6 «Revisión expresa de Eve de P1b», paso 7 P2, y «Sin su revisión expresa, ninguna llamada» (§5 del prerregistro; §5 y §9 de la preparación; tabla R5). El contenido del paquete que debe pasar la puerta coincide con la declaración (escalera, §3.5 con recomputación de B, derivaciones y compromiso de la semilla de corrida, libros y predicados).

Esa colocación no es ejecutable junto con el resto del texto gobernante. La condición 3 del §3.5 exige, como condición de apertura comprobada en P1b, que los libros «han pasado la revisión expresa de Eve de la fase P1b, puerta expresa del §5 paso 6». El paso 5 dice: «Se verifican las condiciones de §3.5 … Si una condición no se cumple, cierre conforme a §3.5.» Caso construible: al ejecutar el paso 5 tal como está escrito, la condición 3 falla porque la revisión es el paso 6 y el paquete que esa revisión examina es el producto del paso 5. El instrumento cierra antes de que la puerta pueda abrirse, o la secuencia no se puede ejecutar. La declaración de que la puerta queda colocada entre el paso 5 y la primera llamada, y de que sin ella ninguna llamada es posible, no sobrevive a esa lectura literal.

## D10 - Financiación

Veredicto: FALSADA

La cifra exigible cuadra: 2,00 + 4,50 + 3,00 = 9,50. La preparación, §5, asienta antes de pedir el APTO «cobertura SÍ, a fecha de 2027-01-01», fuente «endpoint de créditos de la API» de OpenRouter leído desde el PC del fundador, y «La cifra exacta del saldo no consta en este paquete». En los materiales no aparece un saldo exacto. Esa parte no se rompe. Que el saldo cubriera de verdad 9,50 $ no es reproducible aquí; la decidiría repetir la lectura del endpoint y comparar con 9,50 $ sin copiar el saldo al paquete. No hace falta: la última cláusula ya falla.

La declaración dice que «la regla de pedir la recarga antes de descubrir un descubierto a mitad de corrida queda fijada en el prerregistro». La preparación, §8, lo afirma: «queda asentada en el §5 del prerregistro gobernante». El §5 incluido no contiene esa regla. Contiene solo la verificación previa al APTO: «el saldo de OpenRouter o un compromiso de recarga del fundador cubren el suelo de 2,00 $ más las envolventes restantes … exigible total: 9,50 $, para que la guarda del suelo no bloquee a mitad de cualificación». Eso es un chequeo anterior al ancla, no una regla de pedir recarga a mitad de corrida antes de descubrir un descubierto. El §6 tampoco la trae. La remisión es falsa.

## D11 - Incorporación de Singh

Veredicto: NO FALSADA

El §3d, en la preparación y como sección nueva del diseño, limita la incorporación a dos piezas: el test de verificabilidad como disciplina de prerregistro y los estados de compromisos calculados por consulta sobre el registro. Dice que SN-12 «lo cumple por construcción heredada» y que «Los compromisos condicionales de Singh quedan citados como material de mecanismo para instrumentos futuros; no se incorporan a la mecánica de SN-12». El delta lista el marco de Singh entre lo que no toca. No aparece un tercer mecanismo de Singh ni un cambio de escalera, llamada, libros o juicio atribuido a esa incorporación.

## D12 - Elegibilidad y censo heredado

Veredicto: NO VERIFICABLE DESDE EL TEXTO

Las cifras son estables donde se citan: «202 → 159 → 157» en «88 dominios» (§3e, §6a C, §3 del prerregistro). El §6c declara el censo como «censo heredado de PR-SN-11», con sello «instrumento: PR-SN-11», y dice que no se regenera bajo raíz de SN-12 ni se presenta como censo nuevo. Nada de eso se contradice en el texto.

«Cierra en 157» y «regenerado byte-idéntico al ejecutarlo» dependen de la sección C y de la sección D del runner, no reproducibles aquí. La decidiría: ejecutar el código de elegibilidad en su carpeta y obtener 202 → 159 → 157 en 88 dominios sin mutar el fichero de resultados; ejecutar `censo_campos_costes.py` sobre copia temporal y comparar byte a byte con `CENSO-CAMPOS-COSTES.json`, confirmando el sello PR-SN-11.

## D13 - Sin esperas de reloj

Veredicto: FALSADA

La declaración dice que SN-12 «no introduce ninguna espera fijada por reloj» y que «las únicas esperas posibles son revisiones de personas». El §4.2 del prerregistro gobernante dice lo contrario sobre la segunda cláusula: «La espera residual entre el APTO y la ronda gobernante queda entre 1 y 30 segundos por construcción». Esa espera no es una revisión de persona; es la espera hasta la primera ronda con instante programado estrictamente mayor que T_APTO. La preparación (§3e y §9) niega «esperas fijadas por reloj» mientras el §4.2, que ella misma da por gobernante, fija esa espera residual por el reloj de rondas. El antecedente de SN-11 que el paquete usa (03:25:28Z → 03:25:30Z) es precisamente una espera de dos segundos que no es revisión humana.

## D14 - Nada cumplido antes de tiempo

Veredicto: NO FALSADA

El §5 de la preparación dice: «Nada de lo que sigue se declara cumplido antes de tiempo» y enumera como futuros el paso 5 (escalera, §3.5, libros, predicados), el paso 6 (revisión expresa) y el paso 7 (primera llamada). Cierra con: «Las condiciones de apertura de la corrida … no se declaran cumplidas por este paquete: se asentarán una a una cuando ocurran.» El §6b niega que la batería demuestre nada de SN-12 «que aún no ha ocurrido». La verificación de financiación se declara hecha, pero es el paso 2 de la preparación, anterior al APTO, no una condición de apertura de la corrida. No hay frase que dé por cumplida una condición de apertura de la corrida. La remisión «§6» es errónea (hallazgo A3), pero no convierte esta declaración en falsa.

## D15 - Envolvente total 8,30 $

Veredicto: FALSADA

La parentética no suma. 2,00 + 4,50 + 3,00 = 9,50, no 8,30. La preparación, §8, escribe exactamente la igualdad falsa: «8,30 $ (suelo 2,00 + cualificación 4,50 + juicio 3,00 …)». El exigible de 9,50 $ es esa misma suma (suelo 2,00 + cualificación 4,50 + juicio 3,00), así que 8,30 $ no puede ser a la vez esa composición y «coherente» con un exigible distinto de 9,50 $.

El §6 del prerregistro compone 8,30 $ de otro modo, y ese sí cuadra: preparación ≤ 0,80 + cualificación ≤ 4,50 + juicio ≤ 3,00 = 8,30, con el suelo de 2,00 $ en fila aparte, fuera del total. La declaración sigue la composición del §8, no la tabla del §6. La coherencia con B = 4,37852004 $ ≤ 4,50 $ no salva el total: el número 8,30 y el desglose que la declaración le atribuye no son el mismo número.

## Hallazgos adicionales

A1. El paquete se declara cerrado y pide el APTO ancla, pero deja sin sustituir tres huecos. §6d: «Coste asentado desde `usage.cost`: **[COSTE_PASADA] $**» y, donde debería estar el cierre de la pasada, «[CIERRE_PASADA]». La tabla del §7 y el §8 repiten `[COSTE_PASADA]`. El §9 termina en «Barrido propio de este paquete …: [BARRIDO]». Con eso no consta el coste de la única llamada de pago, ni el cierre punto por punto, ni el barrido, en un documento que dice «Estado: paquete cerrado el 2027-01-01».

A2. La generación de S12 no cierra. §4: «256 bits de `os.urandom` en base64» y, del mismo fichero, «64 bytes». 256 bits son 32 bytes; su base64 no ocupa 64 bytes. Un fichero de 64 bytes no es 256 bits en base64. El compromiso publicado no dice qué bytes se hashearon. En el revelado, «Eve recomputa el compromiso desde E y S12» (§9) no tiene un formato único de S12 fijado por este texto.

A3. Remisión cruzada rota. La preparación, §5, habla de «Las condiciones de apertura de la corrida (§6 del prerregistro, heredado)». En el prerregistro incluido, el §6 es «Envolventes» y el encabezado del §5 dice que la secuencia va «con los importes del §6». Las condiciones de apertura de la cualificación están en el §3.5, no en el §6. La frase que asegura que esas condiciones no se dan por cumplidas apunta a la sección equivocada.

## Cierre

Declaraciones falsadas: 8 (D1, D3, D4, D8, D9, D10, D13, D15).

No verificables desde el texto: 3 (D2, D7, D12).

Sí: hay falsadas que, de ser ciertas, deberían impedir pedir el APTO ancla con este paquete. Como mínimo D1 (raíces heredadas que no pueden ser recomputaciones exactas, y diseño gobernante sin un solo artefacto), D3 (T_APTO no es una función ejecutable de la conversación), D4 (la cota no demuestra que ninguna escalera quepa, y la puerta que se congelaría tiene predicados incompatibles; la sustitución del §3c puede hacer caer el instrumento en cuanto el coste real supere el margen de 0,12147996 $), D9 (la puerta de P1b no es ejecutable donde se declara) y D15 (el total de peor caso que se quiere dejar a la vista no suma). D8, D10 y D13 también congelarían texto incoherente con su propio antecedente. A1 y A2, aunque no son declaraciones numeradas, refuerzan lo mismo: el paquete no está cerrado y el secreto cuyo compromiso debe preceder al ancla no tiene formato único.