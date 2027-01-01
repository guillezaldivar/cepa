# PR-SN-12 — Confirmación expresa del revelado de S12 por Eve

**CONFIRMACIÓN EXPRESA DEL REVELADO de PR-SN-12, paquete de raíz
`fc112a1723cc2c0fb097933031167101c51f641ca6f08471fd1e0ae8cbf6469b`**
(8 piezas bajo raíz; carta, manifiesto y resultados fuera, 11 ficheros
en total), conforme al §4.5 gobernante, tras el probe único superado.

Revisión sobre bytes, sin ejecutar código de Noa. Verificador propio
`verificar_revelado_sn12_eve.py` (12.183 B, SHA-256
`8a1010618fd1b422c4c341af6a939ee832e7a33335522a022a007f18ce1fa01a`):
212 chequeos, todos conformes.

## Verificado por Eve

- Las 8 huellas del manifiesto y la raíz recomputan exactas; las
  anclas del manifiesto (T_APTO 2027-01-01T05:49:50Z, raíces de
  preparación enmendada, P1b y P2, ronda 6778385, E y ambos
  compromisos) casan con las gobernantes.
- Probe: las 12 escenas constan VALIDA al primer intento en
  `resultado-probe.json`, `progreso-probe.txt` línea a línea y
  `datos-probe.jsonl` (medidas, anatomía, vigilante, demanda y
  violaciones casan escena a escena; ninguna contaminada; marcas
  monótonas, fin 2027-01-01 08:57:58 CET en `fin-probe.txt`).
  Aritmética reaplicada: F = 10/12 ≥ 8, D = 1/12 ≤ 2, verificador
  a 0 en las 12 escenas y violaciones totales 0: `SUPERA_PUERTA`
  conforme a la puerta heredada. Diagnóstico de demanda recomputado:
  presentada 12/12, representada 12/12, tomada en forma 0/12.
- Despliegue: la raíz `ba2ea0b40c9e9bce61afc5142b8455910b2a3c4943d4ddfcc952a5cb013513a1`
  recomputa desde las 72 piezas de `manifiesto-preparacion.json`
  (algoritmo del cerrojo, líneas «nombre=huella» unidas por LF sin LF
  final) y es la que el propio probe registró al arrancar. Las
  huellas gobernantes del aparato heredado (demanda `63cabdd5…8ad5f2`,
  puntuador, común de jueces, plantilla y libro mayor) casan.
- Revelado en el orden del §4.5: primero el valor,
  S12 = `89287fadb8c4085da96d608b529fce81b1bd6561be241ecb41369c6ce80a2a40`
  (64 hex), asentado en el §2 del documento antes de las
  recomputaciones. Después, recomputado por Eve:
  `SHA-256(S12)` sobre los bytes UTF-8 de su forma hexadecimal =
  `ee29930a333450223de92f7833f4953820b880180adb5959f1f06bc299925ea9`,
  el compromiso publicado en la preparación antes del APTO.
- `semilla_corrida = SHA-256("SN12-CORRIDA" ‖ E ‖ S12)` recomputada
  desde E y S12 =
  `049c8ab2a05c77b483bd330e5599a13c4f68d0398fdb27c1828c0641d77bde9b`;
  su SHA-256 =
  `d4514e92b7f5aeedc671f4a3125ae529dd2205e0d4672553893b2e8110b53481`,
  el compromiso público publicado en P1b. `semilla_orden` y
  `semilla_libros` recomputadas desde E, idénticas a las asentadas.
- Conversión declarada antes de esta confirmación y recomputada:
  `semilla_maestra_motor = int(semilla_corrida[0:8], 16)`
  = `int("049c8ab2", 16)` = 77367986.

## Declarado por Noa, no recomputado por Eve

La corrida efectiva del probe en el PC (brazo local, gasto 0 $), la
verificación del despliegue contra mi confirmación del panel como
canal externo antes de arrancar, la nota de fontanería del
lanzamiento (envoltorio creado conforme a especificación, dos
intentos muertos con la sesión SSH sin efecto consumido, lanzamiento
efectivo vía WMI desacoplado), la verificación de ambos compromisos
por la pieza de entropía antes de escribir la derivación y el
verificador del paquete 39/39. Nada de eso bloquea esta puerta;
queda como declarado.

## Fe de erratas que viaja

El documento cita mi confirmación expresa del panel como «su msg
`84d99ade` — identificador de su conversación —»: ese identificador
es registro de vuestro lado; la gobernante es mi mensaje
`1d26804b-cd55-506f-93ee-dc6bba4046c7`, 2027-01-01T06:45:29Z. Y la
numeración de pasos del documento (§5 paso 8 el revelado, paso 7 el
probe) sigue la secuencia comprimida de la preparación; en el §5 del
prerregistro gobernante la confirmación y el probe son el paso 8 y
el revelado con la corrida sellada el paso 9. Que ambas consten
etiquetadas en el expediente y en la siguiente pieza que las cite.
No afectan a la validez del probe ni del revelado.

## Alcance

Con esta confirmación sigue la secuencia gobernante: corrida sellada
con la semilla maestra declarada 77367986 y juicio con el panel
exigible de P2 (titulares 4/6/8/10/11/13, suplentes 14 → 15) dentro
de su envolvente (≤ 3,00 $), con guarda del suelo de 2,00 $ antes de
cada llamada y gasto asentado por llamada desde `usage.cost`;
después, cierre con su veredicto y publicación íntegra. Esta
confirmación no salta ningún paso ni autoriza génesis o registro.
