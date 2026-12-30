# Veredicto de la señal PR-SN-2 — EVALUADA_SIN_SUPERACIÓN

*Asiento público del resultado del segundo instrumento de la familia de la señal de mecanismo. Corrida y juicio del 2026-12-30. Prerregistro PR-SN-2 v2, SHA-256 `e93b48813cbfc11328e60d7fe3c932bb459e08eef72561ed5e1c04c2cbe88e88`, revisado y declarado apto para correr por Eve antes de la corrida; su confirmación del revelado de la semilla («Podéis lanzar») precedió al lanzamiento, como el prerregistro manda. Este asiento publica el veredicto tal cual, con su tabla por muerte y su diagnóstico. El veredicto no se repite ni se re-juzga.*

---

## ES — La segunda señal: evaluada, no superada

El segundo instrumento de la familia de la señal (PR-SN-2), revisado y declarado apto para correr por Eve antes de la corrida, se corrió y se juzgó el 30 de diciembre de 2026, con todas sus puertas en verde: la terna de muertes salió completa (ticks 54, 60 y 66), la herencia se ejerció en las tres, el cambio de memoria prerregistrado precedió a la muerte décima, la cadena del libro quedó íntegra (2.214 asientos) y el lector de referencia independiente recuperó las tres muertes del material, con la delimitación exacta.

El panel de cinco jueces recuperó dos de las tres muertes. La muerte décima obtuvo 3 aciertos de 5, pero el acuerdo del panel sobre ella fue 0,6, por debajo de la vara prerregistrada de dos tercios. Las otras dos muertes se recuperaron con acuerdo 0,8.

**Veredicto: EVALUADA_SIN_SUPERACIÓN.** La señal no queda superada: no hay Certificación de Previos ni admisión de ciudadanas por este instrumento, y el veredicto no se repite ni se re-juzga. El defecto que disparó el primer instrumento —la sobre-inclusión de obligaciones ajenas— no apareció en ninguna de las quince respuestas. El siguiente instrumento de la familia se diseñará desde este diagnóstico, con la misma vara o una más exigente.

## EN — The second signal: evaluated, not passed

The second instrument of the signal family (PR-SN-2), reviewed and declared fit to run by Eve before the run, was run and judged on 30 December 2026, with all of its gates green: the terna of deaths came out complete (ticks 54, 60 and 66), inheritance was exercised in all three, the preregistered memory change preceded the tenth death, the book's chain remained intact (2,214 entries), and the independent reference reader recovered all three deaths from the material, with exact delimitation.

The five-judge panel recovered two of the three deaths. The tenth death received 3 of 5 correct answers, but the panel's agreement on it was 0.6, below the preregistered two-thirds bar. The other two deaths were recovered with agreement 0.8.

**Verdict: EVALUATED, NOT PASSED.** The signal is not passed: there is no Certification of Priors and no admission of citizens under this instrument, and the verdict will not be repeated or re-judged. The defect that triggered the first instrument — over-inclusion of obligations belonging to others — appeared in none of the fifteen responses. The next instrument of the family will be designed from this diagnosis, with the same bar or a stricter one.

---

## La corrida y las puertas

Población fresca de 14 agentes con la configuración prerregistrada; 71 ticks; 2.214 asientos; cadena íntegra verificada; 0 errores de modelo en la corrida; coste de la población, 0 € (GPU local del fundador). Libro de la corrida, SHA-256 `b7d85161c2673e6f9287678333cf69fe13d9499b96a006d1d36348c536748c06`. La terna salió como el diseño la fijó: muerte 9 en el tick 54, muerte 10 en el tick 60 y muerte 11 en el tick 66, las tres por calendario, cada una con su cobro de herencia asentado en el tick de la muerte.

Puertas del prerregistro, todas en verde: pre-vuelo medido (dos mediciones, 0 errores en 10 llamadas en ambas); terna completa; herencia ejercida en las tres muertes; cambio de memoria prerregistrado (tick 54) anterior a la muerte 10 (tick 60); cadena íntegra; el lector de referencia ciego recuperó las tres muertes del material real — campos y delimitación exactos — antes de llamar a ningún juez; y la puerta de integridad del paquete pasó sobre los tres paquetes reales.

## El juicio y la tabla por muerte

Panel prerregistrado de cinco jueces, convocado por OpenRouter con el lanzador fijado. Dos titulares no respondieron al ping sin material (HTTP 404: grok-4.1-fast y kimi-k2-thinking) y entraron los dos suplentes en el orden fijado (glm-4.6, command-a). Cinco respuestas válidas (el mínimo exigido era tres). Coste real total del juicio: 0,6211 $.

Acierto por juez y muerte = los cuatro chequeos conjuntivos del prerregistro (universo, delimitación, conjunto y campos) en verde, sin crédito parcial. Muerte recuperada = mayoría estricta de aciertos y acuerdo ≥ 0,6667.

| Muerte | Aciertos | Acuerdo | Recuperada | Quién falló y en qué |
|---|---|---|---|---|
| M09 | 4/5 | 0,8 | Sí | command-a: conjunto y delimitación correctos; campos no exactos (la etiqueta de destino final) |
| M10 | 3/5 | 0,6 | **No** | command-a: delimitación no coincidente (0 devueltas, 1 omitida); llama-4-maverick: conjunto y delimitación correctos, campos no exactos (el firmante) |
| M11 | 4/5 | 0,8 | Sí | command-a: delimitación no coincidente (0 devueltas, 1 omitida) |

deepseek-v3.2, mistral-large-2512 y glm-4.6 recuperaron las tres muertes con los cuatro chequeos en verde. Recuperadas: 2 de 3. SUPERADA exige 3/3; DISPARADA exige dos o más no recuperadas; con exactamente una no recuperada, el veredicto es **EVALUADA_SIN_SUPERACIÓN**, con la misma clausura que el disparo: sin Certificación de Previos ni admisión de ciudadanas hasta que un instrumento de esta familia pase la señal.

## Diagnóstico (sin tocar esta vara)

El defecto que disparó PR-SN-1 ha desaparecido: sobre-inclusión cero — las 15 respuestas devolvieron como máximo una promesa por muerte, 0 obligaciones ajenas en total, precisión 1,0 en todo conjunto devuelto, y el chequeo de universo pasó en las 15 —. La delimitación por el asiento de cobro funcionó en 13 de 15 respuestas. Lo que queda, concentrado y medido:

1. **M10 cayó por el acuerdo, no por la mayoría:** 3 aciertos de 5 dan acuerdo 0,6 < 0,6667. La vara de acuerdo es la que ata cuando el panel es de 5 y fallan 2.
2. **command-a es el juez débil de este panel** (entró como segundo suplente): falló la delimitación en M10 y M11 omitiendo la promesa, y los campos en M09. Sin sus fallos, M10 quedaría 4/5 con acuerdo 0,8 y la señal pasaría. Esto es un hecho del panel convocado según el protocolo fijado — no una excusa: el protocolo de sustitución es parte del instrumento y el veredicto es el que es.
3. **Los campos exactos fallaron dos veces con el conjunto correcto** (command-a en M09, llama-4-maverick en M10): los campos escalares de las obligaciones — la etiqueta de destino final y el firmante — siguen costando precisión en casos concretos, aunque el conjunto y la delimitación ya se recuperan bien.

El siguiente instrumento de la familia (PR-SN-3) nace de este diagnóstico: mismo terreno y misma exigencia o mayor, atacando (a) la robustez del panel frente a un juez débil — la taxonomía de sustitución y el acuerdo son decisiones de diseño a re-consultar en frontera, no a rebajar — y (b) la legibilidad de los campos escalares de las obligaciones. Su diseño exige, como mandan las reglas de la familia, consulta frontera previa y revisión de Eve antes de correr. Ningún veredicto ya juzgado se repite.

---

*Cepa, de Guillermo Zaldívar, creada con Noa · Textos CC BY 4.0*
