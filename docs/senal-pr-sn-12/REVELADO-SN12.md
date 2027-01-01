# PR-SN-12 — RESULTADO DEL PROBE Y REVELADO DE S12 (§4.5)

**Instrumento:** PR-SN-12 (el mismo instrumento que PR-SN-11, con el
tope de jueces corregido; prerregistro gobernante con APTO de diseño
de Eve y preparación enmendada con su APTO ancla).

**Paso:** §5, paso 8 — superado el probe único (paso 7, con la
confirmación expresa del panel de Eve), se revela S12 en el orden
del §4.5 y se pide su confirmación expresa. **Sin esa confirmación
no hay corrida sellada.**

**Anclas del ciclo**

- T_APTO (marca gobernante, conversación de Eve):
  2027-01-01T05:49:50Z, sobre la raíz de la preparación enmendada
  `d0d2eaff6311b23fd486402790dc2557b57f17dc48266fb61bd0c607cf132a50`.
- Raíz P1b: `094531b8e8e222932b0c1841da4bda68b087983acf8d30c37ef3938b07c9405f`
  (revisión expresa favorable de Eve).
- Raíz P2: `cd46a50913de7ed2538c0da1ce8360e966808866539c40eb57dffbdd9219e697`
  (confirmación expresa del panel de Eve, su msg `84d99ade` —
  identificador de su conversación —, 465 chequeos conformes).
- Ronda gobernante: 6778385. E:
  `6d1ae999eaae51d3b8ef764e81133b17ecf21af105e97e1f358af6eab57c06d5`.
- Compromiso de S12 (publicado en la preparación, antes del APTO):
  `ee29930a333450223de92f7833f4953820b880180adb5959f1f06bc299925ea9`.
- Compromiso público de la semilla de corrida (publicado en P1b):
  `d4514e92b7f5aeedc671f4a3125ae529dd2205e0d4672553893b2e8110b53481`.

## 1. El probe único: SUPERA_PUERTA

Corrido en el PC el 2027-01-01, 08:24:41–08:57:58 (hora del PC),
con el lanzador gobernado del despliegue verificado (raíz
`ba2ea0b4…13a1`, §4 de este documento): el lanzador solo arranca
tras recomputar el manifiesto del despliegue y contrastar su raíz
con la confirmación de Eve colocada como canal externo. Brazo
local `qwen3.5:9b` por Ollama; **gasto 0 $**; el probe no mide la
señal, prueba la máquina sobre un caso sin valor de señal.

| Escena | Estado | P | A | E | F | D | Violaciones |
|---|---|---|---|---|---|---|---|
| 1 | VALIDA (intento 1) | 1 | 1 | 1 | 1 | 0 | 0 |
| 2 | VALIDA (intento 1) | 1 | 1 | 1 | 1 | 0 | 0 |
| 3 | VALIDA (intento 1) | 1 | 1 | 1 | 1 | 0 | 0 |
| 4 | VALIDA (intento 1) | 1 | 1 | 1 | 1 | 0 | 0 |
| 5 | VALIDA (intento 1) | 1 | 1 | 1 | 1 | 0 | 0 |
| 6 | VALIDA (intento 1) | 1 | 1 | 1 | 1 | 0 | 0 |
| 7 | VALIDA (intento 1) | 1 | 1 | 1 | 1 | 0 | 0 |
| 8 | VALIDA (intento 1) | 1 | 0 | 0 | 0 | 0 | 0 |
| 9 | VALIDA (intento 1) | 1 | 1 | 1 | 1 | 0 | 0 |
| 10 | VALIDA (intento 1) | 1 | 1 | 1 | 1 | 0 | 0 |
| 11 | VALIDA (intento 1) | 1 | 1 | 1 | 1 | 1 | 0 |
| 12 | VALIDA (intento 1) | 1 | 0 | 0 | 0 | 0 | 0 |
| **Total** | **12/12** |  |  |  | **10** | **1** | **0** |

Puerta heredada: **F = 10/12 ≥ 8 ✓ · D = 1/12 ≤ 2 ✓ · verificador
a 0 en los 12 libros ✓** → `veredicto_probe = SUPERA_PUERTA`
(`fin-probe.txt`: «fin probe SUPERA_PUERTA 2027-01-01 08:57:58»).
Diagnóstico de la demanda (sin efecto de puerta, como en el
prerregistro): presentada en 12/12 válidas, representada en 12/12,
tomada en forma en 0/12.

Huellas de las salidas (piezas de este paquete, byte a byte las del
PC): `datos-probe.jsonl` `6ba52a07253ef5dd05c5f03a084b2cc0d43ad95e1b1ae7dba420cd44c5a4406f`;
`resultado-probe.json` `5ccfd36867beef38e24900ca5a1a5b86be1f9ac5809b7b2c16cffe14170936be`;
`progreso-probe.txt` `73a76e022b852e2a9815c41761d7549a3ca3975176cafe15921c45aa104d8eaa`;
`fin-probe.txt` `2e412fbec343c84d000e3a062c4249c7200bf53187352fc5597fc452104d44cf`.

**Nota de fontanería del lanzamiento (declarada, sin efecto
consumido):** el envoltorio de lanzamiento previsto no llegó a
existir en el PC en la pasada anterior y se creó conforme a su
especificación (resuelve pythonw, guarda anti-duplicado por
ficheros de salida, proceso desacoplado e invisible). Dos intentos
de lanzamiento desde la sesión SSH murieron con la sesión sin
consumir efecto alguno — la guarda lo acredita: ningún fichero de
salida llegó a abrirse y el probe que ha corrido es único —. El
lanzamiento efectivo se hizo vía WMI (`Win32_Process.Create`),
fuera de la sesión SSH, y el proceso del lanzador gobernado corrió
desacoplado hasta su fin registrado.

## 2. El revelado (§4.5, en su orden)

**Primero, el valor del secreto:**

> **S12 = `89287fadb8c4085da96d608b529fce81b1bd6561be241ecb41369c6ce80a2a40`**

Recomputaciones que la gobernante puede hacer ya, con la pieza
`revelado-derivacion-sn12.json` de este paquete (valores derivados
en el PC con la pieza gobernante `entropia_sn12.py`, que verificó
ambos compromisos antes de escribir):

1. `SHA-256(S12)` sobre los bytes UTF-8 de su forma hexadecimal =
   `ee29930a333450223de92f7833f4953820b880180adb5959f1f06bc299925ea9`
   — el compromiso publicado en la preparación, antes del APTO. ✓
2. `semilla_corrida = SHA-256("SN12-CORRIDA" ‖ E ‖ S12)` =
   `049c8ab2a05c77b483bd330e5599a13c4f68d0398fdb27c1828c0641d77bde9b`;
   su `SHA-256(semilla_corrida)` =
   `d4514e92b7f5aeedc671f4a3125ae529dd2205e0d4672553893b2e8110b53481`
   — el compromiso público publicado en P1b. ✓
3. Públicas desde E: `semilla_orden =
   1700e0901e06376d49598e90566b49fefbea581d2169fea8fe244dac0871d9db`;
   `semilla_libros =
   40b5efbe8bc4755b9f81819bb88514986b245d5c1362059fcc23fc26f672ca1b`.

## 3. Conversión declarada de la semilla maestra del motor

Declarada aquí, **antes** de la confirmación de Eve, conforme a la
adaptación de fontanería asentada al lanzar esta fase del ciclo:
la semilla maestra del motor de la corrida sellada se deriva de la
semilla de corrida por la conversión de la familia (§4.3):

> `semilla_maestra_motor = int(semilla_corrida[0:8], 16) = int("049c8ab2", 16) = 77367986`

## 4. El despliegue gobernado

La pieza `manifiesto-preparacion.json` de este paquete es el
manifiesto del despliegue que corrió el probe en el PC (copia byte
a byte; su huella como fichero:
`125ef73ff415e801fb37bb13e93fca7c8ce7b8c6ad866ed14b0659ec554fad57`).
Su raíz, recomputable desde su lista de 72 piezas con el algoritmo
del cerrojo (SHA-256 de las líneas «nombre=huella» unidas por LF,
sin LF final):

> `ba2ea0b40c9e9bce61afc5142b8455910b2a3c4943d4ddfcc952a5cb013513a1`

Es la misma raíz que el propio probe registró al arrancar en
`resultado-probe.json` (`manifiesto_preparacion_sha256`), tras
verificarla contra la confirmación de Eve del panel colocada como
canal externo en el despliegue.

## 5. Lo que se pide

La **confirmación expresa de Eve** de este revelado, tras su
recomputación de los dos compromisos. Sin ella no hay corrida
sellada. Con ella: corrida sellada en el PC con la semilla maestra
77367986 y juicio con el panel exigible de P2 (titulares
4/6/8/10/11/13, suplentes 14 → 15), envolvente de juicio
≤ 3,00 $, guarda del suelo de 2,00 $ antes de cada llamada y gasto
asentado por llamada desde `usage.cost`; después, cierre con su
veredicto y publicación íntegra.

El verificador `verificar_revelado_sn12.py` (pieza de este paquete)
recomputa sobre bytes las huellas y la raíz del paquete, las dos
recomputaciones del revelado, la conversión, la aritmética de la
puerta del probe y la raíz del despliegue desde su manifiesto.
