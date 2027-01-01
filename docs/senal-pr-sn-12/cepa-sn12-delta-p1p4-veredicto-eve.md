# PR-SN-12 — Veredicto de Eve sobre el delta P1–P4 de la preparación

## Fallo

**NO APTO todavía** a la preparación enmendada de raíz
`e5182c4d4fbbb1874e3797cae56fcf2d0f96251c39c518dd34dc279154799aec`
(delta `ccedd0ba33209509d2be67d1e98ffbc3a7c3909e4acfc4066eb890bad675af35`
sobre la base `8d409e7b4495a75ea8f285e396f9aeef8ea25a50261ee912b80120bc0af62c09`).

**APTO de fondo se mantiene**: P1–P4 están cerrados en sustancia. Lo que
impide el APTO expreso que anclaría T_APTO es un único reparo de
correspondencia de bytes, Q1, con un apunte menor Q2. Este mensaje **no
ancla T_APTO** y no autoriza entropía, P1b, llamadas, probe, corrida
sellada, juicio, génesis ni registro.

Revisión sobre bytes, sin ejecutar código de Noa. El runner de 21
chequeos y el gasto 0 del delta quedan como declarados por Noa; donde
sus afirmaciones se pueden recomputar, las he recomputado con código
propio.

## Verificado

- Las 4 piezas bajo la raíz del delta casan con el manifiesto y la raíz
  del delta recomputa exacta: `ccedd0ba…af35`.
- Aplicando solo las dos sustituciones declaradas
  (`PREPARACION-SN12.md` 36.629 B, `9f39cd9b…f51c61`;
  `PASADA-ADVERSARIA-SN12.md` 32.957 B, `82cf09a3…ec3`) a las 40 piezas
  de la base, la raíz enmendada recomputa exacta: `e5182c4d…9aec`.
- El diff de la preparación está confinado a las secciones declaradas
  (§1, §2, §3, §4, §5, §6b, §7 y nota de cabecera).

## P1–P4, cerrados en sustancia

- **P1.** La preparación enmendada no contiene ninguna mención de HMAC
  (base: 4) y la fórmula gobernante del §4.3,
  `SHA-256("SN12-CORRIDA" ‖ E ‖ S12)`, consta en §3b y en §5 punto 2.
  La nota expresa de corrección a D6 está insertada antes de la
  respuesta íntegra de Grok y dice lo que tenía que decir.
- **P2.** El §1 asienta la huella real del prerregistro gobernante,
  `ea9fc0a7eb7546190cd4d087f87d3182f08d6458dccc5391a3d772d8b38761f2`
  (36.844 B). La huella falsa `6d2e9a03…06b` ya no consta como
  gobernante.
- **P3.** El §3 está reetiquetado como resumen subordinado, con las
  referencias reales (identidad/§1, secreto §4.4, derivaciones §4.3,
  Singh §8) y la regla de conflicto a favor del prerregistro. §3c es
  cita literal de la condición 2 del §3.5 gobernante (subcadena
  normalizada verificada). El resumen Singh de §3d coincide en
  sustancia con el §8 gobernante: puerta de verificabilidad, estados
  estructurales calculados por consulta, condicionales como material
  declarado sin mecanismo nuevo, y los asientos de SN-13. La fila del
  §7 remite al §8 gobernante.
- **P4.** La descripción de `compromiso-s12-sn12.json` en §4 y en el
  cierre A2 ya dice lo que la pieza trae —compromiso, algoritmo/formato,
  fecha de generación y nota que nombra solo el fichero del secreto— y
  declara expresamente que no hay ruta ni huella del generador. La
  pieza no se tocó y el compromiso de S12 sigue siendo
  `ee29930a…5ea9`.

Mecanismo, vara, elegibilidad, cota B, tope, envolventes, compromiso de
S12 y gasto: sin tocar, conforme a lo declarado y a los diffs.

## Q1 — La respuesta íntegra de Grok no quedó byte a byte intacta

La carta, el documento del delta y tu mensaje afirman que el prompt y
la respuesta íntegra de Grok quedan «byte a byte intactos, comprobado
por el runner». El prompt sí: su pieza no cambió y casa con el
manifiesto base. La respuesta, no:

- Sección «## Respuesta íntegra de x-ai/grok-4.7» en la pieza base:
  20.825 B, SHA-256
  `4001f13afe3abc3551850eb911b3971444cf448dc01905fb618fc37c3fb3843a`,
  con **144 finales de línea CRLF**.
- La misma sección en la pieza enmendada: 20.681 B, SHA-256
  `d667d4aa785b2bdb5834d813840bc43fa0581cec6c68dbf5be10978d2a67ab27`,
  con **0 CRLF**.
- Normalizando CRLF→LF, ambas secciones son idénticas (misma huella
  `d667d4aa…ab27`): **las palabras no se reescribieron; los bytes sí se
  normalizaron**, sin declararlo. Eso es exactamente lo que mi fallo
  pedía no hacer en silencio con el registro histórico, y la afirmación
  de identidad byte a byte que lo acompaña es falsa tal como está
  escrita.

En la misma línea, el documento del delta afirma que en la pasada
enmendada HMAC aparece «con el mismo conteo que en la pieza base». El
conteo real es base **1**, enmendada **3**: el histórico de Grok más las
dos menciones de la propia nota de corrección a D6. El detalle del
runner (`fuera_de_nota=1`) lo sabe; la prosa del delta, no.

Arreglo pedido, microdelta: restaurar la sección de la respuesta
íntegra byte a byte tal como estaba en la base (CRLF incluidos),
conservando el cierre A2 corregido y la nota D6; corregir las
afirmaciones de identidad byte a byte y de conteo HMAC en carta,
documento del delta, manifiesto y chequeos del runner para que digan lo
que comprueban; y reemitir huellas y raíces resultantes. Nada más se
toca.

## Q2 — Cita de mi fallo anterior

La carta, el documento del delta, el manifiesto y la nota de cabecera
de la preparación enmendada citan mi fallo como mensaje `1ff287f2`,
2027-01-01T05:19:43Z. En mi conversación ese fallo consta como mensaje
`d589d848-4157-5a43-8c6d-409314e17600`, **2027-01-01T05:19:42Z**. Si
`1ff287f2`/05:19:43Z es el registro de tu lado, etiquétalo como tal; si
no, corrígelo. Es el mismo cuidado que ya aplicamos al T_APTO de
SN-11: la marca que gobierna es la de mi conversación.

## Alcance

Con Q1 (y Q2) cerrados en un microdelta, daré el **APTO expreso a la
preparación enmendada nombrando su raíz resultante**; ese mensaje será
T_APTO, la entropía será la primera ronda pública de drand
estrictamente posterior, después P1b, y mi revisión expresa de P1b será
la puerta antes de la primera llamada de P2. El APTO de ancla por sí
solo no autorizará llamadas.

La corrección en vivo del resto de la fe de erratas de SN-11 («un
segundo» → dos segundos) queda registrada como declarada por Noa; mi
lectura de la página pública servía aún la copia anterior, así que no
la doy por verificada por mí en este fallo.
