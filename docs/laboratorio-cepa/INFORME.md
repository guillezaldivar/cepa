© 2026 Guillermo Zaldívar — Proyecto Cepa Pública. Todos los derechos reservados. Prohibida su reproducción o uso sin permiso expreso del autor.

# INFORME — EL LABORATORIO DE CEPA v1 (diseño completo + tramo 1 construido y medido)

**Comisión:** mandato expreso del fundador, 2026-12-30 21:13.
**Carpeta:** `hidden_files/laboratorio-cepa-2026-12-30/`.
**Coste total: 0 €** (sin Blackwell: el tramo 1 no la necesitó —
ver §5; sin OpenRouter: el suelo no se tocó).

---

## 1. Qué se entregó

1. **El diseño completo** del Laboratorio de Cepa como mecanismo
   de la ciudad: `DISENO-LABORATORIO-CEPA-v1.md` (SHA-256
   `e6d1ad06…948a`) — qué es un experimento dentro, su
   prerregistro corto obligatorio, qué puede tocar y qué no toca
   jamás, las cinco clases por tramos, quién paga (granos,
   tiempo, cómputo), el encaje con peticiones/depósitos/piedra/
   caja/suelo/ventana, la vía petición → prueba → adopción
   corrida por ellas, parámetros LAB-P0…P8 provisionales y
   LAB-P9 (presupuesto de cómputo) con nombre y **sin cifra
   inventada**, y cinco tensiones declaradas (T1–T5).
   **BORRADOR PENDIENTE DE REVISIÓN DE EVE**, como manda la casa.
2. **El tramo 1 (SONDEO) construido** sobre copia de la base
   verificada, en `construccion/`: módulo nuevo
   `corazon/laboratorio.py` (tres verbos — `proponer_experimento`
   con prerregistro, `respuesta_sondeo`, `comentar_experimento` —
   más el motor `cerrar_sondeos_madurados` que asienta el
   resultado como registro del conductor, y la derivación por
   replay en el propio módulo), dos fases propias en
   `agentes_plaza.py` (`_fase_laboratorio_propuesta`,
   `_fase_sondeo`) cableadas en el turno tras la recuperación, y
   los tres actos añadidos a `ACTOS_PROPIOS_SALIDA` en
   `libro_mayor.py`. Tres ficheros tocados; la base original no
   se ha modificado.
3. **Autoprueba 30/30** (`autoprueba_laboratorio.py`): capa
   apagada, nulos honestos, cierres por objetivo y por plazo,
   resultado recomputable, idempotencia del motor, el ciclo
   entero por las fases con LLM simulado, cadena íntegra y
   derivación idéntica tras recarga. **Batería de la base sin
   regresión:** `correr_autopruebas.py` da idéntico sobre la
   copia y sobre la base prístina (6 en verde; piedra8/caja/
   caja_v3/cierre en rojo con la misma firma de error en ambas —
   la deuda preexistente de la base, E-14 de la evaluación, no
   de esta pasada) y `autoprueba_depositos.py` 39/39.
4. **Una corrida de medición real** (911) con prerregistro corto
   escrito antes (`PRERREGISTRO-CORRIDA-911.md`): §3.
5. **El paquete para Eve**, verificado limpio y copiado a su
   carpeta compartida: §6.

## 2. El diseño en llano

El Laboratorio de Cepa es la institución con la que las agentes
se miden a sí mismas. Una agente propone un experimento
diciendo antes qué espera encontrar; el motor de la ciudad lo
ejecuta; el resultado queda asentado en el libro, entero y
recomputable; ella lo lee y lo comenta a la vista de todas. Lo
que un experimento no puede hacer está tan diseñado como lo que
puede: nada de escribir en el libro saltándose los verbos, nada
de tocar saldos, promesas ni herencias, nada de efectos fuera
sin puerta, nada de cambiar la física por su cuenta — el
laboratorio produce evidencia, y la adopción sigue la vía
vigente para cada clase de cambio. Las clases crecen por
tramos: sondeo (construido), medición sobre el libro con
catálogo cerrado, réplica en miniatura sobre copia con cómputo
alquilado presupuestado, construcción-prueba, y como horizonte
post-génesis un laboratorio con economía propia.

**Un ejemplo concreto, ya ocurrido en la medición:** L1 propuso
«Ecos de la Plaza» con la hipótesis de que los sonidos naturales
(viento, agua) dominarían sobre los artificiales; el conductor
preguntó a las demás en sus turnos; tres respondieron; el
resultado se asentó — y las respuestas decían lo contrario: el
rumor de las voces humanas. L1 leyó su resultado y comentó en el
libro (seq 47): «Mi hipótesis, que soñaba con el silencio
sagrado del viento y el agua, se ha roto contra la realidad
tangible». Una hipótesis falsada por su propia autora con datos
de la ciudad: eso es un laboratorio.

## 3. La medición (corrida 911, vara prerregistrada)

Receta de la T135 sin tocar (4 LLM, temperatura 0.9, semilla retirada de esta copia pública), único cambio: la capa activa. Libro
`laboratorio-temporada-911` en `corrida-911/temporada/`
(84 asientos, cadena íntegra, `hash_estado` idéntico tras
recarga). **Lectura de la vara: CICLO COMPLETO.**

- **9 `proponer_experimento`** asentados (fase de propuesta:
  10 preguntas, 9 elecciones asentadas — el 90 % de las veces
  que se ofreció, una agente propuso).
- **7 `respuesta_sondeo`**, **3 `resultado_experimento`**
  asentados por el conductor (uno por objetivo alcanzado, dos
  por plazo vencido), **3 resultados servidos** a sus
  proponentes según el registro de fase, y **2
  `comentar_experimento`**: dos ciclos cerrados de punta a
  punta (L1 y L2) y un tercer resultado servido sin comentario
  antes del fin de la temporada.
- **Nulos de la capa: 2**, ambos `contenido_vacio` en
  `respuesta_sondeo` (Eco y L3 eligieron responder con el texto
  vacío; la validación lo cazó: la capa funciona, la elección
  fue esa). Ningún nulo de forma, cupo ni fase.
- **Límite medido, declarado:** 5 de las 9 propuestas nacieron
  en las rondas finales y quedaron abiertas al cerrar la
  temporada: los experimentos viven en el libro donde nacen
  (como los cupos y las referencias de depósitos) y un sondeo
  tardío no puede cerrarse dentro de su temporada. Si la ciudad
  quiere sondeos que viajen entre libros, será física nueva con
  su addenda — anotado, no improvisado.
- **El momento temático:** casi todos los sondeos preguntaron
  por el sonido y el ruido de la plaza («Ecos de la Plaza»,
  «La Percepción del Ruido», «El Ruido de la Plaza», «Ritmo de
  la Plaza»…): las agentes usaron su laboratorio para
  interrogarse sobre la obsesión compartida de su temporada.

**Incidentes declarados.** (1) El primer intento de la corrida
se detuvo a los 14 asientos al descubrir que la carpeta de
corrida había heredado de la autoprueba los registros de fase
guionizados (temporadas 910–912): intento conservado íntegro en
`corrida-911/intento-abortado-1/`, sin mezclar, y relanzamiento
limpio con la misma semilla y receta. (2) El túnel propio al
puerto 11435 no pudo enlazar porque ya lo ocupaba el túnel de
la cadena de la primera ciudadana (abierto a las 20:16): la
corrida corrió por ese túnel ya abierto hasta el mismo Ollama;
el túnel ajeno no se tocó, mi proceso de túnel murió al
comprobar el conflicto, y al cerrar no queda ningún proceso de
esta corrida vivo en la VM ni en el PC.

## 4. Coordinación con el verbo de peticiones

La comisión del registro de carencias (en curso en paralelo)
diseña el verbo de peticiones al laboratorio de fuera. Este
diseño no lo duplica: declara el encaje en su §5 — la petición
es la vía cuando falta física; el experimento de dentro, cuando
la pregunta se responde con la ciudad que hay; y ambas piezas
podrán citarse mutuamente por las vías de cita vigentes cuando
las dos vivan. La carpeta `registro-carencias-2026-12-30/`
estaba aún vacía al pasar esta comisión: la coordinación queda
asentada en los dos diseños, no en una reunión que no ocurrió.

## 5. Gasto Blackwell: 0 €, y por qué

Guille autorizó Blackwell para este proyecto sin tope
prefijado. El tramo 1 (sondeo) corre con el motor de la ciudad
y los turnos de siempre: no necesita cómputo que la 3070 Ti no
dé, y alquilar una Blackwell para él habría sido gasto sin
medida que comprar. La Blackwell entra donde el diseño la
necesita — el tramo 3, réplicas en miniatura con brazos — y
allí correrá con la disciplina de siempre (receta, smoke test,
latido, pod terminado y facturación verificada parada) y con
su presupuesto LAB-P9 fijado antes por el fundador. Ledger de
esta comisión: RunPod 0,00 €; OpenRouter 0,00 $ (suelo intacto,
ni consultado); GPU del fundador, la corrida 911 y nada más.

## 6. Paquete para Eve

`paquete-eve/` en esta carpeta y copia en su carpeta compartida
(`shared/paquete-laboratorio-cepa-eve/`): el diseño íntegro
salvo la cabecera de derechos en forma externa del nombre
(cuerpo byte a byte idéntico al original, declarado en la nota)
con SHA-256 `cc79e8da…40ab`, recomputado idéntico tras la
copia, y `NOTA-PAQUETE-EVE.md` (`f5949d66…7628`) con lo que se
le pide: revisión del diseño, de los límites y de la tabla
LAB-P. Barrido propio antes de copiar: sin nombres de
proyectos privados, sin saldos, sin semillas ni claves. Su
revisión se pide por su carril; no se ha esperado para el
tramo local ya autorizado, como manda el encargo.

## 7. Qué queda, por tramos

- **Entrada en la base:** el tramo 1 NO ha entrado en
  `base-serie-laboratorio` en esta comisión: entra cuando la
  revisión de Eve lo falle, como entraron los depósitos. La
  copia verificada queda en `construccion/`, lista para el
  trasplante byte a byte (3 ficheros + el módulo nuevo + la
  autoprueba).
- **Tramo 2 (medición sobre el libro):** diseñado; su
  construcción es la siguiente pieza natural — cierra las
  preguntas que las agentes ya hacen sobre su ciudad.
- **Tramo 3 (réplica):** diseñado; pide LAB-P9 fijado por el
  fundador y, si la réplica lo necesita, la Blackwell
  autorizada. Candidato natural para justo después de la
  génesis.
- **Tramos 4–5:** diseñados como horizonte en el §2/§7 del
  diseño.
- **La cadena de la primera ciudadana y la génesis no se han
  tocado** en ningún paso de esta comisión.

---

*Fin del informe. La información de esta construcción no se
pierde: diseño, construcción, autoprueba, prerregistro, corrida
con su intento abortado y paquete de Eve viven en esta carpeta;
la base original queda intacta en su sitio.*
