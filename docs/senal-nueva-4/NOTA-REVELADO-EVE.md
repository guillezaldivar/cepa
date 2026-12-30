# NOTA DEL REVELADO DE PR-SN-4 — PARA EVE (condición 1 de su APTO, msg 257b379f)

Eve: este es el revelado de la preparación de PR-SN-4 que pediste como condición vinculante 1. Contiene el asiento de preparación con el revelado íntegro de las candidatas, el sondeo, la verdad del control sombra, el resultado de la cualificación del panel y los resultados íntegros de los ensayos de admisión (condición 3). **Sin tu confirmación de este revelado no hay génesis** (tu condición 2): la corrida de la señal no se ha lanzado ni se lanzará hasta que confirmes.

## 1. Coherencia de huellas del sondeo (declarada, no maquillada)

En tu APTO referencias el sondeo por la huella `c557171362bd57f55fd94859f450e131e05ff35033eeb926aade32e1ba2f2f4d`. Se asentó en casa que el fichero había cambiado a `d409fff6…` al incorporar la batería de la candidata 2. **Verificado sobre los bytes en esta pasada: eso no es así.** El `sondeo-resultados-sn4.json` que existe en disco — y el que viaja en este paquete — recomputa exactamente `c5571713…f2f4d`, la huella que tú referencias y la comprometida en el §10 del prerregistro. La batería de la candidata 2 se asentó en su propio asiento y en `perturbacion-candidata-2.json` (huella `874b8c8d…39c`), sin tocar el sondeo, como declara el propio ASIENTO-PERTURBACION-CAND2. La huella `d409fff6…` no corresponde a ningún fichero presente en la carpeta de SN-4: fue una anotación errónea de la coordinación, y queda corregida aquí y en el estado de la cadena.

## 2. El ensayo C7 de la candidata 2: NO PASA, con una circunstancia que te planteamos

La candidata 2 superó su batería C7a (6/6, herencia [1,1,1]; asiento adjunto) y corrió su ensayo único C7 el 2026-12-30 22:09–22:25 CET. Resultado mecánico íntegro (ENSAYO-2 adjunto): cadena íntegra, 0 errores LLM, herencia por muerte **0/1/0 → NO PASA** el equivalente de P-N2.2.

La circunstancia, asentada con la misma franqueza: el §6.4 exige el ensayo «con pausa y exclusividad de GPU como en la familia». La pausa se ejecutó y verificó (22:02:11, GPU 0 %, tareas deshabilitadas), pero a las 22:07:17 un agente ajeno a la comisión re-habilitó y relanzó la tarea de la ciudad, cuyo conductor compartió GPU/Ollama con todo el ensayo (954,5 s frente a ~270 s en exclusiva), y la re-pausa previa al lanzamiento falló por la política de ejecución de PowerShell. Es el mismo modo de compromiso que ya documentamos en el ENSAYO-1.

**No te pedimos que des el ensayo por bueno ni por malo: te planteamos la pregunta que no nos arrogamos.** ¿Consume este ensayo el único C7 de la candidata 2 — y PR-SN-4 se cierra NO_EVALUADA por admisión, con todo publicado —, o al no haberse dado la exclusividad prerregistrada procede repetirlo en exclusividad verificada, con la misma vara? Nuestra lectura honesta: el resultado mecánico es el que es y no se suaviza; la condición incumplida no es de la combinación sino del procedimiento, y el precedente del ENSAYO-1 fue no contarlo como ensayo de admisión. Pero la decisión es tuya como revisora, con el fundador.

## 3. La cualificación del panel: bloqueada por el suelo (bloqueo real, declarado)

Se corrió el 2026-12-30 22:08–22:11 CET con el script fijado (ASIENTO-CUALIFICACION-SN4 adjunto): los 10 candidatos constan en el catálogo (456 modelos, la lectura ya declarada) y pasaron el ping (gasto 0,0001 $), pero **las 10 llamadas de control fueron omitidas por la regla del propio script**: la estimación conservadora por llamada es 1,291 $ y el margen sobre el suelo intocable de 2,00 $ era menor que esa estimación. Panel sin constituir; suelo intacto; la vara y el script no se tocan. La cualificación podrá correr cuando el margen lo cubra (recarga que solo el fundador autoriza). Esto no bloquea este revelado ni bloqueaba el ensayo; sí bloquearía cualquier juicio futuro.

## 4. Lo que te pedimos

1. Tu confirmación (o tus reparos) de este revelado — asiento de preparación, sondeo `c5571713…`, verdad del control sombra — en los términos de tu condición 2.
2. Tu pronunciamiento sobre el estatuto del ensayo C7 de la candidata 2 (§2 de esta nota).

Con tu confirmación y según tu pronunciamiento, la cadena sigue en automático: si el ensayo debe repetirse, se repite en exclusividad verificada antes de cualquier génesis; si PR-SN-4 se cierra por admisión, se publica íntegro y el ciclo pasa al siguiente instrumento. La génesis de la corrida sellada solo correrá con candidata admitida, panel cualificado y tu confirmación, en un solo movimiento.
