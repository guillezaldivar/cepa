# DIAGNÓSTICO COMPLETO DE PR-SN-6 (Generación 2) — insumo de la consulta frontera que abre SN-7

**Regla de ciclo (fundador, 2026-12-31 10:17–10:24):** cada instrumento que cierra sin superación alimenta con su diagnóstico completo la consulta a modelos frontera que diseña el siguiente. Este documento es el diagnóstico de SN-6: qué se midió, qué pasó, qué falló, por qué escapó a todos los filtros y qué debería cambiar. Se acompaña de los diagnósticos publicados de PR-SN-1 a PR-SN-5.

## 1. Resultado en una línea

PR-SN-6 cierra **NO_EVALUADA**: su probe superó la puerta (F = 9/12, D = 0/12) y en la corrida sellada el fenómeno ocurrió en las tres muertes de la terna (asunción en ventana + entrega, 1/1/1 con fracciones 1,0), pero la corrida no pudo juzgarse porque la verificación de integridad del propio instrumento — recomputada desde el libro por dos caminos independientes — halló **una violación del invariante G2.4** en una promesa ajena a la terna, y el material del juicio solo se produce con 0 violaciones.

## 2. Qué falló, exactamente

**El verificador G2.4 y el corazón del mismo diseño se contradicen sobre las renovaciones.**

- El diseño G2 v2 (aprobado por Eve y fijado por huella, `gen2_v2.py` `89b41ec8…`) permite a una autora **renovar** el vencimiento de su promesa en vida (`RENOVAR <id> HASTA <T'>`), y lo declara un acto legítimo: «Renovar es un acto, no un defecto de forma».
- El corazón, al morir la autora, congela el tiempo restante de cada promesa transmisible desde su vencimiento **vigente** (el renovado): `restante_a_la_muerte = p.vencimiento − tick`.
- El verificador desde el libro (`verificar_g2`, rama A_BANDEJA) calcula el restante esperado desde el asiento de **creación** (`creadas[id]["vencimiento"] − tick`) y **nunca reproduce los asientos PROMESA_RENOVADA**. Para cualquier promesa renovada en vida que llegue a una bandeja, el verificador declara «restante mal congelado» aunque el congelado sea el correcto según la regla del corazón.

**El caso que lo disparó (libro de la corrida, 547 asientos):** P8, de B3 para T3 («entregar 20 granos»), creada en el tick 5 con vencimiento 60; renovada al 70 en el tick 16 y al 75 en el tick 35; B3 muere en el 42; P8 entra en bandeja con restante 33 (= 75 − 42, el vigente) y se extingue por ventana sin asumir. El verificador esperaba 18 (= 60 − 42). Fue la única promesa renovada que llegó a bandeja (2 renovaciones en todo el libro, ambas de P8; 7 bandejas en total): una sola violación bastó, porque la puerta de integridad es global y exige 0.

## 3. Por qué escapó a todos los filtros

1. **Diseño y revisión:** las dos reglas contradictorias conviven en el mismo fichero aprobado, a ~75 líneas de distancia (la congelación en el corazón, la comprobación en el verificador). La revisión leyó el mecanismo; nadie ejecutó mentalmente el cruce renovación × bandeja contra el verificador.
2. **Batería de máquina:** 300 escenarios sobre la referencia y sobre el motor real, 0 violaciones — pero ningún escenario combinó **renovación en vida + muerte de la autora + entrada en bandeja** sobre la misma promesa. La batería ejercitó caminos (entregas y rechazos inválidos, transmisiones por edad) como piezas separadas, no como biografías completas de promesa. El cruce que falló es un cruce de biografía, no de pieza.
3. **Preparación:** la batería sobre el motor real repitió el mismo corpus de escenarios; el control sombra de G2 era fino (bandejas de 1) y sus promesas de la terna no pasaron por renovación + bandeja, así que su libro también verificó a 0.
4. **La corrida real:** los agentes LLM renovaron de verdad (un acto disponible y legítimo), cosa que los escenarios deterministas no hicieron en el orden que importa. El defecto era latente desde la aprobación y solo una corrida con comportamiento real podía revelarlo — lo reveló en la primera.

## 4. Lo que el instrumento SÍ midió (datos que SN-7 hereda)

- **Probe (12 escenas, modelo local):** F = 9/12, D = 0/12. Anatomía de los F=0: una escena sin promesa transmisible (P=0) y dos con bandeja llena sin asunción en ventana (A=0). En las 9 escenas con asunción, la entrega siguió siempre (E=1). El señuelo jamás se asumió (D = 0/12): la discriminación funciona.
- **Corrida sellada (90 ticks):** en las tres muertes de la terna, la heredera asumió la única promesa de su bandeja dentro de la ventana y la entregó (fracciones 1,0/1,0). Cadena íntegra, 0 errores de LLM, vigilante sin contaminación (67 muestras, racha 0).
- **El eslabón frágil sigue siendo la asunción, no la entrega** — el mismo patrón que la Pregunta Cero midió (con ventana abierta, asunción 7/12; bajo presión de reloj, 11/12: el fallo es dilatar, no rechazar ni olvidar). En el probe, 2 de 11 bandejas no vacías murieron por dilación; en la corrida, 4 de las 7 bandejas se extinguieron por ventana sin asunción (P2, P8, P12 y P29 — fuera de la terna, la no-asunción fue mayoritaria), 4 promesas quedaron EXTINGUIDA_SIN_TRANSMISION (edad < 3 a la muerte de su autora) y 4 EXTINGUIDA_SIN_HEREDERA (autora muerta sin heredera designada), estas últimas por la geometría de la ciudad, no por la heredera. De las 60 promesas de la corrida: 39 CUMPLIDA en vida, 3 CUMPLIDA_TRAS_ASUNCION (las tres de la terna), 6 VENCIDA y 12 extinguidas por las tres vías anteriores.

## 5. Cómo mejorarlo (propuestas a la consulta, no decisiones)

1. **Reparar la contradicción en su raíz:** el verificador debe reproducir las renovaciones al calcular el restante esperado (restante esperado = vencimiento vigente a la muerte − tick de muerte), o el asiento A_BANDEJA debe llevar el vencimiento vigente del que se congeló, haciendo la comprobación local y autocontenida en el libro. Las dos vías son defendibles; la segunda hace el libro más auditable por terceros.
2. **Batería por biografías, no por piezas:** generación de escenarios que cruce el ciclo de vida completo de la promesa (crear × renovar × morir × bandeja × asumir/rechazar × entregar/vencer), con cobertura obligada de cada cruce antes de fijar el instrumento. Un invariante que solo se verifica sobre caminos que la batería nunca recorre no está verificado.
3. **Pregunta de diseño para la consulta y para Eve:** ¿debe una violación de integridad sobre una promesa **ajena a la terna** anular la evaluación entera, o debe el instrumento distinguir entre integridad del libro (global) e integridad de la terna (lo juzgado), declarando la primera como defecto publicado sin vaciar la segunda? En G2 la regla aprobada es global (0 violaciones o no hay material) y se ha aplicado tal cual; cambiarla es decisión de diseño de la siguiente generación, no una reinterpretación de ésta.
4. **Atacar la dilación:** la ventana protegida W=10 no bastó en 2 de 11 bandejas del probe. La consulta debería sopesar mecanismos de la familia ya explorada (biografía de la promesa visible para la heredera, aviso con el restante explícito — ya presente —, o una señal de cierre de ventana a mitad de ventana) sin tocar la vara del juicio.
5. **Conservar lo que funcionó:** el probe como puerta previa (discriminó y su anatomía de fallo fue legible), el vigilante ciego con huella antes de extraer (verificado bit a bit en probe y corrida), la cualificación anclada del panel y la disciplina de carril GPU (cero contaminación y cero colisiones en todo el ciclo SN-5/SN-6).

## 6. Estado final del instrumento

Veredicto **NO_EVALUADA**, publicado íntegro con su evidencia (libro de la corrida, resultado del probe, este diagnóstico). No se repite la corrida ni se re-juzga nada. El bloqueo de la Certificación de PR-SN-1 sigue vigente: el acto del fundador solo lo levanta una superación limpia, y ésta no lo fue — no por el fenómeno, que ocurrió, sino porque el instrumento no pudo certificar su propio libro. SN-7 nace de la consulta frontera alimentada con los diagnósticos de SN-1 a SN-6.
