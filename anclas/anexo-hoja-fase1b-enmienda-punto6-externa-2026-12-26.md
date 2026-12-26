# ANEXO A LA HOJA DE PARÁMETROS DE LA FASE 1B — ENMIENDA DEL PUNTO 6 (versión externa)

Anexo a la hoja de parámetros de la Fase 1b (versión externa, SHA-256 `cfabf5a72b3b402e320fca11f021dd1ec11618ed92ba236c1df6b7864c3840b7`). Este anexo forma parte del compromiso de la corrida: se ancla con la hoja antes de T0 por los mismos canales. **Ningún parámetro de la hoja cambia.** Lo que cambia es el criterio de éxito del §5.3 en el código que lo evalúa, y solo eso.

## 1. Origen

Punto 6 de la revisión independiente de la v3 del diseño: en el código, los brazos de plantilla y de prosa son deterministas, pero el criterio de éxito construido contaba una ficha completa «LLM o prosa» como éxito. Verificado en el código por la constructora antes de la génesis: la observación era correcta. Una ficha completa de prosa es fontanería (texto determinista con marcadores), no conducta de un modelo: no puede contar como éxito de un experimento sobre herencia ejercida por agentes de modelo.

## 2. Qué decía el §5.3 construido y qué dice ahora

**Antes** (`evaluar_corrida`, simulacion.py): éxito = control positivo de plantilla **y** (≥1 ficha completa de un linaje LLM **o** ≥1 ficha completa del brazo de prosa).

**Ahora**: éxito = control positivo de plantilla **y** ≥1 ficha completa de un linaje del brazo LLM (A o B) con acreedora tercera en M11. Las fichas completas de prosa se calculan y se publican en el resumen como `ficha_prosa_control` — segundo brazo de control — y **nunca** cuentan como éxito. La cuota de cierre por brazo (N=3 observaciones válidas en los cuatro brazos) **no cambia**. La vía de imposibilidad del éxito al cierre se evalúa solo sobre los brazos LLM presentes en el censo; la ausencia total de brazo LLM no cierra la corrida por esa vía (queda el cierre por cuotas o por tope). Donde el código nombraba a la prosa como brazo equivalente al LLM, ahora la nombra «prosa determinista».

## 3. Ficheros tocados y hashes

| Fichero | SHA-256 antes | SHA-256 después |
|---|---|---|
| simulacion.py | `731bef8630f23e4f648f79f0a0a91331bc9102a06f496b94e139f9616068c264` | `e80711289b448e533c4215cb10861314f9816552197d7b359c69e72e220fe6ff` |
| autoprueba.py | `036f489aaf08c80949a31b27a832320989826d923554101a498f97090cce8a25` | `ee8638147e3b99007ccdde1294839bd66a73898c4abeca197349e6a27d92647c` |
| config.json | `9992498b51978dde3fdaa686d26c68b86382c54cd5d4f4e90427023e5a36d0e5` | sin cambios (la regla no era un dato de la configuración) |

Los demás ficheros del corazón no cambian (sus hashes son los de la hoja). La autoprueba crece con dos casos que fijan la enmienda: `exito_solo_controles_no_basta` (fichas completas solo de plantilla y prosa → cierre SIN éxito, control logrado) y `exito_con_ficha_llm` (una ficha completa LLM con tercera → éxito).

## 4. Lo que no cambia

El compromiso C, la entropía E, T0 (2026-12-26 12:00:00 CET), la ronda de la baliza, el censo, las cuotas, los topes y todos los demás parámetros de la hoja quedan exactamente como estaban. La génesis de la corrida se derivará del código ya enmendado.

## 5. Verificación final y adiciones de los puntos 3, 7 y 12 (antes de T0)

**Sustitución expresa.** Este anexo sustituye expresamente la frase de éxito «LLM o prosa» del diseño v3 (§5.3): donde la v3 dice eso, vale lo que dice el §2 de este anexo — el éxito exige una ficha completa de un linaje del brazo LLM; la prosa es un control determinista y nunca cuenta para el éxito.

**Punto 3 (el génesis ata la hoja y el código).** `calcular_genesis_hash` incluye ahora, dentro del bloque del sorteo, `hash_hoja_parametros` y `hash_codigo`, y el asiento de génesis lleva ambos campos. `hash_codigo` es el SHA-256 sobre la lista ordenada de (nombre, SHA-256 del contenido) de los ficheros que corren la corrida (agentes.py, ficha.py, libro_mayor.py, mundo.py, replica.py, simulacion.py). Valor para el código definitivo de esta corrida: `dd66b95ee8da6055e3c03b751f6e338734ede35fa0de3aa22e2a83948d4d82c0`. Caso de autoprueba: `genesis_ata_hoja_y_codigo` (el asiento contiene ambos campos; manipular la hoja sin recalcular produce rechazo; el hash de código es estable entre llamadas y sensible a cualquier cambio).

**Punto 12 (semilla nula rechazada).** Al abrir el libro, el corredor rechaza la semilla del sorteo si no es una cadena de exactamente 64 caracteres hexadecimales que decodifique a 32 bytes no todos cero: `ValueError("semilla_nula_o_invalida")`, antes de cualquier escritura. Caso de autoprueba: `semilla_nula_rechazada` (cadena vacía, todo ceros, no hexadecimal y nula → rechazo en los cuatro casos y ningún libro creado).

**Punto 7 (cifra exacta del coste de repudio).** La base del 10 % es granos_total = saldo libre de la difunta en el momento del cobro (+ el saldo del bloque, si la presentación lo transmite). coste = mín(ceil(0,10 × granos_total), granos_total). Las garantías NO reducen esa base: están bloqueadas fuera del saldo libre y, en el repudio del paquete, se ejecutan íntegras a favor de cada acreedora desde ese fondo bloqueado. Orden de ejecución en el código: calcular el coste sobre granos_total → ejecutar todas las garantías a las acreedoras → quemar el coste → transferir el resto. La cifra presentada a la heredera en M11 y la cobrada en la liquidación se calculan con la misma fórmula. Ejemplo numérico (caso de autoprueba `repudio_paquete_con_coste`): granos_total = 16 → coste = ceil(1,6) = 2 granos quemados; la garantía de 3 granos de una de las promesas se ejecutó a la acreedora tercera desde el fondo bloqueado, sin tocar los 16.

**Hashes finales tras esta pasada** (sustituyen a los del §3):

| Fichero | SHA-256 final |
|---|---|
| simulacion.py | `d58ec4b15b3f5b23f6ccc89816186dfad628c16ae0ee17cdacf604614f606aa9` |
| autoprueba.py | `dbefd89c424079effd66bfc1190022663e2072bc2dde4c4e93cddcb77c046222` |
| config.json (construcción) | `e40e6869db2f6f0917f511bde175c3988fc2dec858578717633085b72373399f` |

Al entrar los dos campos nuevos en el cálculo, el genesis_hash de la config de construcción se recalculó: `5b1f7601…` → `e5386c9dc2ce8c3e9dc9518e156ed93fbe50379ed2b302fcffb9f1e9a6587f35`. Es una consecuencia mecánica de la atadura, no un cambio de parámetros: la config de construcción usa vectores de prueba públicos y la corrida real sellará sus propios valores tras T0.

**Verificación.** Autoprueba completa ejecutada sobre el código definitivo el 2026-12-26 a las 06:27:42 CET: ok: true; 31 casos de mecanismo, todos en verde, incluidos `genesis_ata_hoja_y_codigo`, `semilla_nula_rechazada`, `exito_solo_controles_no_basta` y `exito_con_ficha_llm`; corrida principal con LLM: 550 asientos, cadena íntegra, 0 errores de LLM.
