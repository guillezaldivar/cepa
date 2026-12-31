# GASTO DE LA COMISIÓN DE DISEÑO DE PR-SN-9 (2026-12-31)

**Gasto de OpenRouter de la comisión de diseño: 0,00 $.** Ninguna
llamada: las dos partidas que la requerían — la redacción del
segundo verificador desde el texto y la cualificación del panel
sobre el set ampliado — quedaron **no ejecutadas** por la causa
asentada en el §5 del diseño (el resultado de la herramienta que
recuperó las piezas de referencia de SN-8 no pasó la comprobación
de seguridad del sistema, con instrucción de no actuar sobre su
contenido). Todo lo demás de la comisión de diseño es CPU local
(arnés, batería, barrido, matriz, regresión) y no gasta.

## Comisión de completado de las partidas pendientes (2026-12-31, posterior)

**Una llamada lanzada; ninguna respuesta recibida; ningún coste
devuelto por la API que asentar.** La partida del segundo
verificador se intentó por la vía establecida: llamada a
OpenRouter desde el PC de Guille (guion `verificador2_sn9.py`,
clave localizada en el PC, proceso invisible con pythonw) a
`openai/gpt-6.3-astra` — el modelo que redactó desde el texto los
segundos verificadores de SN-7 y SN-8 — con el prompt íntegro de
`PROMPT-VERIFICADOR2-SN9.md` y tope de salida de 32.000 tokens.
La llamada quedó **colgada sin respuesta**: el proceso vivió más
de 40 minutos sin CPU apreciable y sin escribir ni la respuesta
ni el resumen interno (el guion solo escribe al final: defecto
declarado de esta ejecución, que deja el intento sin saldos
asentados), y terminó sin producir ninguno de los dos ficheros.
Sin respuesta no hay `usage.cost`: **no consta gasto devuelto
por la API en esta comisión**; si OpenRouter hubiera liquidado
algo en servidor sin entregar respuesta, no es verificable desde
aquí y no se asienta como cifra. La partida no se reintentó en
esta comisión: ante una llamada que no sale limpia, la orden es
asentar la causa medida y parar esa partida, sin improvisar vías
nuevas. La cualificación del panel no llegó a lanzarse: sus
insumos concretos no están en esta carpeta (ver el §5 del
diseño), así que no hubo llamada suya.

El suelo protegido de 2,00 $ queda intacto por cualquier cifra
devuelta: ninguna respuesta devolvió coste en esta comisión y no
se hizo ninguna recarga.

Contexto (no es gasto de estas comisiones): la consulta frontera
de apertura del ciclo SN-9, cerrada y verificada antes, gastó
3,141140 $ asentados por llamada en
`consulta-frontera/GASTO-CONSULTA-SN9.md`.

## Comisión de reintento único del segundo verificador (2026-12-31, posterior)

**Una llamada lanzada; una respuesta recibida; coste devuelto
por la API: 0,414334 $.** Por encargo del chat principal se
reintentó UNA vez la llamada del segundo verificador, por la
misma vía y con el mismo modelo (`openai/gpt-6.3-astra`, prompt
íntegro de `PROMPT-VERIFICADOR2-SN9.md`, huella
`a26b28f4282f7f34dbc4105d35f0f5bfe36c6819b6fc2dfb8a03c85d26a18226`,
tope de salida 32.000 tokens), con el guion corregido
`verificador2_sn9_reintento.py`, que escribe de forma incremental
(marca de lanzamiento con hora antes de llamar, latido cada
120 s a un fichero de estado, respuesta en streaming anexada en
cuanto llega): el cuelgue de la comisión de completado no podía
volver a dejar el intento sin rastro. Asientos de la llamada:
marca de lanzamiento 2026-12-31 23:02:50 +01:00; llamada
23:04:22–23:05:47 +01:00; `finish_reason` = `stop`, sin
continuaciones; 28.646 caracteres de respuesta; **`usage.cost`
= 0,414334 $**, que es la cifra que se asienta. La guarda formal
del suelo se comprobó antes de la llamada (estimación
conservadora 2,1074 $) y el suelo protegido de 2,00 $ queda
intacto. El resumen interno de la llamada, con los saldos, queda
en el PC y no viaja en ningún paquete. Dos lanzamientos
desacoplados del guion (22:59) murieron sin proceso vivo ni
fichero alguno — sin llamada, sin coste, sin actividad de red
verificable —; la llamada efectiva fue única y es la aquí
asentada, lanzada en sesión SSH en primer plano mantenida
abierta hasta su cierre. La respuesta cruda se conserva en la
carpeta de la corrida (`respuesta-verificador2-sn9-reintento-CRUDA.md`,
SHA-256 `70c9538fde5639502c0c88b49e0418b3a626c8c10b4fa96964e28ca44016ae68`)
y el código extraído de su único bloque es
`verificar_sn9_segundo.py`. No hay tercer intento: la partida
queda ejecutada con este.

## Comisión del delta de cierre (2026-12-31, posterior)

**Gasto de OpenRouter de esta comisión: 0,00 $.** Ninguna
llamada: el delta de cierre de los reparos R1–R5 del veredicto
de Eve (texto canónico de emisión corregido; alcance de M09
corregido en prerregistro §1 y diseño §8; registro auditable de
presentación efectiva fijado como requisito normativo de la
preparación; definición de la atribución «con desviación» con
sus negativos de batería; disposición de nombre) es redacción
y CPU local (fontanería entera re-corrida: batería 42/42, todo
a cero como antes, arnés byte a byte idéntico). El suelo
protegido de 2,00 $ queda intacto y no se hizo ninguna recarga.
