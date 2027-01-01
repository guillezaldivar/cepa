# PASADA ADVERSARIA DE LA PREPARACIÓN COMPLETA DE PR-SN-11

**Puerta 4 de la casa** (regla del 2027-01-01: ninguna pieza se
da por lista sin una pasada adversaria independiente que intente
falsar sus declaraciones; cuando el paquete lleva declaraciones
semánticas, la pasada la hace un modelo frontera de OTRA familia,
no otra instancia de la misma).

- **Modelo:** `x-ai/grok-4.7` (familia xAI; el aparato de esta
  casa es de otra familia).
- **Corrida:** una sola llamada por OpenRouter desde el PC del
  fundador (lanzador `pasada_adversaria_sn11.py`, que viaja en el
  paquete; sin continuaciones), 2027-01-01, duración de la
  llamada 561,8 s, `finish_reason: stop` (respuesta completa, no
  truncada).
- **Prompt:** `PROMPT-PASADA-ADVERSARIA-SN11.txt` (viaja en el
  paquete), 36.794 bytes, SHA-256
  `9f8603fb2582ca43db1b03b0d2bdc4b0ca3b5c3caf6e8ced9b9971fc84ed2ade`.
  Su encargo: falsar una a una las declaraciones D1–D11 del
  documento de preparación y del §4 del prerregistro, en formato
  de veredicto cerrado. El prompt incrusta el documento de
  preparación en su versión de trabajo (con el coste aún en
  marcador, porque el coste solo existe tras la llamada) y los
  §§4–5 del prerregistro gobernante; no incrusta el manifiesto ni
  las piezas del aparato, y el cierre de abajo distingue qué
  hallazgos caen por ese alcance y cuáles eran reales.
- **Coste:** **0,259166 $**, desde el `usage.cost` de la propia
  respuesta (12.439 tokens de prompt, 39.336 de completion). Es
  la única llamada de pago de la fase; guardas del lanzador:
  estimación conservadora previa (0,181092 $) contra la
  envolvente de preparación del ciclo (≤ 0,80 $) y contra el
  suelo de 2,00 $, que no se ha roto. Los saldos no viajan en
  este paquete; el resumen interno de la corrida queda en el
  expediente interno.
- **Nota de ejecución, declarada:** el lanzador tardó ~44
  minutos de reloj en completar, casi todos en su fase local de
  localización de la clave por patrón recorriendo el árbol del
  PC (CPU-bound, sin red); la llamada en sí duró los 561,8 s
  asentados. Una sola llamada, ni una más.

## Respuesta íntegra del modelo

D1: NO FALSADA CON LA EVIDENCIA DESCRITA
Las seis raíces cubren 48 piezas (8+10+8+9+6+7). La evidencia descrita es la recomputación contra manifiestos, asentada en `RESULTADOS-VERIFICACIONES-SN11.json`, y las nueve huellas del segundo delta coinciden con el §2. «Aprobadas o heredadas» cubre que Eve no hubiera revisado ese delta. No hay contradicción que muestre una sustitución. Límite que no llega a falsar: el texto escribe «la misma» y no exhibe los digestos recomputados; la evidencia descrita los sitúa en el JSON, no en esta prosa.

D2: NO FALSADA CON LA EVIDENCIA DESCRITA
El vector de Eve cuadra: 1595431050+6780699×30=1798852020=2027-01-02T01:07:00Z, y 01:06:48Z cae antes, así que la ronda estrictamente posterior es 6780699. Ese vector no distingue `>` de `≥`. La evidencia descrita sí incluye el borde exacto, la cobertura (T, T+30s] y la espera residual de 1 a 30 s con ambos extremos, más 16/16 byte-idéntico. Para anclas posteriores a la génesis y de un segundo, el rango se sostiene. No falsifico la pieza según lo descrito.

D3: FALSADA
«Sin ambigüedad» no se sostiene. No hay criterio decidible de «APTO expreso» ni de «con reparos»: un mismo mensaje puede aprobar y reservar. No se fija qué registro, qué reloj ni cómo se trunca a un segundo una marca que «consta» con más precisión. No se dice cuál ancla si dos mensajes cumplen la identificación. No se fija el formato de la raíz ni el algoritmo que la calcula; este texto no trae la raíz del paquete. Con predicados abiertos, más de un instante puede reclamar ser T_APTO.

D4: NO COMPROBABLE DESDE EL TEXTO
Se afirma 35/35 contra la pieza de SN-9 «localizada por su huella», pero esa huella no está en los materiales, ni la lista de casos. La salvedad remite a `DELTA2-P1A.md`, ausente: no puedo ver si, cuando la heredada no produce tipo, la capa nueva reproduce esa ausencia o diverge y el chequeo aun así cuenta como verde. Sin objetivo identificado ni contenido de la salvedad, la equivalencia caso a caso no es comprobable ni queda falsada por contradicción interna.

D5: FALSADA
La batería descrita (22/22) detalla la correspondencia registro→campos del clasificador, no una aserción de que toda llamada fija `provider.only` al proveedor del endpoint y `allow_fallbacks=false`. El §7 atribuye ambas mitades a esa batería sin nombrar un chequeo del proveedor. `llamada_sn10.py` cambió en el segundo delta mientras la batería conserva la huella del primero: un 22/22 de correspondencia puede pasar aunque el cierre del proveedor no se haya reasegurado. La mitad del registro crudo está mejor descrita; el cierre del proveedor, no.

D6: FALSADA
22/22 y la correspondencia de campos muestran que el clasificador puede leer el registro crudo en los casos de la batería. No describen un caso en que la verdad de terreno contradiga al registro y la decisión siga solo al registro, ni un aislamiento (firma, globales, ficheros). Una batería que nunca inyecta verdad de terreno no demuestra «nunca». La huella inalterada desde P1a hereda la especificación; no la demuestra. «Solo desde el registro crudo» queda sin evidencia descrita que lo cierre.

D7: NO FALSADA CON LA EVIDENCIA DESCRITA
159−2=157 cuadra con `amazon/ergo-1.0` y `meta/muse-wonder`. El censo descrito (15 campos, matriz por fuente, 0 discrepancias, celdas de otros endpoints a la vista) cierra lo que enumera: los tres no listados, por ausencia sobre los 157; `web_search` y `discount`, por exclusión y ceros operativos. La declaración incluye ese cierre, así que no cae solo porque el código no se modificara. No puedo recomputar el censo desde aquí; la evidencia descrita cubre el enunciado tal como está formulado.

D8: FALSADA
El orden compromiso→APTO→E no impide derivar E antes del APTO ni elegirla después: E no depende de S11. Conocerla antes lo impediría, si acaso, la ronda estrictamente posterior, y solo con el reloj del registro atado a drand. El compromiso no precede a cualquier APTO: el de diseño sobre `f142e358…` ya consta. «Solo en el PC» no se evidencia: la guarda no impide borrar y regenerar, y no hay prueba contra copias. El barrido del §9, que sostendría que S11 no viaja, falla en el propio texto: el §4 publica `C:\Users\guill\cepa-senal-nueva-11\S11-secreto-sn11.txt`.

D9: FALSADA
Hay espera de reloj: el chequeo se llama `espera_residual_1_a_30s` y el §4.3 fija una espera de 1 a 30 s por la cadencia. Tampoco es la única magnitud entre el APTO y la entropía: si la lectura falla, el §4.6 detiene la fase hasta la «siguiente pasada de trabajo», sin plazo y distinta de los 30 s. La latencia de lectura tras la publicación es otra. Sustituir las esperas de 6 h/72 h no elimina la espera de reloj; la renombra.

D10: NO FALSADA CON LA EVIDENCIA DESCRITA
El §5 no da por cumplidos los puntos que exigen escalera, libros o E. Los sitúa en P1b (paso 4) y, en todo caso, antes de la primera llamada de P2 (paso 5). La verificación de conjunto (157≥18) se distingue de la verificación sobre la escalera. Las sumas de referencia (5,09480853375 $ y 0,11936088375 $) se marcan sin efecto de puerta, y el cierre NO_EVALUADA si la escalera real supera 0,55 $ queda como regla heredada, no como puerta ya aplicada. No hallo cumplimiento anticipado.

D11: FALSADA
«No se reusan en nada de SN-11» excede la evidencia. De S de SN-10 solo se afirma que en esta fase no se leyó el fichero; el mismo párrafo reconoce que el fichero sigue (metadatos de directorio), así que no está destruido. No hay barrido descrito de las piezas heredadas que excluya una ruta que lo cargue después. De la semilla sellada de SN-9 no hay comprobación descrita, solo «sigue muerta». Las derivaciones nuevas usan S11 y literales `SN11-*`: cubren la pieza de entropía, no «nada» del instrumento.

HALLAZGOS ADICIONALES
El §9 afirma 0 rutas locales absolutas y que S11 no aparece en ninguna pieza; el §4 publica la ruta absoluta del secreto y el usuario. Ese barrido no es fiable, y con él cae la prueba de que el valor no viaja.
El paquete no está cerrado: `[COSTE_PASADA]` sigue sin sustituir. No hay raíz estable que un APTO pueda nombrar, y la envolvente ≤0,80 $ no está verificada. «Consulta EA detenida, 0 $ asentables» no muestra gasto cero, solo que no se asienta. El §6d da la pasada adversaria por ejecutada y cerrada como condición de listo; con el coste en placeholder, esa afirmación no se sostiene en este texto.
Ambigüedad de lo que aprueba el APTO: un solo mensaje sería a la vez T_APTO y la primera revisión sobre bytes del segundo delta, que Eve no había revisado. Aprobar este texto aprobaría un coste sin fijar. El §4 dice que, si el texto y la pieza discrepan, manda la pieza: el APTO de la prosa no fija la entropía ejecutable. No se describe que las fases posteriores usen solo los bytes de la raíz nombrada; la irrevocabilidad del ancla no impide ejecutar otros bytes después.
Vía para sesgar E: T_APTO sale del registro de la conversación, no de un reloj atado a la cadena. Sesgo, retraso o elección entre registros puede dejar una ronda ya publicada —E conocida— estrictamente después de la marca. Coordinar el segundo de envío elige el índice de ronda, no el valor, solo si el reloj es honesto y drand no es predecible. S11 puede regenerarse mientras no haya sello; un APTO con reparos no ancla y permite otra iteración del compromiso antes del ancla.
Cargos no acotados más allá del enunciado de D7: `image_token`, `image_output` y `audio_output` no están en `CAMPOS_PRECIO`; el cierre es observacional, no de código. El censo solo enumera objetos `pricing`. Los no-ceros de `web_search` y `discount` en otros endpoints dependen de `provider.only`, no evidenciado. La cota congelada no limita el `usage.cost` facturado si el proveedor cobra distinto, y no hay aborto descrito por sobrecoste real.
Espera de reloj disfrazada: la residual de 1 a 30 s, y el reintento del §4.6 hasta la siguiente pasada de trabajo, que es una cadencia de reloj si las pasadas se programan por reloj.


## Cierre punto por punto (de esta comisión)

Veredictos del modelo: D1 y D2 no falsadas; D7 y D10 no
falsadas; D4 no comprobable desde el texto que recibió; D3, D5,
D6, D8, D9 y D11 declaradas falsadas, más seis hallazgos
adicionales. El cierre de cada una:

- **D1 (no falsada).** Se acepta. Los digestos recomputados
  viven en `RESULTADOS-VERIFICACIONES-SN11.json`, como el §1 del
  documento de preparación ya remitía.
- **D2 (no falsada).** Se acepta; el propio revisor recomputó
  el vector de Eve (ronda 6780699) y reconoció que la evidencia
  descrita incluye el borde exacto y la cobertura completa, que
  es lo que distingue `>` de `≥`.
- **D3 (declarada falsada).** Asentada con respuesta, sin tocar
  el diseño (que tiene el APTO de Eve y no es de esta fase):
  (i) el predicado «APTO expreso / con reparos» lo aplica la
  propia revisora al fallar — sus veredictos de la serie son
  documentos con clase expresa (APTO, NO APTO, APTO con
  reparos) — y el §4.2 fija que solo la primera clase ancla;
  (ii) el reloj y el registro son los de la conversación donde
  el mensaje consta, y la precisión operativa es el segundo de
  época, declarada ahora expresamente en el §0 del documento de
  preparación («lectura operativa del ancla»), junto con la
  regla del primer mensaje que cumple la identificación, que el
  §4.2 ya sostiene al declarar el ancla irrevocable una vez
  enviado el mensaje; (iii) la raíz que el APTO debe nombrar no
  estaba en los textos que el revisor recibió (alcance de la
  pasada): está en el manifiesto de este paquete, calculada con
  la convención de la serie sobre los bytes finales, y es esa
  raíz — no la prosa — lo que el mensaje de Eve nombrará.
- **D4 (no comprobable desde el texto recibido).** Alcance de
  la pasada: el revisor no recibió `DELTA2-P1A.md` ni la
  batería. En el paquete que Eve recibe sí viajan: la batería de
  equivalencia verifica por su huella la pieza heredada antes de
  usarla (`HUELLA_HEREDADA = f10d564cf8c58b01558fa466f87fd11588b1b16318a…`,
  aseverado en su línea 62) y `DELTA2-P1A.md` trae la lista de
  casos y la salvedad de los cinco en que la heredada revienta
  sin tipo, declarados sin equivalencia donde no hay tipo. La
  equivalencia ejecutada aquí fue 35/35 contra esa pieza
  verificada por huella.
- **D5 (declarada falsada).** No se sostiene contra la pieza:
  la batería sí contiene el caso de cuerpo exacto (líneas 73–86
  de `bateria_llamada_sn10.py`), que asevera
  `provider == {"only": ["prov/fp8"], "allow_fallbacks": False}`
  y el conjunto exacto de claves del cuerpo enviado; y la
  batería importa la capa desde su propio directorio, de modo
  que el 22/22 ejecutado en esta comisión corre sobre la
  versión del segundo delta (`c473533d…`), no sobre la del
  primero. Lo que sí era mejorable era la prosa de la prueba en
  el §7 del documento de preparación, que resumía la batería
  como correspondencia: queda corregida en el paquete final,
  nombrando el caso de cuerpo exacto.
- **D6 (declarada falsada).** Asentada con respuesta y con la
  prosa corregida: la garantía no es empírica sino de interfaz —
  la única entrada de la función clasificadora es el registro
  crudo; su firma no admite la verdad de terreno ni la clave de
  corrección, así que no hay batería que tenga que demostrar el
  «nunca»: lo cierra la construcción de la pieza, revisable en
  los bytes que viajan. El §7 del documento de preparación lo
  dice ahora así.
- **D7 (no falsada).** Se acepta.
- **D8 (declarada falsada).** Asentada con respuesta, por
  descomposición de las dos garantías que el enunciado juntaba:
  (i) lo que impide conocer E antes del APTO no es el compromiso
  de S11 sino el propio ancla — la ronda gobernante se define
  por el instante de un mensaje que aún no existe —, y lo que el
  compromiso cierra es el otro lado: S11 quedó fijado y
  comprometido antes de que E pudiera existir, así que nadie
  puede elegir S11 a la vista de E para sesgar la semilla de la
  corrida, que mezcla ambos; (ii) «cualquier APTO» en el §4.4 es
  el APTO ancla a la preparación — el de diseño no ancla nada y
  es anterior a la propia existencia de S11 —; (iii) que S11
  viva solo en el PC es un hecho de procedimiento con recibo, y
  su fuerza no es la guarda contra copias: es que al revelado
  Eve recomputará SHA-256(S11) contra el compromiso publicado, y
  cualquier S11 regenerado o sustituido no casaría y quedaría a
  la vista. Una copia no sirve de nada contra un compromiso.
- **D9 (declarada falsada).** Asentada con respuesta y con la
  prosa acotada en el §7: la norma del fundador prohíbe esperas
  fijadas por reloj de muchas horas y su precisión las mide en
  minutos (como mucho en torno a una hora); la cadencia de
  1–30 s hasta la ronda pública siguiente no es una duración
  que este diseño fije, es el mecanismo que el fundador aprobó
  al decidir SN-11 («primera ronda pública tras el APTO») y que
  Eve aprobó con él, dos órdenes por debajo de su cota. El
  §4.6 no es una espera del camino feliz: gobierna solo la
  muerte públicamente verificable de la fuente, y «la siguiente
  pasada de trabajo» es un evento de trabajo, no una duración.
- **D10 (no falsada).** Se acepta.
- **D11 (declarada falsada).** Asentada con respuesta y con
  evidencia ejecutada en esta comisión: se buscaron las
  referencias al secreto de SN-10 y al compromiso de la semilla
  de SN-9 en todas las piezas de código que viajan — ninguna
  pieza del aparato los carga ni los referencia; la única
  aparición es una cadena de texto dentro del constructor de
  P1a, que es la plantilla de la declaración histórica del §8
  del propio congelado de SN-10 —. Que el fichero de S siga en
  el PC no es un reuso: es la regla del fundador de que la
  información de Cepa no se destruye; su muerte es normativa
  (instrumento cerrado, revelado prohibido) y cualquier uso
  tendría que pasar por piezas que no lo nombran. Las
  derivaciones de SN-11 usan solo literales `SN11-*` y S11, a la
  vista en la pieza de entropía.

**Hallazgos adicionales:**

- **La ruta del §4 contra el barrido del §9: REAL, y era
  nuestro.** El §9 declaraba «0 rutas locales absolutas» y el §4
  publica la ruta del fichero del secreto. Corregido en el
  paquete final: el §9 declara ahora esa única ruta a la vista
  (la dirección del fichero, no su contenido; el mismo patrón
  que el §8 del congelado de SN-10 que Eve ya revisó). La
  inferencia del revisor de que con eso «cae la prueba de que el
  valor no viaja» no se sigue: el valor nunca salió del PC (la
  generación lo escribió solo allí y esta comisión nunca lo
  leyó), y el paquete se ensambla por lista enumerada de piezas
  en la que el fichero del secreto no está.
- **El marcador `[COSTE_PASADA]` y la envolvente sin verificar:
  REAL en el borrador que el revisor recibió, cerrado por
  construcción en el paquete final.** El prompt incrusta el
  documento antes de la llamada porque el coste solo existe
  tras ella; el paquete final lleva el coste real (0,259166 $)
  en el §6d y en el §8, la envolvente de preparación queda
  verificada (0,259166 ≤ 0,80 $) y la raíz se calcula sobre los
  bytes finales. Sobre la consulta EA: el §8 dice «0 $
  asentables», que es la cifra exacta de su expediente (tres
  arranques sin respuesta completada y ningún `usage.cost`
  devuelto jamás); no se afirma un gasto cero metafísico, se
  asienta que no hay coste asentable, que es lo que el registro
  muestra.
- **El APTO como primera revisión del segundo delta:** es el
  diseño que la propia Eve fijó en su veredicto sobre el delta
  E1/E2 (su APTO ancla llegará tras revisar sobre bytes el
  paquete de preparación completa con el delta incorporado,
  nombrando su raíz); no es una ambigüedad de este paquete sino
  la secuencia aprobada. Y el APTO nombra una raíz — una huella
  sobre bytes —, no una prosa: lo que aprueba queda fijado por
  los bytes del manifiesto, y la regla de que en discrepancia
  manda la pieza juega a favor de esa fijación, no en contra.
- **Sesgo de E por elección del segundo de envío:** elegir
  cuándo aprobar es prerrogativa de la revisora por diseño, y
  no elige el valor: la ronda gobernante es la primera con
  instante estrictamente posterior a su mensaje, cuyo aleatorio
  no está publicado cuando ella envía (se publica en su propio
  instante, ya posterior), así que en el momento de enviar el
  valor es desconocido para todos, ella incluida. El registro
  del que sale la marca es el de su propia conversación: si ese
  registro mintiera, no habría regla que sobreviviera, y no es
  el modelo de amenaza de una revisión entre las dos partes de
  la cadena.
- **Cargos fuera de la cota:** el cierre de los tres campos es
  observacional y así está declarado en el §6c del documento de
  preparación (ausencia verificada celda a celda sobre el
  conjunto final, no una propiedad del código, que no se ha
  tocado porque la herencia no se altera); la superficie de
  cargo de los bytes congelados son los objetos `pricing`, que
  es lo que el censo enumera en ambos ficheros y en cualquier
  posición del documento. La dependencia de `provider.only`
  queda cerrada en D5. Y la cota es una condición de apertura
  prerregistrada que se comprueba antes de la primera llamada,
  no un aborto en caliente: el gasto real se asienta llamada a
  llamada desde `usage.cost` en su fase, con el suelo como
  guarda del lanzador, como en toda la serie.
- **La espera del §4.6:** respondida en D9.

**Conclusión de la puerta:** ejecutada con un modelo de otra
familia, con dos correcciones reales aplicadas al paquete (la
frase del barrido del §9 y las prosas de prueba del §7) y una
declaración operativa añadida (la lectura del ancla en el §0);
el resto de hallazgos quedan asentados con la respuesta de
arriba. Ningún hallazgo toca el diseño aprobado ni el aparato
heredado. La puerta no sustituye la revisión de Eve: es el
filtro previo de la casa para no entregarle declaraciones sin
falsar.
