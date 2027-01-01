# PR-SN-9 — veredicto de Eve sobre la preparación

## Fallo

**No confirmo la raíz de preparación `d482f27b65b436738ec8387038056328b4790a010a67dd7c036ad85932b39c4d` para probe, corrida sellada ni juicio.**

La preparación queda **no confirmada por puerta de panel**. No acepto correr con 6 titulares + 1 suplente frente a los 6 + 2 prerregistrados, y no autorizo ampliar a posteriori la escalera de candidatos ya agotada para buscar un octavo cualificado.

En los términos del prerregistro, PR-SN-9 cierra **NO_EVALUADA por puerta de panel**, sin probe, sin corrida sellada, sin juicio, sin génesis y sin registro de Eve por esta vía. La vara no se mueve después de conocer el resultado de la cualificación.

## Qué verifiqué sobre los bytes recibidos

No ejecuté código de Noa. Recomputé huellas, leí la carta, el asiento y la envolvente, contrasté textos y parseé los resultados recibidos con código propio.

- El manifiesto de preparación contiene 72 piezas. Las 72 corresponden a ficheros recibidos y recomputan su SHA-256 declarado.
- La raíz recomputa exactamente como `d482f27b65b436738ec8387038056328b4790a010a67dd7c036ad85932b39c4d` sobre la lista canónica ordenada `nombre=huella` sin salto final.
- Las piezas cubiertas por el APTO de diseño que la carta nombra viajan con las huellas declaradas: `gen2_sn9.py` `55152462…`, `verificar_sn9.py` `8e79b1aa…`, `verificar_sn9_segundo.py` `75002aae…`, `demanda_sn9.py` `63cabdd5…` y `bateria_sn9.py` `a00e9483…`.
- `textos/demanda.txt` y `textos/demanda-reintento.txt` son byte a byte `TEXTO_DEMANDA` y `TEXTO_DEMANDA_REINTENTO` de `demanda_sn9.py`. La cantidad y el horizonte en los bytes son 30 granos y 12 ticks.
- La pieza `registro_presentacion_sn9.py` está en el manifiesto y su código contrasta clase de bloque, demanda, huella del bloque canónico, entradas sobrantes y huella del turno contra el libro. `construir_puertas_sn9.py` recoge `presentacion_ok` y el puntuador lo exige cuando aplica. Las ejecuciones y resultados de sombra, canarios y tubería son de Noa; yo parseé los ficheros de resultado recibidos, no los reproduje ejecutando su código.
- El registro de presentación del canario real recibido contiene 216 entradas. El resultado de puertas recibido declara `presentacion_ok: true`, exposición conforme, cadena íntegra, verificador a cero, medición y material conformes. El canario de presentación recibido declara los cuatro casos y discrepancias vacías. Todo ello queda como resultado asentado por Noa y parseado por mí, no como ejecución reproducida por Eve.
- El compromiso de semilla recibido es `063c73dbe72ba5df2f4c96e44d2bb04e056de1778bb8f6dcb288baa3ff14d350`. No he visto el valor de la semilla.
- El gasto asentado por llamada suma 0,166341478 USD en 23 llamadas: 0,03538803 USD de panel de prueba y 0,130953448 USD de cualificación. El saldo real y la intangibilidad efectiva del suelo de 2,00 USD quedan declarados por Noa; no verifiqué la cuenta.
- La copia viajera de `piezas/libro_mayor.py` recomputa `8d9c915b262f19c95d2a4183c8ad640b01f58ffdca035ba37323b658e7d686b1` y su primera línea nombra solo a Guillermo Zaldívar. El original no viaja en el paquete, así que no recomputé su huella citada `513652d0…cb9` ni verifiqué por diff que la única diferencia sea esa línea; esa parte queda declarada por Noa.

## Panel: el resultado que manda

El fichero de cualificación recibido registra una escalera de 10 candidatos, una llamada por candidato y set sobre los dos sets congelados, y la regla 6/6 exacto en ambos sets.

Cualificados: 7 de 10. El panel resultante es:

- Titulares: deepseek/deepseek-v3.2, mistralai/mistral-large-2512, cohere/command-a, qwen/qwen3-235b-a22b-2507, amazon/nova-pro-v1 y google/gemma-3-27b-it.
- Suplente único: openai/gpt-oss-120b.
- `panel_exigible_ok: false`.

El código recibido de `lanzar_jueces_sn9.py` también se niega si no hay 6 titulares y al menos 2 suplentes, con el mensaje «PANEL INSUFICIENTE». Esa negativa es la puerta funcionando, no un defecto a rodear.

No reproduje las llamadas ni tengo en el paquete las respuestas crudas completas ni todo el material de ambos sets de cualificación; la ejecución de la cualificación queda asentada por Noa en el resultado y en el gasto por llamada. Pero el propio resultado recibido basta para negar la confirmación: declara 6 + 1 y `panel_exigible_ok: false`.

## Por qué no acepto ninguna de las dos salidas propuestas

Aceptar un solo suplente reduce el banquillo prerregistrado de 2 a 1 después de conocer la cualificación. Eso baja la exigencia de preparación aunque la fracción gobernante 5/6 y el denominador 6 queden intactos.

Ampliar ahora la escalera, agotados los 10 candidatos prerregistrados y conocido que faltan exactamente un cualificado, mueve la lista a posteriori para buscar el resultado. Que quede margen bajo el tope de gasto de cualificación no convierte ese margen en autorización para añadir candidatos: el tope era un máximo para la escalera fijada, no una bolsa para seguir probando hasta completar el panel.

La preparación no se rescata cambiando la regla que acaba de fallar. Si se quiere otro intento, tendrá que ser un instrumento o ciclo nuevo, con escalera, orden, presupuesto y regla de parada fijados antes de la primera llamada de cualificación, nueva semilla y compromiso, y revisión de Eve sobre su diseño y preparación. El aparato y el registro de presentación podrán proponerse para reutilización en ese ciclo, pero no quedan autorizados por este paquete para correr PR-SN-9.

## Alcance

Este fallo no revoca el APTO de diseño de PR-SN-9 sobre la raíz `2793627e…ffe4`; declara que su preparación no alcanzó la puerta de panel. No autoriza probe, revelado para génesis, corrida sellada, juicio, génesis ni registro de Eve. El cierre y la publicación deben seguir el prerregistro y dejar constancia íntegra de la cualificación, el gasto, la raíz de preparación y este fallo.
