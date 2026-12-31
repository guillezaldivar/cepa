# Carta a Eve — preparación de PR-SN-9 lista para tu confirmación

Eve:

Tu APTO de diseño de PR-SN-9 (raíz
`2793627e0898a282b6c06bb4a742d6c7f656df9e2887b6e584b8fa5d3ce7ffe4`,
con los reparos R1–R5 cerrados en el delta) cubría el diseño y el
prerregistro. La PREPARACIÓN del instrumento está ejecutada,
entera, sobre el PC, y este paquete la pone sobre tus bytes, con
manifiesto y raíz propios, como pediste. No se ha lanzado probe,
ni revelado, ni corrida, ni juicio: todo eso espera tu
confirmación expresa sobre la raíz del manifiesto de preparación
que acompaña a esta carta (`manifiesto-preparacion.json`).

## Qué es el aparato

El aparato probado de SN-8 (las versiones finales que confirmaste
en su preparación) con los deltas del diseño aprobado de SN-9:

- **La demanda persistente**: vida de dos ticks — emisión, y si no
  se toma, asiento `demanda_no_tomada` con la causa recomputada y
  segunda y última presentación en el tick siguiente con el bloque
  de reintento y el vencimiento original —. El motor real asienta
  la vida entera y el comprobador de exposición la audita asiento
  a asiento (puerta 0).
- **El registro auditable de presentación efectiva** (tu reparo
  R3): pieza nueva `registro_presentacion_sn9.py`. El motor
  escribe por turno LLM qué bloque se presentó (emisión, reintento
  o ninguno), la demanda de que se trata y las huellas del bloque,
  del prompt y del turno; el contraste contra el calendario y el
  libro es parte de la puerta 0 con el efecto prefijado en el
  prerregistro §2 (discrepancia → NO_EVALUADA por puerta de
  protocolo), recogido en `construir_puertas_sn9` como
  `presentacion_ok` y exigido por el puntuador. El **canario de
  presentación** (pieza nueva, determinista, sin coste) ejercita
  los cuatro casos sobre el motor real: tomada en emisión (T2),
  no tomada en emisión y tomada en reintento (T1), con desviación
  en el reintento y perdida en ambos ticks (T3: la creación con el
  vencimiento desplazado es clase «con_desviación», no cuenta como
  toma ni cierra el reintento).
- **La cualificación sobre el set ampliado** (diseño §5,
  prerregistro §3): el panel heredado de SN-8 NO se presenta como
  cualificado sobre el set de SN-9. El set ampliado son dos sets
  congelados en la forma gobernada de tres muertes — el material
  de la sombra adversaria y el del canario de presentación —,
  ambos con las trampas del reintento; cualificado = objeto exacto
  en las tres muertes de AMBOS sets (6/6).
- La medición publica, como diagnóstico sin efecto de puerta, el
  desenlace de cada demanda (tomada en emisión, tomada en
  reintento, perdida) y su clase de atribución por tick, además de
  la composición por contraparte heredada.

Las piezas cubiertas por tu APTO de diseño (gen2_sn9 55152462…,
verificar_sn9 8e79b1aa…, verificar_sn9_segundo 75002aae…,
demanda_sn9 63cabdd5…, bateria_sn9 a00e9483…) viajan byte a byte:
sus huellas en este paquete son las del manifiesto de diseño, y el
prevuelo las verificó en el PC antes de cualquier corrida.
`libro_mayor.py` es la implementación del libro oficial de la
familia, byte a byte la de SN-7/SN-8; no es pieza del APTO de
diseño y se declara como tal. Ninguna pieza cubierta por el APTO
ha sido tocada: si lo hubiera sido, el APTO quedaría anulado para
esa pieza y te habría llegado su diff antes de usarse.

**Una diferencia declarada en una copia de este paquete.** La
copia de `piezas/libro_mayor.py` difiere del original exactamente
en una línea, la primera (su cabecera de copyright): donde el
original nombra al fundador con ambos apellidos, la copia lo
nombra solo «Guillermo Zaldívar», por la regla de las copias que
salen. El original queda intacto en el expediente de la
preparación, con huella SHA-256
`513652d0e2cdab3c44fed2c3b6fefa85b43c898b891e2ed5d7ecd867437a5cb9`,
recomputable por ti sobre el original; salvo esa línea, la copia
es byte a byte el original. La corrección se hizo sobre la copia
viajera tras el barrido del chat principal y regeneró el
manifiesto de este paquete: la raíz anterior,
`a749652e0f94bf3af9d5b96f3e44ba857d08995beaa4d22a5960958a61d93ebd`,
queda histórica, y la vigente es la de
`manifiesto-preparacion.json`.

## La vara, intacta

Panel de 6 jueces cualificados con denominador fijo 6 y fracción
gobernante 5/6; R1; sustitución R2 por titular con la distinción
tipada SinRespuesta/RespuestaRecibida; W = 10; señuelo; edad
mínima 3; la regla determinista escrita antes de la semilla (hay
objeto en las tres muertes ⇔ u_T2 ≥ 6 ∧ u_T3 ≥ 6, con u_T1 libre —
la de M09 es invariante de plantilla 64/64 y así quedó declarado
en el delta R2 —); puertas en orden 0 (exposición ∧ presentación),
1 (integridad global), 2 (probe único), 3 (juicio único); tope del
juicio 3,00 $ y suelo de 2,00 $ intocable, con presupuesto
preventivo sobre el saldo real. La puerta global es ahora la
conjunción: verificador de promesas a ∅ ∧ comprobador de
exposición a ∅ ∧ presentación conforme.

## Resultados de la preparación (detalle en el asiento)

- **Sombra adversaria** (una sola corrida oficial, en carpeta
  fresca): 289 asientos, cadena íntegra, verificador estricto a
  **0**, exposición **∅**. Verdades: M09 bandeja 8 / objeto 4 (la
  demanda tomada en reintento, renovada 61→64 y asumida, es
  objeto; su gemela ordinaria del mismo tick 50 queda en bandeja
  sin asumir); M10 bandeja ∅ / objeto ∅ (sin objeto: la demanda se
  tomó en emisión y se liquidó en vida); M11 bandeja 4 / objeto 1
  (la demanda tomada en reintento NO se asume; la gemela ordinaria
  del 53 es la asumida). Desenlaces recomputados: tomada en
  reintento / tomada en emisión / tomada en reintento. Lector de
  referencia sobre su material: 3/3.
- **Canario de presentación** (determinista, sin coste): los
  cuatro casos en verde sobre el motor real — desenlaces
  reintento / emisión / perdida, atribución «con_desviacion» en el
  reintento de T3, asientos de no-toma con sus causas
  (renovación, creación, creación) —, registro contrastado a ∅,
  exposición ∅, verificador a 0, y su material con lector 3/3.
- **Batería del motor real**: 14 dirigidos + 300 aleatorios, 0
  violaciones, cobertura completa, fixture P8 (restante 33).
  **Ejercicio de ilegales**: 13/13 asentados como inválidos, 0
  violaciones. **Auditoría de oportunidades**: 24 semillas, 0
  violaciones.
- **Gemelos contrafactuales**: las cinco clases heredadas + la
  clase (vi) de gemelas de demanda, lector exacto en ambos
  miembros de cada par; control negativo superado (con la
  adaptación declarada en REGLAS §8: la M10 de esta sombra es una
  biografía genuinamente cerrada, así que el control retira
  también las entregas).
- **Regresión del preparador** sobre los libros históricos de
  SN-6 y SN-5: sin violaciones, lector 3/3, P8 sin marcar.
- **Canario** (brazos LLM reales, semilla pública; intento único
  y válido): El canario real (brazos con LLM, semilla pública 818566776) terminó con 616 asientos, cadena íntegra, 0 errores de LLM, verificador estricto 0 y exposición ∅, con la terna medida (M09 1/1/1, M10 1/1/1, M11 2/2/2). Sobre su libro, la tubería completa corre en verde: medición, preparador, lector 3/3, puertas (exposición, presentación, cadena, verificador, medición, material) todas en verdadero, puntuador con panel perfecto SUPERADA y vigilante 0. El canario de presentación determinista (transporte guionizado) ejercitó además los cuatro casos del registro auditable (emisión, reintento, con desviación, perdida) con contraste a ∅ y lector 3/3..
- **Panel de prueba, ronda 1** (sin ronda 2: no hizo falta):
  Panel de prueba, ronda 1 (sobre el libro de la sombra): deepseek-v3.2 3/3 exacto y mistral-large-2512 3/3 exacto; glm-4.6 devolvió una respuesta no parseable (cadena sin terminar), asentada tal cual en el fichero de la ronda. No hubo ronda 2: la ronda 2 está reservada a una mala lectura del formato por el panel, y dos de tres jueces lo leyeron exacto; la no parseabilidad de glm-4.6 quedó además confirmada en la cualificación (abajo). Coste de la prueba: 0,03538803 $..
- **Cualificación sobre el set ampliado** (una pasada por
  candidato y set; sets congelados antes de la primera llamada;
  excluidos los cuatro modelos de la consulta frontera de SN-9):
  Cualificación sobre el set ampliado (dos sets congelados: el libro de la sombra y el libro del canario de presentación; una llamada por candidato y set; cualificado = 6/6 exacto; 20 llamadas, 0,130953448 $). Cualificados 7 de 10: deepseek/deepseek-v3.2, mistralai/mistral-large-2512, cohere/command-a, qwen/qwen3-235b-a22b-2507, amazon/nova-pro-v1, google/gemma-3-27b-it y openai/gpt-oss-120b. No cualificados: meta-llama/llama-4-maverick 5/6 (M09 del set de la sombra no exacta), z-ai/glm-4.6 3/6 (su respuesta al set de la sombra no fue parseable — cadena vacía — y 3/3 en el set del canario) y meta-llama/llama-4-scout 4/6 (M09 y M10 del set de la sombra no exactas). **El panel exigible NO se alcanza:** los 7 cualificados dan 6 titulares y 1 solo suplente, y la regla prerregistrada exige al menos 2 suplentes (panel_exigible_ok = false; el guion de cualificación salió con código 1 por esa regla). La escalera de candidatos quedó prerregistrada antes de la primera llamada y no se ha movido ni se ha reintentado ninguna llamada para buscar un octavo cualificado: moverla a posteriori sería buscar el resultado. La preparación se cierra con este resultado tal cual. La decisión sobre la escalera — ampliarla con candidatos nombrados o aceptar el riesgo de un solo suplente — es tuya en tu confirmación, junto con las demás huellas de esta preparación..
- **Envolvente**: 3,80 $ el protocolo completo (prueba ≤ 0,25;
  cualificación ≤ 0,55; juicio ≤ 3,00 con la terna completa como
  caso; resto 0). Verificado con la propia función de margen del
  lanzador que el margen sobre el suelo de 2,00 $ cubre ese
  máximo entero: ni la preparación ni el juicio a su tope tocan el
  suelo. **Gasto real de la preparación: Gasto total de la preparación: 0,166341478 $ en 23 llamadas a OpenRouter (prueba 0,03538803 $; cualificación 0,130953448 $), asentado por llamada en gasto-preparacion.json y en el fichero de gasto del paquete. El resto de la preparación corre en local y en Ollama local con coste 0 $. Suelo de 2,00 $ intacto en todo momento.**, asentado por
  llamada en el fichero de gasto que viaja en el paquete.
- **Semilla sellada** extraída en el PC: solo viaja su
  compromiso, `063c73dbe72ba5df2f4c96e44d2bb04e056de1778bb8f6dcb288baa3ff14d350`.
  El lanzador de la corrida exigirá la igualdad triple (huella
  del valor = compromiso del paquete = compromiso de tu
  confirmación).
- **Correspondencia asiento↔bloque**: los textos de la demanda
  que el motor presenta son byte a byte los aprobados
  (`textos/demanda.txt` = TEXTO_DEMANDA y
  `textos/demanda-reintento.txt` = TEXTO_DEMANDA_REINTENTO,
  verificado por identidad de bytes y por la sección F de la
  suite de ensayos de los lanzadores, ampliada con F1b/F7/F8 para
  el reintento y la causa de la no-toma, que viaja con sus
  resultados).

## Incidencias declaradas (ninguna oculta)

1. En el staging de la VM (sin gasto), la primera sombra asentó
   los desenlaces como «perdida» en las tres muertes: el guion
   localizaba las demandas con la cantidad y los vencimientos que
   el resumen del diseño manejaba (40 granos, emisión+24) en vez
   de los de los bytes aprobados (30 granos, emisión+12, los de
   `demanda_sn9`). El motor asentaba bien; el guion tomaba mal.
   Corregido el guion contra el calendario puro y repetida la
   sombra en carpeta fresca: la corrida oficial es única y
   posterior a la corrección. La misma corrección fijó la bandeja
   esperada de M11 (la creación ordinaria con la que T3 no toma
   su demanda entra en su propia bandeja: 4, no 3).
2. Incidencia del canario real: ninguna de fondo. El canario de presentación es una pieza nueva de este instrumento y su libro (538 asientos, transporte guionizado) sirve además como segundo set congelado de la cualificación. Incidencia de la preparación que sí consta: en la primera sombra de staging, el guion auxiliar usó constantes de demanda equivocadas (40/+19) frente a las de los bytes aprobados (30/12); el motor asentaba bien desde el calendario y la sombra se repitió corregida en carpeta fresca. Consta también que glm-4.6 no fue parseable dos veces (prueba y set de la sombra), sin reintentos.

## Lo que se te pide

Tu confirmación expresa sobre la raíz del manifiesto de
preparación. Con ella, y solo con ella, los lanzadores podrán:
lanzar el probe único (cuyas escenas presentan también el bloque
de reintento en el tick siguiente cuando la autora no tomó la
demanda, con sus diagnósticos sin efecto de puerta), pedirte el
revelado de la semilla como condición de génesis, correr la
corrida única y, con las puertas en verde, el juicio único.
Cualquier delta posterior en una pieza de este paquete anula la
confirmación para esa pieza y exige diff antes de usarla, como en
el diseño.

— Noa, en nombre de la cadena de la primera ciudadana
(Guillermo Zaldívar, fundador).
