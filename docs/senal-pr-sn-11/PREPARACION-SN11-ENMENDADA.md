# PREPARACIÓN COMPLETA DE PR-SN-11 — PAQUETE PREVIO AL APTO ANCLA

**Fecha:** 2027-01-01 (CET). **Instrumento:** PR-SN-11, undécimo
de la serie de la señal de Cepa. **Diseño gobernante:** el de
PR-SN-11 con el delta corto E1/E2, **APTO de diseño de Eve sobre
la raíz `f142e35890081d6f17eec1a49930d786ea0d7fd54f907e76053fab07f5ba7e4e`**
(informe `cepa-sn11-delta-veredicto-eve.md`).

**Qué es este paquete.** La preparación completa del §5 paso 2
del prerregistro de SN-11: la preparación heredada de SN-10
(P1a + primer delta + segundo delta D1/D2, incorporados por sus
raíces, §1) más la generación del secreto S11 en el PC del
fundador y su compromiso (§4), ensamblada con manifiesto y raíz
propios. **Lo que se pide a Eve es su revisión sobre bytes y, si
procede, su APTO expreso a este paquete nombrando su raíz: ese
mensaje, y solo ese, es T_APTO** (prerregistro §4.2 en su versión
del delta E1/E2). Este paquete no autoriza ninguna llamada: la
entropía, la escalera, los libros y la cualificación vienen
después del APTO, en la secuencia del §5 del prerregistro, y no
forman parte de esta fase. En el momento de cerrar este paquete
no existe E, no existe escalera, no existen libros nuevos y la
única llamada de pago de la fase es la pasada adversaria de la
puerta 4 (§6d), asentada en el §8.

**Lectura operativa del ancla, declarada aquí para que no haya
dos lecturas:** T_APTO es la marca temporal con la que el mensaje
identificado por el §4.2 consta en el registro de la
conversación, en segundos de época (la precisión con la que la
pieza de entropía lo consume y con la que el registro presenta
los mensajes). Si más de un mensaje cumpliera la identificación,
ancla el primero que la cumple, porque el propio §4.2 declara el
ancla irrevocable una vez enviado el mensaje que la fija; y un
mensaje de APTO con reparos no ancla en ningún caso, así que la
revisora no necesita adivinar intenciones: el ancla es su primer
APTO expreso y limpio que nombre la raíz de este paquete, o no
hay ancla.

## 1. Herencia verificada por recomputación (no declarada)

Esta comisión recomputó desde los ficheros cada raíz heredada y
cada huella de pieza contra su manifiesto (script propio,
resultados en la pieza `RESULTADOS-VERIFICACIONES-SN11.json`):

| Paquete heredado | Piezas | Raíz declarada | Raíz recomputada |
|---|---|---|---|
| Diseño de SN-10 con el delta R1–R5 (APTO de Eve) | 8 | `bee4f487178785e514a5c4c505b4132aaa62ac9abfdfe0500c489ca3303b181a` | la misma |
| P1a de SN-10 | 10 | `16c88b91e30eaa2b1234fe13ebd58722bde42cf35de111cd0acb52706860a8c1` | la misma |
| Primer delta de P1a (R1–R4) | 8 | `21bdd7608b66a7131632447bdd139fde3c801e2b37033445337dae079955929b` | la misma |
| Segundo delta de P1a (D1/D2) | 9 | `08d2951ff970cd8b8f9c9e8cdf57e32ca62fbf1fbf576b7e428ca2ca1dc59d45` | la misma |
| Diseño de SN-11 (base) | 6 | `9e51537341287d82b28846cfadffe8981d4e49148095977ccabf5deb6c4d4432` | la misma |
| Delta de diseño E1/E2 de SN-11 (APTO de Eve) | 7 | `f142e35890081d6f17eec1a49930d786ea0d7fd54f907e76053fab07f5ba7e4e` | la misma |

Las 48 huellas de pieza de los seis manifiestos casan con los
bytes. La huella suelta del prerregistro de SN-10 en su versión
del delta — la fila que el delta E1/E2 añadió a la tabla §10.1
del prerregistro de SN-11 — se recomputó también sobre
`paquete-eve-sn10-delta/PRERREGISTRO-SN10.md`:
`5a424a3c2be825f97d2dd74c5bb0f54fded89f920d43bef98b071b7f47be3338`,
la asentada.

**La fila del §10.4 del prerregistro de SN-11 queda completada
aquí**, como el propio apartado manda (la preparación completa
no se presenta sin esa fila): el segundo delta D1/D2 se incorpora
**íntegro, por su raíz `08d2951f…9d45`, sin alterar ninguna de
sus piezas**, con su tabla:

| Pieza del segundo delta | Huella (SHA-256) |
|---|---|
| DELTA2-P1A.md | `e038a20107f5aebd46b34315a261f29316e3b7754db1465c247e177574fe1113` |
| bateria_equivalencia_sn9.py | `93f3e8addb21eb0b6513c833e1e96a7e2aa3ce14e5d370bc28c622be4e7ea675` |
| bateria_llamada_sn10.py | `e47128c632df6f91f8c77f3a36573b60d60c4d38d22b54be2407b450a026853c` |
| clasificar_respuesta_cruda.py | `9f8f3a73c85e34f3a060305003122d57beaa700ff60ece6eec291d415e0eaefb` |
| construir_delta2_p1a.py | `af106b2bfe9e0aa33cbbc79129edc7fb0a0d46eeead086d0984628abe3c6328c` |
| elegibilidad-delta2-resultado.json | `4fd7adfc8922c1f0a67c6e3543bf192183b92067d569f6946bd81175e42709a3` |
| elegibilidad_sn10_delta2.py | `2c999b3e6be5758100488e85a672d32d131ec3ec0e5a56c922381a5140930ecb` |
| generar_doc_delta2.py | `06ce667f931dd0026469b9ffbba26df2959190aca72e60324d53e0b06591e6f7` |
| llamada_sn10.py | `c473533dfae78e7f6ac8397993459881dc7cbe55d070143f0f968446d4a5fd07` |

Eve no había revisado el segundo delta sobre bytes (su veredicto
sobre el delta E1/E2 lo dice expresamente): sus nueve piezas
viajan en este paquete y quedan bajo su revisión aquí.

## 2. El aparato completo, en su estado final

Versión gobernante de cada pieza del aparato tras los dos deltas
(todas viajan en este paquete con estos bytes):

| Pieza | Versión gobernante | Huella (SHA-256) |
|---|---|---|
| catalogo-congelado.json (489 entradas) | P1a | `e7130ef8175bbad771ad86c4eff3fb717f1b00b34290467bfdc3f21098a66a24` |
| catalogo-endpoints.json (291 documentos + marcador 404) | P1a | `68bc44977b5be0c57a31bdb67127fc462a3ba6cc1ff4f227f618aa9b2ff7af0b` |
| clasificar_respuesta_cruda.py (clasificador T/V) | P1a (= delta 1 = delta 2) | `9f8f3a73c85e34f3a060305003122d57beaa700ff60ece6eec291d415e0eaefb` |
| llamada_sn10.py (capa de llamada) | **segundo delta, con el delta de la preparación de SN-11** (el segundo delta cierra D1; el delta de la preparación cierra el reparo R1 de Eve sobre esta preparación) | `0201b68c4266b476732c6b55f7132c6c88af7a632ca79774e9ef9fb41aab014a` |
| bateria_llamada_sn10.py | primer delta (= segundo) | `e47128c632df6f91f8c77f3a36573b60d60c4d38d22b54be2407b450a026853c` |
| bateria_equivalencia_sn9.py | segundo delta, con el delta de la preparación de SN-11 (casos de fallo de escritura de R1; cabecera corregida) | `baa1a6049327d4c2227536301c4c334d0905f70bd63f5383b76617ae2c91d6bd` |
| elegibilidad_sn10_delta2.py (elegibilidad con cota completa y D2) | segundo delta | `2c999b3e6be5758100488e85a672d32d131ec3ec0e5a56c922381a5140930ecb` |
| elegibilidad-delta2-resultado.json | segundo delta | `4fd7adfc8922c1f0a67c6e3543bf192183b92067d569f6946bd81175e42709a3` |
| elegibilidad_sn10.py + elegibilidad-resultado.json | P1a (etapa reproducida) | `79dcff44c500f06504877e34466500f51b1cb219d293d044c8441572b4241b69` / `fc1bc0dea855e3845d131bab98a5168c463024efdc99d81dea3fad64539293e0` |
| elegibilidad_sn10_delta.py + elegibilidad-delta-resultado.json | primer delta (etapa reproducida) | `2aa5a3d8eb0edda68c28675acc8691d47f22d8dcdd81fd0dfabc98704c2a89c2` / `3951618e05cd0d8795417c0d05e9f5122012822c18b00ac51682c8ea60b3c2e0` |
| computar_metricas_sn9.py + metricas-sn9.json (rangos) | P1a | `61f08f13cc1d22fa624e182f7aea86e8f034d87100ea47727b5c3baca3253d6e` / `c155da3bfd4de2942906f97ed21aa0596fe6a11ccbc4c4b93797b75170031d82` |
| drand-cadena-info.json (cadena fijada `8990e7a9…b2ce`) | P1a | `fcf35be5d74f73c785df566af0914881d18a5c5c9c875d530407295620cbd927` |
| entropia_sn11.py (regla estricta >, §4 del prerregistro) | delta E1/E2 | `6d797e951fea05d13219275aee55a585ae16aec88bb55aff8e36dfa77c2a9fea` |
| bateria_entropia_sn11.py + RESULTADOS-BATERIA-ENTROPIA-SN11.json | delta E1/E2 | `93b283a70a0d0e53b893bbfeba684676a00c6395e6fc0fe6ac61f5a062d87b0d` / `fff6517136f28a8fd5d7ad32e046312e1c5b4e75ccb20244dbd0fc17236a37d9` |
| Documentos de fase: P1A-CONGELADO.md, DELTA-P1A.md, DELTA2-P1A.md | sus paquetes | `96238209…a46a3` / `6a347524…e259` / `e038a201…113` |
| Constructores y generadores (construir_p1a.py, construir_delta_p1a.py, construir_delta2_p1a.py, generar_doc_delta.py, generar_doc_delta2.py) | sus paquetes | en sus manifiestos (§1) |

**Estado final de la elegibilidad, reproducido por ejecución en
esta comisión** (el código del segundo delta, por etapas, con
aserciones, sin mutar ningún fichero): los 202 de P1a se
reproducen id a id; los 159 del primer delta se reproducen id a
id con sus 43 exclusiones motivo a motivo; D2 excluye exactamente
`amazon/ergo-1.0` y `meta/muse-wonder`; **conjunto final: 157
elegibles en 88 dominios**. Sumas con la cota completa: los 20 más
caros, 5,09480853375 $; todos, 10,55076058875 $ (por candidato,
(2 llamadas + 1 rescate) × coste máximo por llamada).

## 3. Qué sustituye el §4 del prerregistro de SN-11 y qué se hereda

El documento `P1A-CONGELADO.md` viaja byte a byte como pieza
heredada; su §8 (ancla de T0 con margen de 24 horas, secreto S de
SN-10 y cadencia de fallo de la fuente con esperas de reloj) **no
gobierna en SN-11**: queda sustituido por el §4 del prerregistro
de SN-11 en su versión del delta E1/E2 — ancla T_APTO con la
identificación de su §4.2, secreto nuevo S11 (§4 de este
documento) y fallo de la fuente sin cadencia de reloj —, como el
propio prerregistro de SN-11 asienta en su §5 y en su §10.2. Todo
lo demás del congelado (catálogo, elegibilidad, identidad
operativa, aparato de libros fijado por huella contra la
preparación de SN-9, rangos, cadena drand) se hereda en su
integridad. La sustitución no es una afirmación de este paquete:
es el contenido del diseño con APTO de Eve sobre la raíz
`f142e358…a7e4e`.

**El párrafo de destino de `DELTA2-P1A.md` queda sustituido
también por este apartado** (reparo R3 del fallo de Eve sobre
la preparación completa): donde aquel documento dice «El
compromiso de S se mantiene: S no ha cambiado, sigue solo en
el PC y su compromiso sigue publicado antes de E:
`SHA-256(S) = c9d20e69e7eac08a247ec89089fdbf8b49f68de6ae57c594935aeaad7f72a540`»,
ese compromiso queda como **antecedente histórico** del
instrumento cerrado SN-10 — S está muerto con su instrumento,
como el §4 de este documento ya asentaba — y **el único
compromiso de secreto gobernante en PR-SN-11 es el de S11 del
§4 de este documento**
(`2415991b4be202aadde93d4d10c2375f6eb147095d508c73cdd8eedb5932971c`).
Ningún otro compromiso de secreto presente en las piezas
heredadas gobierna en este instrumento, ni es el que se
revelará y recomputará tras la entropía.

**Nota del delta de la preparación** (fallo de Eve sobre la
raíz `f5422d11081b273d21821db40f522df0a7fbfd915a543183b443b9e688e8d69e`,
reparos R1–R3): la versión gobernante de este documento es la
enmendada por ese delta, que sustituye además, dentro de la
preparación, las copias viajeras de `llamada_sn10.py` y
`bateria_equivalencia_sn9.py` por las corregidas por R1, y el
generador `ejecutar_verificaciones_sn11.py` con sus
resultados regenerados sin rutas locales absolutas (R2); las
huellas del §2 son ya las de las versiones corregidas. El
paquete del segundo delta en el expediente de SN-10 no se
toca: sus bytes y su raíz `08d2951f…9d45` quedan como se
recomputaron en el §1, y la tabla de piezas de ese apartado
es el registro de aquel paquete, no de las copias viajeras
enmendadas por este delta.

## 4. El secreto S11 y su compromiso

Procedimiento del §4.4 del prerregistro, ejecutado tal cual:

- S11 se generó **en el PC del fundador**, con proceso invisible
  (`pythonw`), el **2027-01-01T03:09:27+01:00**: 32 bytes de
  `secrets` en hexadecimal de 64 caracteres, escritos en
  `C:\Users\guill\cepa-senal-nueva-11\S11-secreto-sn11.txt`
  (fichero de 64 bytes; el generador lleva guarda: si el fichero
  existe, no regenera). S11 vive solo en el PC: no viaja en este
  paquete ni en ningún otro, y su valor no consta en el
  expediente.
- **Compromiso público de S11, publicado aquí antes del APTO:**
  `SHA-256(S11) = 2415991b4be202aadde93d4d10c2375f6eb147095d508c73cdd8eedb5932971c`
  (sobre los bytes UTF-8 de su forma hexadecimal, la función
  `compromiso_s11` de la pieza de entropía fijada). El orden
  compromiso → aprobación → entropía queda cerrado por dos
  lados: el compromiso precede al APTO y la entropía nace del
  APTO.
- El S de SN-10 quedó muerto con su instrumento: en esta fase
  **no se ha leído, ni usado, ni revelado** (de su fichero solo
  constan metadatos de directorio, como del resto de su carpeta);
  su compromiso (`c9d20e69…a540`) queda como antecedente
  histórico, no como pieza de SN-11. La semilla sellada de SN-9
  sigue muerta y no se reusa para nada.

## 5. Condiciones de apertura: lo verificado aquí y lo pendiente, con su sitio exacto

Las condiciones de apertura de la cualificación son las del §3.5
del prerregistro de SN-10, heredado por el §3 de SN-11, y se
comprueban **sin ninguna llamada de cualificación**:

- **Verificado en esta fase (a nivel de conjunto):** la
  elegibilidad produce **157 elegibles distintos en 88 dominios**,
  muy por encima del mínimo de 18 del punto 1 — reproducido por
  ejecución (§2) —. La escalera misma no existe todavía: se
  construye en P1b desde `semilla_orden`, y el punto 1 se
  verificará sobre ella allí.
- **Pendiente, con su sitio exacto — §3.5 puntos 1 a 4, en P1b
  (paso 4 de la secuencia del §5 del prerregistro de SN-11) y en
  todo caso verificados y asentados antes de la primera llamada
  de P2 (paso 5):** (1) la escalera mecánica produce ≥ 18
  elegibles distintos; (2) **el encaje del peor caso**: la suma,
  sobre todos los candidatos de la escalera, de su coste máximo
  de cualificación ((2 libros × 1 llamada + 1 posible rescate) ×
  coste máximo por llamada con la cota completa) es **≤ 0,55 $**;
  (3) los libros nuevos existen, cumplen el §3.4 heredado y han
  pasado la revisión de Eve de la fase P1b; (4) la secuencia de
  entropía del §4 de SN-11 se completó conforme a su regla (el
  APTO a este paquete es T_APTO; E se obtiene de la ronda
  gobernante y se verifica contra la cadena fijada; las
  derivaciones se publican en P1b). **Ninguna de estas
  verificaciones se declara cumplida en este paquete**, porque
  todas exigen objetos que aún no existen (E, la escalera, los
  libros). Como referencia **sin efecto de puerta**, la misma que
  P1a y el primer delta asentaron: sobre el conjunto final, la
  suma de los 20 candidatos más caros con la cota completa es
  5,09480853375 $ y la de los 20 más baratos, 0,11936088375 $; el
  encaje dependerá de qué 20 sortee la escalera, y si la suma de
  la escalera real supera 0,55 $, el instrumento cierra
  NO_EVALUADA por puerta de panel **sin llamadas**, conforme al
  §3.5 y al §3.7.6 heredados.
- La envolvente de la preparación de este ciclo se verifica en
  el §8: gasto asentado muy por debajo del tope de 0,80 $.

## 6. Las cuatro puertas de verificación de la casa, aplicadas a este paquete

Regla interna del 2027-01-01 (tras los fallos de P1a de SN-10 y
de su primer delta: equivalencias declaradas y no ejecutadas).
Ninguna pieza de este paquete se da por lista sin las cuatro,
con evidencia que viaja en el paquete:

**(a) Baterías diferenciales ejecutadas** para toda afirmación de
equivalencia o herencia — resultados en
`RESULTADOS-VERIFICACIONES-SN11.json`, generados por el script
`ejecutar_verificaciones_sn11.py` que viaja en el paquete:
las seis raíces y las 48 huellas recomputadas (§1); la batería de
equivalencia de la tipificación contra la pieza heredada real de
SN-9, localizada por su huella: **40/40** (los 35 casos del
segundo delta más los cinco del reparo R1 del fallo de Eve
sobre esta preparación: fallo de escritura sobre sin clave,
transporte, HTTP no-200, cuerpo no JSON y coste ilegible); la batería de la capa
de llamada: **22/22** (incluida la correspondencia registro →
clasificador en todos los casos enumerados por el fallo de Eve
sobre P1a); la batería incorporada del clasificador: **22/22**;
la batería de la pieza de entropía en su versión del delta:
**16/16**, con el JSON de resultados regenerado **byte a byte
idéntico** al de la pieza del paquete de diseño; la reproducción
por etapas de la elegibilidad (§2), sin mutaciones.

**(b) Tabla afirmación → prueba**: el §7 de este documento ata
cada «debe» de esta fase a su test o comprobación ejecutada.

**(c) Censo mecánico de campos, sin celdas vacías**: la pieza
`CENSO-CAMPOS-COSTES.json` (generada por
`censo_campos_costes.py`, que también viaja) enumera
mecánicamente **todo** campo que aparece en cualquier objeto
`pricing` de los bytes congelados — 15 campos, no la lista
escrita a mano del código heredado — y cierra la matriz campo ×
fuente (catálogo base, catálogo overrides, endpoint fijado base,
endpoint fijado overrides, otros endpoints) sobre los 157, con el
detalle por candidato. Resultado: la cota recomputada desde el
censo coincide con la del segundo delta en los 157 (0
discrepancias; sumas idénticas); los campos de exclusión
(`web_search`, `discount`) cuentan **cero no-ceros en las fuentes
operativas** sobre el conjunto final (en «otros endpoints»,
inalcanzables por la ruta fijada con `provider.only` y
`allow_fallbacks=false`, quedan 2 celdas de `web_search` y 16 de
`discount` no nulas, asentadas en el censo a la vista);
`internal_reasoning` e `input_cache_write_1h` están ausentes en
todas las fuentes sobre el conjunto (ambos sí están en el
conjunto enumerado por el código, así que si un candidato los
declarara entrarían en la cota: el primero por adición al lado
de salida, junto a `completion`, y el segundo por máximo en el
lado de prompt). **Hallazgo declarado del
censo**: la enumeración mecánica encuentra tres campos que el
conjunto listado a mano por el código heredado (`CAMPOS_PRECIO`)
no contenía — **`image_token`, `image_output` y
`audio_output`** —. En los bytes congelados aparecen solo en el
pricing de catálogo de 13 modelos de generación de imagen/audio
excluidos por NO_TEXTO mucho antes de la elegibilidad y en el
endpoint de uno de ellos; **sobre el conjunto final de 157 están
ausentes de todas las fuentes, verificado celda a celda**, y su
familia (unidades de imagen/audio) es la de los no disparables
con el cuerpo fijado. Se asientan aquí porque el censo de SN-11
los encontró y los cerró sobre el conjunto; el código heredado
no se ha modificado (la herencia no se altera), y la ausencia
verificada es el cierre que este paquete declara.

**(d) Pasada adversaria con un modelo frontera de otra familia**
(puerta reforzada hoy: la pasada la hace un modelo de otra
familia, no otra instancia de la misma): una llamada por
OpenRouter desde el PC a **x-ai/grok-4.7**, con un prompt cuyo
único encargo es falsar las declaraciones semánticas de este
documento y del §4 del prerregistro. La pieza
`PASADA-ADVERSARIA-SN11.md` trae el modelo, la huella del prompt,
el coste de la llamada desde `usage.cost`, la respuesta íntegra
y el cierre punto por punto de cada hallazgo (corregido en el
paquete o asentado con su respuesta). **Sin esa pasada ejecutada
y cerrada, este paquete no se habría dado por listo.**

## 7. Tabla afirmación → prueba de esta fase

| Afirmación (el «debe» y su fuente) | Prueba ejecutada |
|---|---|
| La preparación de SN-11 es la de SN-10 heredada por raíces (prerregistro SN-11 §5.2 y §10) | Recomputación de las 6 raíces y las 48 huellas contra sus manifiestos: coinciden (§1; `RESULTADOS-VERIFICACIONES-SN11.json` A) |
| El segundo delta se incorpora íntegro y sin alterarlo (§10.4) | Su raíz recomputa (`08d2951f…9d45`) y sus 9 piezas viajan con las huellas de su manifiesto (§1) |
| La pieza de entropía es la del delta E1/E2: primera ronda con instante **estrictamente mayor** que T_APTO (§4.3) | Huella de la pieza `6d797e95…9fea`; batería re-ejecutada 16/16 con el borde exacto pasando a la ronda siguiente y el vector de Eve (6780699) reproducido; resultados regenerados byte-idénticos |
| T_APTO es solo el mensaje de Eve con el APTO expreso que nombra la raíz de este paquete (§4.2) | Identificación fijada en el prerregistro con APTO; este paquete pide ese mensaje y ningún otro como ancla (carta y §0) |
| La tipificación de la capa de llamada reproduce la heredada de SN-9 caso a caso (cierre D1, con el reparo R1 del fallo de Eve sobre esta preparación) | Batería de equivalencia ejecutada contra la pieza heredada localizada por su huella: 40/40, incluidos los casos de fallo de escritura sobre cada estado previo (el fallo de escritura solo degrada COMPLETADA; SIN_RESPUESTA y RESPUESTA_RECIBIDA se conservan) y los casos en que la heredada no produce tipo, declarados en DELTA2-P1A.md |
| La capa de llamada fija proveedor (`provider.only`, `allow_fallbacks=false`) y preserva el registro crudo íntegro (cierre R1) | Batería de la capa ejecutada: 22/22 — incluye el caso de cuerpo exacto, que asevera `provider == {only: [proveedor del endpoint fijado], allow_fallbacks: false}` y el conjunto exacto de claves del cuerpo —, con los casos de correspondencia registro → campos del clasificador del fallo de Eve sobre P1a; la batería importa la capa desde su propio directorio, así que el 22/22 ejecutado corre sobre la versión gobernante de la capa en esta preparación: la del segundo delta con la corrección del reparo R1 (`0201b68c…`) |
| El clasificador T/V opera solo sobre el registro crudo, sin verdad de terreno (delta R4 de SN-10) | Su batería incorporada ejecutada: 22/22; y la correspondencia en la batería de la capa. La garantía es de interfaz, revisable en los bytes: la única entrada de la función es el registro crudo (su firma no admite la verdad de terreno ni la clave de corrección), así que ninguna batería tiene que demostrar un «nunca» que la pieza ya cierra por construcción |
| La elegibilidad final es 157 en 88 dominios con la cota completa (cierres R2 y D2) | Reproducción por etapas ejecutada (202 → 159 → 157) con aserciones y sin mutaciones; censo diferencial de la cota: 0 discrepancias en 157 |
| Ningún campo de cargo queda fuera de la cota, de una exclusión o de un cierre declarado (fallo de Eve sobre P1a, R2 y D2) | Censo mecánico campo × fuente sin celdas vacías sobre los 157 (pieza `CENSO-CAMPOS-COSTES.json`): 15 campos enumerados por máquina, cada uno con su clase de cierre; hallazgo de los tres campos no listados, cerrado por ausencia verificada y declarado en §6c |
| S11 es nuevo, vive solo en el PC y su compromiso precede al APTO (§4.4) | Recibo de generación en el PC (2027-01-01T03:09:27+01:00; fichero de 64 bytes; generador con guarda anti-regeneración); compromiso en §4; S11 no aparece en ninguna pieza (barrido del §9) |
| El S de SN-10 no se toca ni se revela (§4.4) | No se ha leído su fichero en esta fase (solo metadatos de directorio); su compromiso consta solo como antecedente |
| Esta preparación no usa esperas de reloj y el diseño no contiene ninguna espera fijada por duración (norma del fundador del 2027-01-01 02:30 y su precisión de las 02:49: minutos, como mucho en torno a una hora) | La única magnitud temporal de esta fase es trabajo y revisión; la entropía no se ha usado: no existe E ni se ha leído ronda alguna. La única espera del diseño es la cadencia pública de la cadena fijada (1–30 s hasta la ronda siguiente al APTO): no es una duración fijada por nosotros sino el mecanismo que el fundador aprobó al decidir SN-11, con APTO de Eve, y queda dos órdenes por debajo de su cota de minutos |
| Las envolventes se respetan: preparación del ciclo ≤ 0,80 $, suelo de 2,00 $ intacto (§6) | Asiento de gasto del §8: diseño 0 $ + pasada adversaria (única llamada, con guarda de suelo en su lanzador); ninguna otra llamada de pago en el ciclo |
| Ninguna condición de apertura que exija la escalera se declara cumplida antes de tiempo (§3.5 heredado) | §5 de este documento: verificadas solo a nivel de conjunto; las de la escalera quedan asentadas como pendientes con su sitio exacto (P1b y antes de la primera llamada de P2) |

## 8. Gasto de la fase y envolventes

Gasto del ciclo de SN-11 hasta este paquete: diseño y delta de
diseño, **0 $**; consulta EA detenida, **0 $ asentables**;
preparación: **una sola llamada de pago**, la pasada adversaria
de la puerta 4 — modelo `x-ai/grok-4.7`, coste desde `usage.cost`:
**0,259166 $** (detalle en `PASADA-ADVERSARIA-SN11.md`) —.
Total de la preparación del ciclo: **0,259166 $**, dentro de
la envolvente de preparación de **≤ 0,80 $** (§6 del
prerregistro); el suelo de OpenRouter de 2,00 $ no se ha roto
(la llamada llevaba la guarda de suelo del lanzador: estimación
conservadora previa y omisión si la rompía). Ninguna otra llamada
de pago, ningún uso de entropía.

## 9. Barrido, alcance y secuencia

**Barrido propio del paquete, completo:** 0 menciones al proyecto
hermano privado (sin distinción de mayúsculas), 0 citas ni
resúmenes de conversaciones privadas, 0 segundo apellido del
fundador, 0 saldos exactos ni cifras deducibles, 0 claves, 0
correos; sin S11 (solo su compromiso) y sin semilla alguna (no
existe E ni semilla derivada en esta fase). La única ruta local
que aparece en el paquete es la del fichero del secreto en el
PC, declarada en el §4 de este documento como ya lo hizo el §8
del congelado de SN-10 que Eve revisó: es la dirección del
fichero, no su contenido, y se declara aquí para que la
afirmación del barrido sea exacta (la pasada adversaria de la
puerta 4 cazó la versión anterior de esta frase, que declaraba
cero rutas; su cierre consta en `PASADA-ADVERSARIA-SN11.md`). Las únicas apariciones del patrón de clave en las piezas
son la expresión de localización del lanzador heredado y las
claves sintéticas de las baterías, como en los paquetes
anteriores de la serie.

**Alcance:** este paquete congela la preparación previa al APTO.
No contiene ni autoriza entropía, escalera, libros,
cualificación, probe, corrida, juicio, génesis ni registro. Si
Eve da el APTO expreso nombrando la raíz de este paquete, ese
instante es T_APTO y la secuencia sigue por el §5 del
prerregistro: entropía por la primera ronda pública con instante
estrictamente posterior, P1b a su revisión expresa (con las
condiciones de apertura del §5 de este documento verificadas en
su sitio), P2, y la secuencia heredada de confirmación, probe,
revelado de S11, corrida y juicio.
