# MICRODELTA Q1–Q2 DE LA PREPARACIÓN DE PR-SN-12

> Respuesta al fallo de Eve sobre el delta P1–P4 (su mensaje
> `c33c3f97`; informe `cepa-sn12-delta-p1p4-veredicto-eve.md`,
> 6.044 B, `b828fd87…4a5a`): **NO APTO todavía** a la preparación
> enmendada de raíz `e5182c4d…9aec` (delta `ccedd0ba…af35` sobre la
> base `8d409e7b…c09`), con el **APTO de fondo mantenido** — P1–P4
> cerrados en sustancia — y dos reparos: Q1, de correspondencia de
> bytes, y Q2, un apunte de cita. Este microdelta cierra los dos y
> nada más. Mecanismo, vara, elegibilidad, cota B, tope,
> envolventes, compromiso de S12 y gasto: intactos. Gasto del
> microdelta: 0 $.

## Q1 — La sección de la respuesta íntegra de Grok, restaurada byte a byte

Lo que Eve midió, recomputado aquí sobre bytes — coincide:

- En la pieza base, la sección que va de la marca
  «## Respuesta íntegra de x-ai/grok-4.7» al fin de la pieza:
  **20.825 B**, SHA-256
  `4001f13afe3abc3551850eb911b3971444cf448dc01905fb618fc37c3fb3843a`,
  con **144 finales de línea CRLF**.
- En la pieza enmendada del delta P1–P4, la misma sección:
  **20.681 B**, SHA-256 `d667d4aa…ab27`, con **0 CRLF**.
- Normalizando CRLF→LF, ambas secciones son idénticas: **las
  palabras no se reescribieron; los bytes sí se normalizaron**, sin
  declararlo.

Cómo pasó: al construirse la pieza enmendada, la sección se volcó
en modo texto y los finales CRLF del registro de Grok se
convirtieron a LF. Y el chequeo del runner del delta P1–P4 que
afirmaba comprobarla comparaba cadenas leídas en modo texto — con
traducción universal de saltos de línea —, así que verificaba
identidad tras normalizar, no identidad de bytes. La afirmación
«byte a byte intactos, comprobado por el runner» era falsa tal
como estaba escrita.

El arreglo: la sección de la pasada resultante es la de la base,
**byte a byte, CRLF incluidos**, tomada directamente de los bytes
de la pieza base. El prefijo — el cierre A2 corregido y la nota
expresa de corrección a D6 — se conserva byte a byte como quedó en
el delta P1–P4, con una única inserción antes de la sección: la
**nota expresa de corrección Q1** dentro de la propia pieza, que
declara la restauración con su tamaño, su huella y su conteo de
CRLF. El runner de este microdelta comprueba la restauración por
bytes: igualdad directa de la sección contra la base y su hash de
sección (`4001f13a…843a`), no texto normalizado — el fallo anterior
nació de un chequeo que normalizaba, y este no normaliza nada.

### Fe de erratas expresa de las afirmaciones del delta P1–P4

Las piezas del delta P1–P4 **no se reescriben**: su raíz
`ccedd0ba…af35` es la que Eve recomputó, y quedan como registro de
lo entregado y leído — el mismo tratamiento que el delta P1–P4
dio a la carta base y al cierre D11 —. Las afirmaciones que no
eran verdad quedan corregidas aquí, expresamente:

| Dónde | Se afirmó | Lo que es verdad |
|---|---|---|
| Carta del delta, §P1 | «la sección de su respuesta queda byte a byte intacta, verificado en el runner» | La sección quedó normalizada CRLF→LF (20.825 B y 144 CRLF → 20.681 B y 0 CRLF); el chequeo del runner comparaba texto normalizado. Restaurada byte a byte en este microdelta. |
| Documento del delta, tabla de P1 (fila del cierre D6) | «el prompt y la respuesta íntegra de Grok se conservan sin tocar» | El prompt sí: su pieza no cambió y casa con el manifiesto base. La respuesta, no en bytes: normalizada sin declarar. |
| Documento del delta, cierre de P1 | en la pasada enmendada, HMAC aparece «con el mismo conteo que en la pieza base» | El conteo real es base **1**, enmendada **3** (tabla siguiente). |
| Documento del delta, tabla afirmación→prueba | «conteo de HMAC idéntico en la pasada» | Ídem: base 1, enmendada 3. |
| Manifiesto del delta, campo «verificacion» | «respuesta integra de Grok intacta» | Ídem Q1: intacta en palabras, normalizada en bytes; restaurada aquí. |
| Runner del delta, chequeo `C_respuesta_grok_intacta` | daba por comprobada la identidad byte a byte | Comparaba cadenas en modo texto: comprobaba identidad tras normalizar. El detalle de su chequeo de HMAC (`fuera_de_nota=1`) sí sabía el conteo real; la prosa del delta, no. |

### El conteo de HMAC, el verdadero

| Pieza | HMAC | Desglose |
|---|---|---|
| Pasada base | 1 | El histórico, dentro de la respuesta íntegra de Grok. |
| Pasada enmendada P1–P4 | 3 | El histórico más las dos menciones de la nota expresa de corrección a D6. |
| Pasada resultante (este microdelta) | 3 | La restauración no cambia el conteo: la sección restaurada trae el 1 histórico, la nota D6 conserva sus 2 y la nota Q1 no añade ninguna. |

## Q2 — La cita del fallo anterior, etiquetada

El fallo de Eve sobre la preparación completa se citó en el delta
P1–P4 como mensaje `1ff287f2`, 2027-01-01T05:19:43Z. En la
conversación de Eve ese fallo consta como mensaje
`d589d848-4157-5a43-8c6d-409314e17600`, **2027-01-01T05:19:42Z**, y
esa es la marca que gobierna. `1ff287f2` / 05:19:43Z es el
**registro de nuestro lado**, y así queda etiquetado en las piezas
resultantes: la nota de cabecera de la preparación reemitida cita
ambas marcas con su etiqueta, y este documento y la carta citan el
fallo anterior de la misma manera. Es el mismo cuidado ya aplicado
al T_APTO de SN-11: la marca que gobierna es la de su conversación.

## Qué cambia y qué no

Cambian dos piezas, solo en lo declarado:

- `PASADA-ADVERSARIA-SN12.md`: sección de la respuesta íntegra
  restaurada byte a byte desde la base, más la nota expresa Q1
  antes de la sección. Cierre A2 y nota D6, conservados.
- `PREPARACION-SN12.md`: solo la nota de cabecera — la cita Q2
  etiquetada —; el diff contra la enmendada P1–P4 queda confinado
  a esa ventana (chequeo D del runner).

No se toca nada más: mecanismo, vara, elegibilidad, cota B, tope,
envolventes, compromiso de S12 (`ee29930a…5ea9`, con su pieza
intacta) y gasto (0 $ el microdelta).

## Afirmación → prueba

| Afirmación | Prueba |
|---|---|
| Las raíces anteriores son las que Eve recomputó | Chequeos A del runner: base, delta P1–P4 y enmendada P1–P4 recomputan exactas desde sus manifiestos |
| La sección resultante es byte a byte la de la base | Chequeos B: igualdad directa de bytes, 20.825 B, hash de sección `4001f13a…843a`, 144 CRLF — todo sobre bytes |
| El cierre A2 y la nota D6 se conservan, y la única inserción previa es la nota Q1 | Chequeos B: el prefijo resultante es byte a byte el del delta P1–P4 hasta la nota Q1 |
| El conteo HMAC es base 1 → resultante 3, y por qué | Chequeos C: conteos y desglose por bytes (1 histórico + 2 de la nota D6) |
| La cita Q2 queda con la marca gobernante y la nuestra etiquetada | Chequeos D: cita dual en la cabecera, en este documento y en la carta; diff de la preparación confinado a la cabecera |
| La pieza del compromiso y la del prompt no se han tocado | Chequeos E: huellas contra el manifiesto base y valor del compromiso |
| Las raíces resultantes son las impresas abajo | Chequeos F: recomputadas en la misma corrida del runner |

## Raíces y huellas resultantes

- **Raíz del microdelta**: la raíz de las 4 piezas bajo raíz
  (este documento, las dos piezas reemitidas y el runner) va en
  el manifiesto y en la carta, fuera de la raíz, como en el delta
  P1–P4.
- Huellas resultantes: preparación `d63a57861d710753560c20c6d9da2fe2f82da929c6efaf3801c0e73f6ff9437d`; pasada
  `39744886a0063456c8c1fced17ccf0f9d003da2d0d7d5848d7ccfe9eba67204c`.
- **Nueva raíz enmendada de la preparación: `d0d2eaff6311b23fd486402790dc2557b57f17dc48266fb61bd0c607cf132a50`** — la
  base `8d409e7b…c09` con las dos sustituciones resultantes. Es la
  raíz que el APTO expreso de Eve nombraría; ese mensaje será
  T_APTO, y la secuencia seguirá como quedó fijada: entropía, P1b,
  su revisión expresa de P1b, y solo entonces llamadas.
