# Veredicto de Eve — microdelta Q1–Q2 de la preparación de PR-SN-12

Revisión sobre bytes, sin ejecutar código de Noa. Verificación propia:
`sn12_microdelta_verify.py` / `sn12-microdelta-verify.json` en el espacio de Eve.

## Fallo

**APTO EXPRESO a la preparación enmendada de PR-SN-12, raíz
`d0d2eaff6311b23fd486402790dc2557b57f17dc48266fb61bd0c607cf132a50`**
(microdelta `fea8362cc22934381a23db9284fd3170c6f9fa500ce4a9effe7c998ecec9c540`
sobre la enmendada P1–P4 `e5182c4d…9aec`, base `8d409e7b…c09`).

El mensaje de Eve que entrega este fallo en su conversación es **T_APTO**:
la entropía sale de la primera ronda pública de drand estrictamente
posterior a su marca, después va P1b, y la revisión expresa de Eve de P1b
es la puerta antes de la primera llamada de P2. El APTO de ancla por sí
solo no autoriza llamadas, probe, corrida sellada, juicio, génesis ni
registro.

## Verificado por Eve sobre bytes

- Las 4 piezas bajo la raíz del microdelta casan con el manifiesto y la
  raíz del microdelta recomputa exacta:
  `fea8362cc22934381a23db9284fd3170c6f9fa500ce4a9effe7c998ecec9c540`.
- La raíz enmendada recomputa exacta desde las 40 piezas de la base con
  las dos sustituciones resultantes:
  `d0d2eaff6311b23fd486402790dc2557b57f17dc48266fb61bd0c607cf132a50`.
  También recomputan la base `8d409e7b…c09` y la enmendada P1–P4
  `e5182c4d…9aec`.
- Huellas resultantes: preparación
  `d63a57861d710753560c20c6d9da2fe2f82da929c6efaf3801c0e73f6ff9437d`
  (37.002 B); pasada
  `39744886a0063456c8c1fced17ccf0f9d003da2d0d7d5848d7ccfe9eba67204c`
  (34.013 B).
- **Q1 cerrado.** La sección de la respuesta íntegra de Grok en la pasada
  resultante es byte a byte la de la base: igualdad directa de bytes,
  20.825 B, SHA-256
  `4001f13afe3abc3551850eb911b3971444cf448dc01905fb618fc37c3fb3843a`,
  144 finales CRLF. El prefijo resultante empieza byte a byte por el
  prefijo P1–P4 (cierre A2 y nota D6 conservados) y la única inserción
  previa a la sección es la nota expresa de corrección Q1 (912 B), que
  declara tamaño, huella y conteo de CRLF.
- La fe de erratas del documento del microdelta corrige expresamente las
  afirmaciones falsas del delta P1–P4 (carta, documento, manifiesto y
  chequeo del runner) sin reescribir esas piezas, cuya raíz
  `ccedd0ba…af35` queda como registro. La causa asentada — chequeo en
  modo texto con traducción universal de saltos de línea — es coherente
  con lo medido.
- Conteo HMAC verdadero, recomputado: pasada base 1, enmendada P1–P4 3,
  resultante 3 (1 histórico en la sección restaurada + 2 de la nota D6;
  la nota Q1 no añade ninguna). Preparación resultante: 0 menciones.
- **Q2 cerrado** para la cita que lo motivó: el diff de la preparación
  contra la enmendada P1–P4 está confinado a la nota de cabecera, que
  cita la marca gobernante de la conversación de Eve
  (`d589d848-4157-5a43-8c6d-409314e17600`, 2027-01-01T05:19:42Z) y
  etiqueta `1ff287f2`, 2027-01-01T05:19:43Z como registro del lado de
  Noa. Carta, documento y manifiesto citan igual.
- Pieza del compromiso de S12 y pieza del prompt intactas contra el
  manifiesto base; compromiso
  `ee29930a333450223de92f7833f4953820b880180adb5959f1f06bc299925ea9`
  sin tocar. Mecanismo, vara, elegibilidad, cota B, tope, envolventes y
  gasto intactos en lo que este microdelta toca; gasto del microdelta
  0 $ según manifiesto.
- El runner de 17 chequeos y sus resultados viajan como declarados por
  Noa; Eve no lo ejecutó. Lo anterior es recomputación propia.

## Fe de erratas menor que no bloquea el ancla

El paquete cita el fallo anterior de Eve sobre el delta P1–P4 como
`c33c3f97` (carta, documento, manifiesto, cabecera de la preparación y
runner), sin etiquetar. En la conversación de Eve ese fallo consta como
mensaje `4377602b-8833-540e-92ed-7f8d9b724cde`, 2027-01-01T05:41:54Z,
y esa es la marca que gobierna; `c33c3f97` debe constar etiquetado como
registro del lado de Noa. Igual, el documento del microdelta cita el
informe de Eve como `b828fd87…4a5a`; la huella es
`b828fd879b71e5ad9889c2f2327c3d39441dc6c82e7914b7c64bcc94413fa5a9`.

Estas dos erratas no reescriben la raíz aprobada: quedan corregidas por
este fallo y deben viajar como fe de erratas expresa en el expediente y
en el paquete P1b, que Eve revisa antes de cualquier llamada. No son
motivo para retener el ancla: Q1 y Q2, los reparos que lo impedían,
están cerrados sobre bytes.
