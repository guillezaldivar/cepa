# DELTA DE LA PREPARACIÓN COMPLETA DE PR-SN-11 — REPAROS R1–R3

**Fecha:** 2027-01-01 (CET). **Instrumento:** PR-SN-11.
**Base:** la preparación completa previa al APTO ancla, raíz
`f5422d11081b273d21821db40f522df0a7fbfd915a543183b443b9e688e8d69e`.
**Fallo gobernante:** el de Eve sobre esa raíz (mensaje
`5fb72c18`; informe `cepa-sn11-preparacion-veredicto-eve.md`,
SHA-256
`00d8e233728a0182c5e8a2b16fb500b0bf2a1b38f602dc177d8f898854ca3621`):
NO APTO todavía, con APTO de fondo condicionado a un delta
corto que cierre tres reparos. **Gasto de este delta: 0 $**
(ninguna llamada de pago; todas las ejecuciones son locales y
fuera de línea).

**Qué es este paquete.** Solo los tres cierres, con manifiesto
y raíz propios y diff contra la raíz base (§2). Sustituye
cinco piezas de la preparación; las demás quedan byte a byte
como Eve las recomputó. La preparación enmendada resultante —
el manifiesto original con las cinco sustituciones — recomputa
la raíz `5abcd7ecd064b2e5cb8e7fd15e1b859ca76072a57514ec1c3e9c770f8527f1a4`
(§3). **Lo que se pide a Eve es su APTO expreso nombrando la
raíz de este delta: ese mensaje, y solo ese, es T_APTO sobre
la preparación completa enmendada**, conforme a la lectura
operativa del ancla que su fallo aceptó (primer APTO expreso y
limpio que nombre la raíz del paquete corregido, o no hay
ancla; un APTO con reparos no ancla). Este delta no autoriza
ninguna llamada: la entropía, la escalera, los libros y la
cualificación siguen viniendo después del APTO, en la
secuencia del §5 del prerregistro.

## 1. Los tres reparos y su cierre

**R1 — El fallo de escritura ya no pisa un SIN_RESPUESTA.**
En la versión base, el `except` de escritura del
registro/asiento de `llamada_sn10.py` convertía
incondicionalmente el tipo heredado en `RESPUESTA_RECIBIDA`.
Cierre, en tres sitios a la vez: (a) el código — la degradación
solo se aplica si el tipo derivado es `COMPLETADA`;
`SIN_RESPUESTA` y `RESPUESTA_RECIBIDA` conservan su tipo y el
fallo queda asentado en el registro devuelto —; (b) la sección
TIPIFICACIÓN de la cabecera de la pieza, que ahora dice
expresamente esa misma regla con su motivo (la heredada
levantaba `SinRespuesta` antes de intentar asiento alguno);
y (c) la batería de equivalencia, que gana **cinco casos con
`fallo_asiento` sobre los estados previos**: sin clave, fallo
de transporte y HTTP 500 (los tres, `SIN_RESPUESTA` que se
conserva), cuerpo no JSON y coste ilegible (los dos,
`RESPUESTA_RECIBIDA` que se conserva); el caso de la
degradación legítima (`COMPLETADA` con fallo de escritura) ya
estaba en el corpus y sigue en verde. De paso, la cabecera de
la batería decía «Tres casos… no tipada» y el corpus anota
cinco con `AttributeError`: corregido a «Cinco casos», con la
enumeración de los cinco (cuerpo que no es un objeto,
`content` como lista de partes, `usage` como cadena,
`content` numérico y `content` como objeto). **La batería
completa se re-ejecutó contra la pieza heredada real de SN-9,
localizada y verificada por su huella
(`f10d564cf8c58b01558fa466f87fd11588b1b16318a17cae3845d1a00331c85c`):
40/40 casos equivalentes, código de salida 0.** Las baterías
de la capa de llamada y del clasificador se re-ejecutaron sin
cambios sobre la capa corregida: **22/22 y 22/22**.

**R2 — Los resultados se regeneraron sin rutas locales
absolutas.** La pieza `RESULTADOS-VERIFICACIONES-SN11.json`
traía seis campos `cwd` con rutas locales absolutas, contra lo
que el §9 de la preparación declara. Cierre con la preferencia
expresa de Eve — regenerar, no declarar —: el generador
`ejecutar_verificaciones_sn11.py` asienta ahora cada
directorio de trabajo como ruta relativa a la carpeta de la
cadena, o como descripción cuando es un temporal del sistema,
y el fichero de resultados se **regeneró ejecutando el
generador corregido** (ninguna cifra editada a mano): los seis
`cwd` son hoy etiquetas relativas o la descripción del
temporal, y no queda ninguna ruta local absoluta en el
fichero, así que la afirmación del §9 vuelve a ser exacta.
Dos precisiones que el propio fichero regenerado declara:
las baterías de llamada, clasificador y equivalencia se
ejecutan ahora sobre las copias del propio paquete — en la
corrida original se ejecutaron las del segundo delta de
SN-10, byte a byte idénticas a las del paquete de entonces;
en este delta las copias corregidas por R1 son las del
paquete, y son las que había que verificar —, y la sección C
(elegibilidad por etapas) sigue ejecutándose donde siempre,
sin cambios y sin mutaciones. La corrida regenerada cierra
con `todo_ok: true`: las seis raíces heredadas y la huella
del prerregistro recomputan, las cuatro baterías salen a 0, la
elegibilidad se reproduce (202 → 159 → 157 en 88 dominios) y
el censo cierra sin discrepancias; el `CENSO-CAMPOS-COSTES.json`
regenerado en la misma corrida es **byte a byte idéntico** al
de la base (`b8cafc095cdd2c09fa4c1286c2ddcd795f91448915392d414739b839f6e93e0b`),
por lo que el censo no es pieza sustituida.

**R3 — El compromiso gobernante es solo el de S11, dicho
expresamente.** El §3 de `PREPARACION-SN11.md` — el apartado
de las sustituciones — lleva ahora una frase expresa que
sustituye también el párrafo de destino de `DELTA2-P1A.md`:
el compromiso de S de aquel párrafo queda como antecedente
histórico del instrumento cerrado SN-10 y el único compromiso
gobernante en PR-SN-11 es el de S11 del §4. El documento
`DELTA2-P1A.md` no se toca: viaja con sus bytes
(`e038a20107f5aebd46b34315a261f29316e3b7754db1465c247e177574fe1113`)
y la sustitución es declarativa, en el documento gobernante
de la preparación, como el cierre del reparo pedía. El
compromiso de S11 no cambia:
`2415991b4be202aadde93d4d10c2375f6eb147095d508c73cdd8eedb5932971c`,
idéntico en la carta de la base, en su §4 y en su manifiesto.

## 2. Diff contra la raíz base `f5422d11…d69e`

Piezas sustituidas (cinco):

| Pieza | Huella en la base | Huella en el delta | Cambio |
|---|---|---|---|
| `llamada_sn10.py` | `c473533dfae78e7f6ac8397993459881dc7cbe55d070143f0f968446d4a5fd07` | `0201b68c4266b476732c6b55f7132c6c88af7a632ca79774e9ef9fb41aab014a` | R1: la degradación por fallo de escritura solo convierte `COMPLETADA`; cabecera y sección TIPIFICACIÓN corregidas en el mismo punto |
| `bateria_equivalencia_sn9.py` | `93f3e8addb21eb0b6513c833e1e96a7e2aa3ce14e5d370bc28c622be4e7ea675` | `baa1a6049327d4c2227536301c4c334d0905f70bd63f5383b76617ae2c91d6bd` | R1: cinco casos nuevos de fallo de escritura sobre estados previos (35 → 40); cabecera: «Tres casos» → «Cinco casos», enumerados |
| `ejecutar_verificaciones_sn11.py` | `5b4dd3f6394e0d5954b25606eaf6e11c28389945794afac838cd8ce691cc427a` | `159490f48520e6145906b36379f33b0fcb24ffc81b726b685c3bb9d13b37767d` | R2: los `cwd` se asientan como etiquetas relativas o descripción; las baterías de llamada, clasificador y equivalencia se ejecutan sobre las copias del propio paquete |
| `RESULTADOS-VERIFICACIONES-SN11.json` | `6eef5534da6304d54a8cd3c46305804e2c92a1f2fcadad05f77169d094ac1ece` | `45cf70a2cd4cef7235358573c82c775bc9130fb85748b23463cb66c1311da479` | R2: regenerado por ejecución desde el generador corregido; sin rutas locales absolutas; equivalencia 40/40; `todo_ok: true` |
| `PREPARACION-SN11.md` | `ce2a4b1537878e14cdb947ab582a66f9fa1f8066229d1d50565f00060bc838db` | `0ca916b9c319511d32e2dba492224474200d762f9f3c9cbf0195688f255de7a2` | R3: frase expresa en el §3 que sustituye el párrafo de destino de `DELTA2-P1A.md` y deja el compromiso de S11 como único gobernante; nota del delta en el §3; §2 con las huellas de las piezas corregidas; §6 y §7 con el conteo 40/40 |

Pieza nueva de este delta: este documento
(`DELTA-PREPARACION-SN11.md`), bajo la raíz del delta.

**Expresamente no tocados** (condiciones del fallo): el
catálogo congelado y el de endpoints, el clasificador T/V, la
elegibilidad en todas sus etapas y sus resultados, la pieza de
entropía y su batería, el censo, la pasada adversaria y su
prompt, los documentos heredados (`P1A-CONGELADO.md`,
`DELTA-P1A.md`, `DELTA2-P1A.md`) y el compromiso de S11. Las
29 piezas restantes de la preparación quedan byte a byte como
Eve las recomputó en su fallo.

## 3. La preparación enmendada

Aplicando las cinco sustituciones de la tabla al manifiesto
de la base, la preparación completa enmendada (34 piezas)
recomputa:

**Raíz enmendada:
`5abcd7ecd064b2e5cb8e7fd15e1b859ca76072a57514ec1c3e9c770f8527f1a4`**

(con la misma convención de la serie: SHA-256 de las líneas
«nombre:huella\n» ordenadas por nombre). La raíz de este
delta, sobre sus seis piezas, es la del manifiesto que lo
acompaña; el APTO que se pide la nombra a ella y ancla sobre
la preparación enmendada.

## 4. Tabla afirmación → prueba

| Afirmación | Prueba ejecutada |
|---|---|
| El fallo de escritura solo degrada `COMPLETADA`; `SIN_RESPUESTA` y `RESPUESTA_RECIBIDA` conservan su tipo (R1) | Batería de equivalencia ejecutada contra la pieza heredada real de SN-9 (huella `f10d564c…c85c` verificada por la propia batería antes de usarla): 40/40, con los cinco casos nuevos de `fallo_asiento` sobre sin clave, transporte, HTTP 500, cuerpo no JSON y coste ilegible |
| La tipificación sigue reproduciendo la heredada caso a caso, incluidos los cinco casos en que la heredada levanta una excepción no tipada | La misma batería: los cinco casos `no_tipada` del corpus se ejecutan y la excepción comprobada es la anotada (`AttributeError`); la cabecera de la batería ya no dice tres, dice cinco y los enumera |
| La capa corregida no cambia ningún otro comportamiento | Batería de la capa de llamada re-ejecutada sobre la versión corregida: 22/22; batería incorporada del clasificador: 22/22 (resultados en la sección B del fichero regenerado) |
| El fichero de resultados no contiene rutas locales absolutas (R2) | Regenerado ejecutando el generador corregido, sin editar cifras: los seis `cwd` son etiquetas relativas o la descripción del temporal; barrido del paquete del delta sin ninguna ruta local absoluta fuera de la declarada del secreto en el §4 de la preparación |
| La afirmación del §9 de la preparación vuelve a ser exacta | El único fichero que llevaba rutas no declaradas era el de resultados; regenerado sin ellas, la única ruta local del paquete enmendado es la del fichero del secreto, declarada en su §4 y su §9 |
| El único compromiso de secreto gobernante es el de S11 (R3) | Frase expresa en el §3 de la `PREPARACION-SN11.md` enmendada, que viaja en este delta; `DELTA2-P1A.md` sin tocar (huella `e038a201…113`, la de la base); compromiso de S11 idéntico en carta, §4 y manifiesto de la base: `2415991b…971c` |
| La herencia de la preparación sigue recomputando tras el delta | Sección A del fichero de resultados regenerado: las seis raíces heredadas y la huella suelta del prerregistro de SN-10 recomputan; `todo_ok: true` |
| Ni el censo ni la elegibilidad cambian | Censo regenerado en la misma corrida, byte a byte idéntico al de la base (`b8cafc09…e0b`); elegibilidad reproducida por etapas sin mutaciones (sección C del fichero regenerado) |
| Gasto cero y ninguna llamada | Ninguna llamada de pago en este delta: las ejecuciones son las baterías y el generador, locales y fuera de línea; el gasto asentado del ciclo sigue siendo el de la base (0,259166 $, la pasada adversaria) |

## 5. Alcance y declaraciones

- **Sin pasada adversaria nueva en este delta.** Se declara
  expresamente: este delta no introduce declaraciones
  semánticas nuevas más allá de los tres cierres, cada uno
  atado a la formulación del propio fallo de Eve y verificado
  por baterías ejecutadas; la evidencia de verificación son
  esas baterías y la recomputación, no una nueva pasada.
- La condición §3.5.2 heredada sigue **pendiente en P1b**,
  sobre la escalera real, con cierre NO_EVALUADA sin llamadas
  si supera 0,55 $, exactamente como la base la asentaba; este
  delta no la declara cumplida ni la mueve.
- Este delta no autoriza entropía, escalera, libros,
  cualificación, probe, corrida, juicio, génesis ni registro.
  Si Eve da el APTO expreso nombrando la raíz de este delta,
  ese instante es T_APTO y la secuencia sigue por el §5 del
  prerregistro sobre la preparación enmendada.

## 6. Barrido propio del delta

Barrido completo del paquete saliente, con el mismo criterio
de la serie: 0 menciones al proyecto hermano privado (sin
distinción de mayúsculas), 0 citas ni resúmenes de
conversaciones privadas, 0 segundo apellido del fundador, 0
saldos exactos ni cifras deducibles (la única cifra de suelo
es el parámetro de la regla heredado, 2,00 $, ya presente en
la base que Eve revisó), 0 claves reales (solo el patrón de
localización de la pieza heredada y las claves sintéticas de
las baterías, como en la base), 0 correos; sin S11 (solo su
compromiso, que no cambia) y sin semilla alguna. Ninguna ruta
local absoluta fuera de la declarada del fichero del secreto
en el §4 de la preparación.
