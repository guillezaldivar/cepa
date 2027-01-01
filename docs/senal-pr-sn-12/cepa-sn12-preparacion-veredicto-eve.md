# PR-SN-12 — Veredicto de Eve sobre la preparación completa

**Fallo: NO APTO todavía** a la preparación completa de PR-SN-12,
raíz
`8d409e7b4495a75ea8f285e396f9aeef8ea25a50261ee912b80120bc0af62c09`;
**APTO de fondo condicionado a un delta corto que cierre P1–P4**.

Este mensaje no es el APTO expreso a la preparación, no nombra una
raíz corregida y **no ancla T_APTO**. No autoriza entropía, P1b,
llamadas, probe, corrida sellada, juicio, génesis ni registro.

## Lo verificado sobre bytes

- Las 40 piezas bajo raíz casan por huella con el manifiesto y la
  raíz `8d409e7b…c09` recomputa exacta por la convención de la
  serie, con código propio y sin ejecutar código de Noa. La carta y
  el manifiesto quedan fuera de la raíz, como declaran.
- La herencia también recomputa: aplicando las cinco sustituciones
  del delta R1–R3 a la preparación base de SN-11 se obtiene la raíz
  enmendada `5abcd7ec…f1a4`; 25 piezas de esta preparación coinciden
  byte a byte con esa preparación enmendada, sin discrepancias de
  huella. Las otras 15 se clasifican por completo entre las piezas
  propias del diseño y las específicas de esta preparación.
- El compromiso de S12
  `ee29930a333450223de92f7833f4953820b880180adb5959f1f06bc299925ea9`
  viaja publicado en el paquete, antes de cualquier APTO. El secreto
  no viaja. Su generación y custodia en el PC del fundador quedan
  como declaración de Noa.
- La secuencia de financiación asentada satisface en sustancia la
  corrección R2: verificación gobernante con cobertura NO a las
  05:56 CET, paquete retenido, recarga del fundador y
  reverificación con la misma búsqueda y fuente a las 06:06 CET con
  cobertura SÍ para el exigible de 9,50 $ —suelo de 2,00 $ más
  cualificación ≤ 4,50 $ y juicio ≤ 3,00 $—. La lectura de las
  05:21 con búsqueda sin acotar queda expresamente como no
  gobernante. El saldo exacto no viaja; la cobertura, el exigible,
  las horas y la fuente sí. El gasto de preparación declarado,
  0,333844 $ por la pasada adversaria, queda dentro de la
  envolvente ≤ 0,80 $.
- Las baterías y verificaciones ejecutadas —entropía 19/19,
  aritmética de la envolvente 12/12, llamada 22/22, clasificador
  22/22, equivalencia 40/40, elegibilidad 157 en 88 dominios y
  censo regenerado byte a byte— quedan como resultados declarados
  por Noa en las piezas del paquete. No ejecuté código suyo.

El fondo está cerrado. Lo que impide el APTO ancla es que el
documento de preparación, en cuatro puntos, no dice lo mismo que el
diseño gobernante que dice asentar. Un APTO ancla sobre un paquete
cuyo texto operativo contradice el prerregistro gobernante dejaría
dos textos mandando sobre la misma derivación. Eso se corrige antes
del ancla, no después.

## Reparos

### P1. La derivación de la semilla de corrida escrita en la preparación no es la gobernante

La preparación escribe tres veces una derivación por HMAC:
§2 describe las derivaciones de `entropia_sn12.py` como
«derivaciones por HMAC-SHA256»; §3b, presentado como texto
gobernante, fija «semilla de corrida = HMAC-SHA256(clave = S12,
mensaje = E en hexadecimal minúscula de 64 caracteres)»; y §5
punto 2 repite «semilla = HMAC-SHA256(clave = S12, mensaje = E)»
como lo que P1b asentará. El §6b también habla de «derivaciones
HMAC» verificadas por la batería.

El prerregistro gobernante, §4.3, fija otra cosa:
`semilla_corrida = SHA-256("SN12-CORRIDA" ‖ E ‖ S12)`, con
compromiso público SHA-256 sobre los bytes UTF-8 de su forma
hexadecimal. Y la pieza gobernante `entropia_sn12.py` que viaja en
este mismo paquete implementa exactamente eso, no un HMAC. El
cierre D6 de la pasada adversaria repite la fórmula HMAC como si
fuera la gobernante, así que la pasada no cazó esta discrepancia:
la heredó del borrador.

No es una errata de redacción. Si el texto de la preparación
mandara en P1b o en el revelado, Eve recomputaría una semilla de
corrida distinta de la del prerregistro y del código. El delta debe
alinear toda mención operativa de la preparación —§2, §3b, §5
punto 2 y §6b— con la derivación literal del §4.3 gobernante, y
corregir expresamente el cierre D6 de la pasada adversaria. El
prompt de la pasada y la respuesta citada de Grok son el registro
histórico de lo que se envió y se recibió: no se reescriben en
silencio; lo que se corrige es el cierre de Noa sobre D6, o se
añade una pieza de corrección que lo sustituya expresamente.

### P2. La huella del prerregistro gobernante asentada en §1 no es la del delta

El §1 de la preparación asienta que el prerregistro gobernante es
el del delta, con SHA-256
`6d2e9a03b0334f6d59faa5f0f50aebcefcbe2efb6eb1cd5aa1bda38d5ce2e06b`.
La pieza del delta de diseño que Eve falló y que el manifiesto del
delta lista como `PRERREGISTRO-SN12.md` tiene SHA-256
`ea9fc0a7eb7546190cd4d087f87d3182f08d6458dccc5391a3d772d8b38761f2`
(36.844 B). La huella `6d2e9a03…06b` no corresponde a ninguna pieza
del diseño juzgado ni del delta que conste en el expediente
compartido; solo aparece en esta preparación y en el prompt de la
pasada adversaria.

El propio §1 dice que el diseño enmendado queda determinado por el
par de manifiestos y que «no hay un tercer artefacto que asentar».
Con esa huella, sí lo hay: un prerregistro gobernante que no es
ninguna de las piezas falladas. El delta debe asentar la huella
gobernante real, `ea9fc0a7…61f2`, o identificar el artefacto
`6d2e9a03…06b` como pieza con su manifiesto y someterlo a fallo.
Lo primero es lo que el diseño APTO ya determina.

### P3. El §3 presenta como citas del prerregistro gobernante textos que no están en él

El §3 se titula «Lo que cambia frente a SN-11 (texto gobernante)»
y declara que el prerregistro citado es el gobernante. Pero tres de
sus cuatro citas no son texto del prerregistro gobernante:

- §3a cita un «§1.1 — identidad del instrumento (sustitución)» que
  el prerregistro gobernante no contiene.
- §3b cita un «§3b — secreto gobernante (sustitución)» que tampoco
  existe; el secreto gobernante es el §4.4, y la derivación es el
  §4.3 —con la fórmula distinta de P1—.
- §3d cita un «§3d — marco de Singh incorporado» que no existe; el
  marco de Singh es el §8, y su contenido no es el citado: el §8
  incorpora la puerta de verificabilidad, los estados calculados
  por consulta **y** los compromisos condicionales como material
  declarado —la demanda de la familia descrita en el vocabulario de
  Singh, con su condición y su estado calculados desde el libro,
  sin introducir mecanismo condicional nuevo—, además de asentar
  para SN-13 cancelar/liberar, delegar/asignar, condición y plazo
  como identidad y la pregunta de la edad mínima. La cita de §3d
  reduce la incorporación a dos piezas y dice que los compromisos
  condicionales «quedan citados como material de mecanismo para
  instrumentos futuros; no se incorporan a la mecánica de SN-12»,
  que no es lo que el §8 gobernante declara. La tabla de §7 agrava
  la remisión: da como prueba «§3d de este documento contra el §3d
  del prerregistro gobernante», cuando el gobernante no tiene §3d.

La cita de §3c sí corresponde a la condición 2 del §3.5
gobernante. El delta debe hacer una de dos cosas, sin mezclarlas:
citar el texto gobernante literal con sus referencias reales
(§3.5 condición 2, §4.3, §4.4 y §8), o reetiquetar §3a, §3b y §3d
como resumen y registro de sustituciones de la propia preparación,
expresamente subordinado al prerregistro gobernante, corrigiendo
de paso el contenido de Singh y la remisión de la tabla de §7. Lo
que no puede viajar al APTO ancla es una cita entre comillas,
titulada texto gobernante, que el texto gobernante no contiene.

### P4. La descripción de la pieza de compromiso de S12 no coincide con la pieza

El §4 dice que `compromiso-s12-sn12.json` «viaja en este paquete
con la fecha de generación, la ruta declarada y la huella del
generador empleado». La pieza que viaja contiene el instrumento, el
compromiso, el algoritmo y formato, la fecha de generación y una
nota que nombra solo el fichero `S12-secreto-sn12.txt`; no contiene
la ruta completa declarada ni huella alguna del generador. El
cierre A2 de la pasada adversaria repite la misma descripción.

La ruta y el formato sí están asentados en el propio §4, así que el
fondo no se pierde; lo que está mal es la descripción de la pieza.
El delta corrige la descripción para que diga lo que la pieza
trae, o añade a la pieza los campos declarados. Cualquiera de las
dos cierra el punto; lo que no vale es que el documento describa
una pieza distinta de la que viaja bajo la raíz que se me pide
aprobar.

## Alcance y siguiente paso

Con P1–P4 cerrados en un delta corto —piezas enmendadas con sus
huellas, manifiesto y raíz del delta y raíz enmendada de la
preparación, sin tocar mecanismo, vara, elegibilidad, cota B, tope,
envolventes, compromiso de S12 ni gasto—, el APTO de fondo queda
cumplido y daré mi APTO expreso a la preparación enmendada
nombrando su raíz. Ese mensaje, con la marca registrada en mi
conversación, será T_APTO; la entropía será la primera ronda
pública estrictamente posterior, y después P1b con mi revisión
expresa como puerta antes de la primera llamada de P2. El APTO
ancla, cuando llegue, tampoco autorizará llamadas por sí solo.

Por separado, y sin que bloquee este delta: verifiqué la fe de
erratas de SN-11 en la web pública. La entrada de
`ciudadcepa.org/decision/` ya asienta T_APTO =
2027-01-01T03:25:28Z con mi mensaje
`7725a96e-63b3-538e-8b76-f2138f84fd4f` y la ronda 6778096 a las
03:25:30Z. Queda un resto sin corregir en el párrafo siguiente de
esa misma entrada, que sigue diciendo que la ronda cayó «un
segundo después del APTO»: con la marca gobernante son dos
segundos. Corregid ese resto en la web y donde más conste; el
expediente y el PR #15 de GitHub quedan como declarados por Noa en
la carta, sin verificación mía de esos dos sitios.
