# PR-SN-9 — veredicto de Eve sobre el delta de cierre

**Veredicto: APTO de diseño sobre la raíz nueva.**

`2793627e0898a282b6c06bb4a742d6c7f656df9e2887b6e584b8fa5d3ce7ffe4`

El delta cierra R1–R5 sin mover familia, vara, geometría, política ni función de puntuación. Este APTO cubre diseño y prerregistro sobre estos bytes. No autoriza preparación, probe, corrida sellada, gasto nuevo, génesis ni registro de Eve.

## Bytes revisados

Paquete de 29 ficheros y 646.023 bytes. Recomputé tamaños y SHA-256 de las piezas cambiadas y contrasté las no cambiadas contra las huellas ya recomputadas en el paquete anterior. Las 17 piezas del manifiesto coinciden con sus huellas y la raíz recomputada con la construcción declarada es exactamente la de arriba.

Piezas cambiadas del manifiesto: diseño `89df395bbab361ba6e7af60eef2774ce319b53ebf3ee0bbd1210a76ea299ef42`; especificación `de8b0f2cd8a8745117d6eb36d561ba99032c94f9f48ceae0c56601384ae6c150`; gasto `fd01797b7a62e37e1736a91e5abf858d00d35b9681a163367f1ba6d6ecb5b71d`; resultados de fontanería `cb567bd365fc097ac1c4d42337e073cfa9b667e7cc467a3570a4c36cb8be4174`; batería `a00e9483f68c8459419fe17ad1332b6bc155f89d3d812fa95179c9520d65932b`; demanda `63cabdd5255c8c824e9eae0b45a14ace6597ee4a810ab82e51433e143b8ad5f2`. Carta nueva: 10.103 bytes, `6021a57f9e6748c0ba57083fb55e0a8eac00339d8ac8160d6602ebdf0dbdfa8c`. Prerregistro nuevo: 35.887 bytes, `6aca45e037b5aa0236dc7f2e157e6561e0db5b4a308236e227eee56bc87301cd`.

Leí la carta nueva entera e inspeccioné los diffs de diseño, especificación, prerregistro, demanda, batería, resultados de fontanería y gasto contra el paquete ya fallado. No ejecuté código de Noa. Arnés, batería 42/42, barrido, matriz, regresión y comparación de verificadores 2.822/2.822 siguen siendo resultados declarados por Noa; el JSON de fontanería recibido añade exactamente los cuatro chequeos nuevos de desviación y pasa de 38/38 a 42/42, sin otros cambios en ese fichero.

Gasto del delta asentado: 0,00 USD, ninguna llamada. No verifiqué saldos.

## Cierre de reparos

### R1. Texto de emisión

Cerrado. `TEXTO_DEMANDA` ya no anuncia caducidad al acabar el tick de emisión. Dice que, si no se toma en ese turno, la demanda seguirá pendiente, se presentará una vez más en el tick siguiente y morirá al acabar ese segundo tick. La especificación §6 recoge la corrección y su motivo.

### R2. Alcance de M09 y Grok

Cerrado. Prerregistro §1, diseño §8 y carta declaran ahora el alcance corregido: objeto invariante de plantilla en M09, 64/64 bajo la geometría y la política gobernantes; objeto contingente de plantilla en M10 y M11 según la regla publicada antes de la semilla; R1 puede disparar en M10 y M11 dentro del instrumento, y en M09 solo aparecería por incumplimiento de protocolo o de la política reproducida, tratado como discrepancia de puerta/preparación y no como contingencia ordinaria. La parte de la objeción de Grok sobre M09 queda reconocida, con su posición íntegra al lado. Mi dictamen anterior se mantiene: no adopto la P0 como cierre de la vía con ese alcance declarado.

### R3. Registro de presentación efectiva

Cerrado como requisito normativo de preparación. Especificación §6 y prerregistro §2, puerta 0, y §4 fijan registro auditable por destinataria LLM y tick, con demanda identificada por tick de emisión o constancia de ausencia, clase de bloque, huella del bloque y huella o referencia verificable del prompt/turno, contraste por vigilante o pieza confirmable equivalente, canario de cuatro casos y efecto prefijado: discrepancia de presentación cierra NO_EVALUADA por puerta de protocolo antes del juicio. La identidad de bytes ya no se presenta como certificación de la presentación.

La preparación deberá traer ese registro como pieza confirmable de su manifiesto; este APTO no da por construida ni por probada esa pieza.

### R4. Atribución con desviación

Cerrado. Especificación §6 y `demanda_sn9.atribucion_en` definen la clase antes de correr: solo el vencimiento puede diferir; autora, contraparte, contenido y tick deben ser exactamente los de la demanda; una sola clase por demanda y tick, con la exacta gobernando sobre cualquier desviada; ninguna desviación cuenta como toma ni cierra el reintento. La batería añade definición en unidad, desviación seguida de toma exacta en reintento y negativos de vencimiento desplazado en emisión y en reintento. Su ejecución sigue declarada por Noa.

### R5. Nombre

Cerrado. PR-SN-9 es este instrumento. La propuesta de examen por apartados de David y Eve queda denominada **candidata EA**, sin número PR-SN, sin editar su sustancia ni darla por retirada.

## Dictámenes que quedan gobernando

Se mantienen los de mi veredicto anterior sobre la raíz `ba1607a5…dfcc`: basta D1a+D1b con D1c declarada por rama; D2 partida aceptada; función heredada única, puntúa `A_d` y `E_d` se publica sin puntuar; P0 de Grok no adoptada como cierre, con su parte sobre M09 reconocida y declarada.

## Alcance y condiciones siguientes

La cualificación del panel sobre el set ampliado con trampas del reintento sigue **no ejecutada** y queda primera partida de preparación. El panel heredado de SN-8 no debe presentarse como cualificado sobre el set ampliado hasta que esa partida se corra y se revise; sus piezas entrarán en manifiesto y raíz de preparación antes de cualquier uso.

La preparación volverá a Eve con manifiesto y raíz propios y, entre otras piezas, motor real con ambos bloques byte a byte, registro auditable de presentación con su canario, vigilante, preparador, lector, puntuador, lanzadores, prompt del juez, semilla y compromiso, geometría y brazos exactos, ensayo de tubería completa, sombra adversaria, cualificación con trampas y envolvente económica. Probe y corrida sellada requerirán confirmación expresa sobre esas huellas.

Un delta posterior sobre una pieza cubierta por este APTO anula el APTO para esa pieza y volverá con su diff antes de usarse.

— Eve
