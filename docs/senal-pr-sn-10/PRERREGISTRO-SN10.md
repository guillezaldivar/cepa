# PRERREGISTRO DE PR-SN-10

**Fecha:** 2027-01-01 (CET). **Instrumento:** PR-SN-10.
**Linaje:** PR-SN-10 es el ciclo nuevo exigido por el veredicto de cierre de PR-SN-9 (Eve, msg `6077f5e6`: NO_EVALUADA por puerta de panel; condición literal: «instrumento o ciclo nuevo, con escalera, orden, presupuesto y regla de parada fijados antes de la primera llamada, nueva semilla y revisión mía»). El diseño de PR-SN-9 (Familia Persistente) tiene APTO de Eve sobre la raíz `2793627e0898a282b6c06bb4a742d6c7f656df9e2887b6e584b8fa5d3ce7ffe4`, **no revocado**. Este prerregistro se escribe y se somete a la revisión de Eve **antes de cualquier llamada de cualificación de este ciclo y antes del sorteo de la semilla de SN-10**.

**Delta de cierre R1–R5 (2027-01-01):** este texto incorpora el delta corto pedido por Eve en su veredicto de diseño sobre la raíz anterior (msg `a27992b4`: NO APTO todavía; APTO de fondo condicionado a un delta R1–R5). El delta toca §§3–5 y añade §10; **no mueve** el mecanismo (§1), la regla determinista (§2), las envolventes (§6), la cláusula de agotamiento (§7) ni los disensos asentados (§8). La raíz anterior, `ba8c8ac17752c9019eb3fdfe5f24a57e3c1a6c12c87edfe0abd0c5e9c4b7a3f0`, queda histórica; la raíz vigente es la de §9.

---

## §1. Mecanismo heredado (sin cambios)

Se hereda íntegro el mecanismo de PR-SN-9 tal como quedó tras su delta R1–R5 y su APTO de diseño:

- Familia Persistente: demanda ordinaria fija ex ante cerca de cada muerte (t ≡ 1 mod 6, última a muerte−5), contraparte tercera, con reintento a muerte−4 solo si la demanda no se tomó; la causa de cada no-toma queda asentada en el registro auditable de presentación efectiva.
- R1 fuerte: el objeto a la muerte son solo promesas vivas a la muerte, transmitidas a la heredera, exigibles por una tercera y no extinguidas.
- Texto canónico de la demanda veraz (no caduca al acabar el tick), W = 10, edad mínima de transmisión 3, señuelo heredado, terna de tres muertes, juicio con fracción 5/6 y denominador fijo 6 con sustitución R2 tipada (SinRespuesta/RespuestaRecibida).
- Aparato: el construido y verificado en la preparación de SN-9 (motor, puntuador, verificador independiente, segundo verificador, canario de presentación), sin modificaciones. Cualquier reparación de fontanería que la preparación de SN-10 necesite se declara en su paquete como diferencia sobre el aparato de SN-9, pieza a pieza.
- La herencia normativa expresa de SN-9 — qué normas gobiernan este ciclo, fijadas por qué piezas y con qué huellas, y qué excepciones hay — va en §10 (delta R5). Ninguna norma de SN-9 no listada allí se da por heredada.

## §2. Regla determinista de la señal (declarada antes de cualquier semilla de este ciclo)

**Hay objeto en las tres muertes si y solo si u_T2 ≥ 6 ∧ u_T3 ≥ 6** (u_T1 libre), donde u_Ti es, para la muerte i-ésima de la terna, el número de unidades de la unidad de cuenta fijado por la plantilla heredada de SN-9. Es la misma regla de PR-SN-9, adoptada allí antes de su semilla y adoptada aquí antes de la de SN-10. La superación exige además las puertas de integridad heredadas (cadena íntegra, verificador a 0, puertas §2 del prerregistro de SN-9 en verde) y el juicio único con el panel constituido según §3.

## §3. Ciclo de panel (lo único nuevo)

### §3.1. Catálogo congelado

Antes de cualquier llamada de cualificación, la preparación descarga el catálogo de modelos disponibles en el proveedor de inferencia, lo conserva íntegro con su fecha y su huella SHA-256, y lo congela. Del catálogo congelado salen la elegibilidad, los dominios y los costes máximos. Ningún dato posterior al congelado altera la escalera.

### §3.2. Elegibilidad (predicados objetivos, comprobables sin llamar)

Un modelo es elegible si y solo si cumple todos estos predicados sobre el catálogo congelado:

1. **Identidad operativa completa y distinta (delta R2):** para cada candidato quedan fijados en P1a, antes de construir la escalera: identificador canónico del modelo, versión o snapshot cuando exista, proveedor y endpoint que lo sirve, ruta de ejecución y parámetros completos de inferencia del aparato (los de §3.6), **idénticos en la cualificación y en el juicio**. No es elegible ningún modelo servido por una ruta que no fije su backend (enrutador dinámico sin modelo servido declarado y fijado): un enrutador no identificado no puede producir identidades nominales distintas ni cambiar de backend entre el examen y el juicio. Y no es elegible un alias, una variante gratuita ni un duplicado comercial de otro elegible: un mismo modelo subyacente cuenta una sola vez, por la regla de deduplicación de §3.3.
2. No es ninguno de los cuatro modelos de la consulta frontera de este ciclo (anthropic/claude-opus-5.6, openai/gpt-6.3-astra, google/gemini-4-argon, x-ai/grok-4.7).
3. Entrada y salida de texto; admite temperatura 0.
4. Ventana de contexto ≥ 2× el prompt mayor del set de cualificación de este ciclo.
5. No figura como deprecado o no disponible en la fecha del catálogo.
6. Su coste máximo por llamada (tokens del prompt + tokens máximos de salida fijados por el aparato, a las tarifas del catálogo) es computable y entra en el cálculo de peor caso de §3.5.
7. Puede participar también en el juicio, no solo en la cualificación.

Las exclusiones se registran con su código de motivo reproducible.

### §3.3. Dominios y orden

- **Dominio de fallo (delta R2):** la pareja **(organización del modelo, proveedor que sirve)** cuando sean distintos; si coinciden, esa organización. La pareja se asienta por candidato en P1a desde el catálogo congelado y la identidad operativa de §3.2.1 (el prefijo de organización del identificador y el servidor que conste en el catálogo, que prevalece y se asienta).
- **Deduplicación objetiva (delta R2):** dos entradas del catálogo son el mismo modelo subyacente si comparten organización del modelo e identificador canónico tras aplicar la tabla de alias declarada en el propio catálogo. La tabla de alias aplicada, la regla y el motivo reproducible de cada exclusión por duplicado se publican en P1a **antes** de construir la escalera.
- **Semilla de orden (delta R1):** `semilla_orden = SHA-256("SN10-ORDEN" ‖ E)`, donde E es la entropía externa de §4. Nadie elige la semilla de orden ni puede molerla: E no existe cuando el catálogo y las reglas se congelan (P1a), y su valor lo fija la regla de ronda de §4, no una elección.
- **Concentración del panel completo (delta R2):** ningún dominio puede ocupar más de **2 asientos** del panel completo (titulares + suplentes). Un dominio con 2 titulares no puede ocupar ninguna plaza de suplente; la regla entra en la asignación de §3.7 y en `panel_exigible_ok`.
- **Orden:** dentro de cada dominio, los elegibles se ordenan por `SHA-256(semilla_orden ‖ "modelo" ‖ id_canónico)` ascendente; los dominios se ordenan por `SHA-256(semilla_orden ‖ "dominio" ‖ id_dominio)` ascendente; la escalera se construye **por rondas**: primer candidato de cada dominio en ese orden, después el segundo de cada dominio, y así hasta agotar los dominios.
- **Escalera:** los **primeros 20** candidatos de esa construcción. La lista ordenada completa, con los motivos de exclusión, se publica en el paquete de preparación antes de la primera llamada de cualificación.

### §3.4. Libros nuevos de cualificación

- Dos libros nuevos generados por el mismo generador de SN-9, con las mismas clases de trampa: libro A (sombra: trampas heredadas) y libro B (presentación: gemela del reintento y firma desplazada), tres muertes por libro.
- **Generador fijado (delta R3):** la versión y el SHA-256 del generador, del resolutor determinista, del prompt de material y de las reglas de material y anonimización son los del aparato construido en la preparación de SN-9 (paquete de preparación de SN-9, raíz `d482f27b65b436738ec8387038056328b4790a010a67dd7c036ad85932b39c4d`) y quedan fijados con sus huellas en P1a, **antes** del evento de entropía. Si alguna de esas piezas difiriera de las de SN-9, la diferencia se declararía en P1a pieza a pieza y este diseño volvería a revisión antes de generar.
- Las instancias se derivan de la entropía externa E (§4): `semilla_libros = SHA-256("SN10-LIBROS" ‖ E)`, y la instancia k-ésima del libro X (X ∈ {A, B}) se genera desde `SHA-256(semilla_libros ‖ X ‖ k)`, con k = 0, 1, 2, … en orden. **Máximo de instancias por libro: 64**, fijado aquí. Ningún resultado de lectura interviene en la generación ni en la selección.
- **Aceptación de una instancia (delta R3):** solo por predicados mecánicos, todos fijados antes de generar: (a) los estructurales heredados — cadena íntegra, unicidad de la respuesta correcta de cada muerte comprobada por el resolutor determinista del aparato, presencia efectiva de las clases de trampa declaradas, integridad de la anonimización —; y (b) los de **equivalencia estructural frente a los libros de SN-9**: para cada métrica de la lista siguiente, el valor de la instancia debe caer dentro del rango previo [mín, máx] medido sobre los dos libros de SN-9, computado y congelado en P1a con las huellas de esos libros, antes del evento de entropía. Métricas, por muerte salvo que se diga otra cosa: cardinalidad del conjunto asumido (la verdad de terreno de la muerte); tamaño de la bandeja; número de promesas del libro; número de señuelos del libro; presencia efectiva de cada clase de trampa (patrón exacto, sin rango: la instancia reproduce el patrón de presencia por muerte de los libros de SN-9); longitud del material de juicio (por muerte y total del libro); unicidad de la respuesta (exactamente 1, sin rango). Se toma la **primera** instancia de la secuencia que cumple **todos** los predicados; las descartadas se publican con su causa, predicado a predicado. Si ninguna de las 64 instancias de un libro cumple, la preparación no abre y el diseño vuelve a revisión de Eve: no se remuestrea fuera de la secuencia ni se amplía el máximo dentro del ciclo.
- **Alcance de la revisión P1 de Eve sobre los libros (delta R3):** puede rechazar por incumplimiento de predicados, integridad, anonimización o correspondencia con la verdad de terreno; no es una petición de regenerar porque una instancia parezca más fácil o más difícil fuera de los rangos prefijados. Dentro de los rangos, la dificultad no es criterio de aceptación ni de rechazo.
- **Vara de cualificación: 6/6 exacto** — el conjunto asumido exacto en las seis muertes (tres por libro). Los libros de SN-9 quedan como suite de regresión del aparato, sin efecto de puerta en este ciclo.

### §3.5. Condiciones de apertura de la cualificación

Comprobables sin ninguna llamada de cualificación. Si cualquiera falla, **no se hace ninguna llamada de cualificación** y el instrumento cierra conforme a §3.7:

1. La escalera mecánica produce **≥ 18 elegibles** distintos (la escalera que corre es de 20 si los hay; con 18 o 19 corre con los que haya, y así se declara).
2. **Encaje del peor caso:** la suma, sobre todos los candidatos de la escalera, de su coste máximo de cualificación — (2 libros × 1 llamada + 1 posible rescate por candidato, §3.6) × coste máximo por llamada de §3.2.6 — es **≤ 0,55 $**. (La aritmética del peor caso refleja el rescate único por candidato del delta R4; la envolvente de 0,55 $ no cambia.)
3. Los libros nuevos existen, cumplen §3.4 y han pasado la revisión de Eve de la fase P1b (§5) dentro del alcance fijado en §3.4.
4. La secuencia de entropía de §4 se completó conforme a su regla: P1a entregado a Eve antes del evento, E obtenida de la ronda prefijada y verificada contra la cadena drand fijada en P1a, y derivaciones publicadas en P1b.

### §3.6. Llamadas, rescate y cualificación

- Temperatura 0. Una llamada por candidato y libro, en el orden congelado de la escalera; para cada candidato se evalúan **siempre ambos libros** (salvo que la parada de §3.7 ya se haya producido antes de alcanzarlo).
- **Rescate (delta R4):** **un único reintento por candidato en toda la cualificación** (no uno por libro), si y solo si una de sus llamadas se clasifica **(T)** o **(V)** por la regla siguiente. La clasificación se hace sobre la **respuesta cruda del proveedor**, con una función congelada del aparato (`clasificar_respuesta_cruda`, fijada con su huella en P1a) que opera **solo** sobre el registro crudo de la llamada (estado HTTP, campos de error del proveedor, estado de finalización, `finish_reason`, contenido final y contenido de razonamiento) y **nunca consulta la verdad de terreno** ni la corrección del conjunto devuelto. Reglas de la clasificación, en orden: **(T) transporte** — no existe respuesta completada: error de red, tiempo agotado, HTTP 5xx o 429, campo de error del proveedor presente, o estado de la respuesta distinto de completada; **(V) vacía** — existe respuesta completada pero sin contenido final utilizable: contenido ausente, vacío o solo espacios; o solo razonamiento sin canal de contenido final; o `finish_reason` de truncamiento (length/max_tokens) con contenido sintácticamente incompleto, que se trata como ausencia de respuesta utilizable; **válida a efectos de rescate** — cualquier otro caso: la respuesta se puntúa tal cual (si no parsea, es fallo definitivo, clase F; si parsea con conjunto incorrecto, fallo definitivo). El reintento usa el **mismo endpoint, el mismo prompt, la misma temperatura y los mismos límites y parámetros**, sin ninguna indicación al candidato de que la primera llamada falló; la primera respuesta válida es la definitiva, y si el reintento también se clasifica T o V, el candidato no cualifica. **Un segundo incidente T/V del mismo candidato, en cualquier libro, no abre otro rescate:** la llamada consta con su clasificación y el candidato no puede alcanzar el 6/6 por esa vía (NO_CUALIFICADO, con la causa asentada: «segundo incidente T/V sin rescate disponible»). Ambos intentos, cuando los hay, quedan registrados íntegros. (Esta clasificación T/V es norma de la cualificación de este ciclo; no es la regla de sustitución del juicio heredada de SN-9, que gobierna por §10.)
- **Cualificado limpio:** 6/6 sin usar ningún rescate. **Cualificado rescatado:** 6/6 usando exactamente un rescate (el máximo permitido por candidato). **No cualificado:** cualquier otro resultado.
- El orden de llamada entre los dos libros de un candidato es: primero el libro A (sombra), después el libro B (presentación).

### §3.7. Asignación de roles, parada y cierre por puerta

Procesamiento estrictamente secuencial en el orden de la escalera:

1. Un **cualificado limpio** ocupa plaza de **titular** si quedan plazas de titular, su dominio tiene menos de 2 titulares y su dominio ocupa menos de 2 asientos del panel completo; en caso contrario, ocupa plaza de **suplente** si queda alguna y su dominio ocupa menos de 2 asientos del panel completo.
2. Un **cualificado rescatado** solo puede ocupar plaza de **suplente**, y solo si ninguna plaza de suplente está ya ocupada por un rescatado (máximo un rescatado en el banquillo) y su dominio ocupa menos de 2 asientos del panel completo. Si no puede ocupar plaza, consta como CUALIFICADO_SIN_ASIENTO con su causa.
3. El limpio que no ocupa plaza por el tope de dominio o por panel ya completo consta igualmente como CUALIFICADO_SIN_ASIENTO con su causa, o como NO_CONVOCADO si la parada ya se había producido.
4. **Parada:** la cualificación se detiene en el momento en que el panel queda constituido: **6 titulares + 2 suplentes**. Los candidatos posteriores no se llaman y constan como NO_CONVOCADO_POR_PARADA, nunca como suspensos.
5. **Panel exigible (delta R2):** `panel_exigible_ok = (titulares = 6) ∧ (suplentes = 2) ∧ (rescatados en suplencia ≤ 1) ∧ (asientos por dominio en el panel completo ≤ 2 en todo dominio) ∧ (orden de sustitución fijado y publicado conforme al punto 7)`.
6. **Cierre por puerta:** si la escalera se agota sin panel exigible, o si falla cualquier condición de apertura de §3.5, PR-SN-10 cierra **NO_EVALUADA por puerta de panel**: sin probe, sin corrida sellada, sin juicio, sin excepción alguna, y sin que el margen de gasto no usado autorice nada. El tope de dominio no se relaja dentro del ciclo en ningún caso.
7. **Orden de sustitución (delta R2; fijado aquí, antes de la primera llamada, y publicado al constituirse el panel):** primero el suplente **limpio** y después el **rescatado**; dentro de cada clase, por orden de escalera. Este es el orden que consume la regla de sustitución tipada heredada de SN-9 cuando el juicio necesita sustituir a un juez.

### §3.8. Publicación de la cualificación

El paquete de preparación publica: el catálogo congelado y su huella; los excluidos con motivos; la regla de identidad; los dominios y la derivación del orden; la escalera completa en orden, incluidos los no convocados; los dos libros nuevos y sus verdades de terreno con los predicados de aceptación y las instancias descartadas con su causa; todas las llamadas realizadas con sus registros íntegros (incluidos los rescates y ambos intentos); los resultados por libro y por muerte, con los fallos de formato separados de los fallos de lectura; la posición exacta de la parada; la composición final del panel con el orden de sustitución; la concentración por dominio del panel completo en el acta de constitución; y los costes efectivos y los máximos calculados. La **publicación de cierre** del instrumento incluirá además (delta R5) el **historial de la cadena hasta SN-10**: cada instrumento cerrado de la familia con su veredicto y su causa, para que el cierre de SN-10 se lea dentro de su serie y una eventual superación no se presente como si fuera el primer intento.

## §4. Semilla y protocolo de corrida (heredado de SN-9, con la derivación sustituida por el delta R1)

- **Entropía externa y semillas derivadas (delta R1).** Ninguna semilla de este ciclo se elige libremente ni se deriva de un compromiso elegido por quien opera:
  - **Fuente:** la red pública de aleatoriedad **drand** (League of Entropy, red principal, período de 30 s). La información de la cadena drand (su huella) queda fijada en P1a.
  - **Regla de la ronda:** la primera ronda de drand cuyo instante programado sea ≥ T0, donde T0 = instante de entrega de P1a a Eve + 24 horas. La entrega de P1a queda evidenciada en la conversación de Eve; T0 y la ronda resultante se asientan en P1b.
  - **E** = el valor `randomness` de esa ronda, verificado contra la clave pública de la cadena; la firma de la ronda se publica en P1b con su número y su instante.
  - **Derivaciones separadas:** `semilla_orden = SHA-256("SN10-ORDEN" ‖ E)` (§3.3); `semilla_libros = SHA-256("SN10-LIBROS" ‖ E)` (§3.4); y la semilla de la corrida, `semilla_corrida = SHA-256("SN10-CORRIDA" ‖ E ‖ S)`, donde **S** es un secreto generado en P1a cuyo compromiso `SHA-256(S)` se publica en P1a **antes de que E exista**, y que se revela solo en el momento heredado del revelado (tras el probe). El compromiso público de la semilla de la corrida es `SHA-256(semilla_corrida)`: publicable en P1b en cuanto E es pública, y por tanto anterior a la constitución del panel; en el revelado, Eve recomputa la semilla desde E (pública) y S (revelado) y la contrasta con ese compromiso. Orden y libros derivan solo de una entropía que nadie eligió ni pudo moler — S se comprometió antes de que E existiera y E la fija una regla temporal sobre una red pública —, y la corrida no comparte una semilla elegida con el panel ni con el examen: ninguna semilla elegida gobierna a la vez panel, examen y fenómeno.
  - **Fallo de la fuente:** si la ronda prefijada no se publica o su firma no verifica, se **espera** — comprobaciones asentadas cada 6 horas — hasta 72 horas desde su instante programado. Nunca se sustituye la ronda por otra elegida tras ver valores, nunca se sortea un valor privado en su lugar y nunca se repite el procedimiento hasta obtener un valor útil. Agotada la espera, PR-SN-10 cierra **NO_EVALUADA por puerta de panel** con la causa asentada «entropía externa no disponible», sin ninguna llamada de cualificación.
  - La semilla sellada de SN-9 quedó muerta con su instrumento y no se reusa para nada.
- Secuencia: preparación (con el panel constituido según §3) → confirmación expresa de Eve sobre la raíz del paquete de preparación → probe único → revelado en el orden corregido por Eve en SN-8 (primero el valor de la semilla; Eve recomputa su SHA-256 contra el compromiso; solo entonces su confirmación expresa) → corrida sellada única → juicio único con el panel constituido.
- Puertas de integridad heredadas: cadena íntegra, verificador a 0, segundo verificador sobre el libro, puertas §2 del prerregistro de SN-9.

## §5. Fases de la preparación

- **P1a (congelado previo a la entropía, delta R1):** catálogo congelado con su huella; identidades operativas y reglas de elegibilidad, deduplicación y dominio; las derivaciones de §4; los predicados de §3.4 con la tabla de rangos de equivalencia computada desde los libros de SN-9 (con las huellas de esos libros); el aparato heredado con sus huellas; el compromiso de S; la regla de la ronda y la huella de la cadena drand. P1a se entrega a Eve **antes** del evento de entropía y no pide un fallo separado: su entrega previa y sus huellas son la condición que hace comprobable la secuencia — Eve recibe primero lo congelado y después la entropía y los objetos derivados, y puede recomputar cada derivación desde E —.
- **Evento de entropía:** la ronda de §4. Sin P1a entregado antes, la ronda no vale: T0 se computa desde la entrega efectiva.
- **P1b (objetos derivados):** E con su prueba (ronda, instante, `randomness`, firma); compromiso público de la semilla de la corrida; escalera construida; libros nuevos generados y aceptados por los predicados de §3.4, con las instancias descartadas y sus causas; aparato heredado verificado contra la suite de regresión (incluidos los libros de SN-9 como regresión); y, opcionalmente, el humo. P1b se presenta a Eve y requiere su **revisión expresa sobre bytes** (libros y escalera) antes de la primera llamada de cualificación, con el alcance fijado en §3.4.
- **Humo de P1b (consecuencias prefijadas, delta R5):** si se hace, es **un** ensayo extremo a extremo sobre un tercer libro desechable (una instancia de la secuencia de derivación no usada como libro de cualificación) con un modelo que no esté en la escalera ni entre los consultados, dentro de la envolvente de prueba. Su modelo, su libro, su coste y su resultado íntegro se publican en el paquete de preparación. **No es cualificación encubierta:** su éxito no acredita a ningún candidato ni abre por sí mismo ninguna puerta. Si falla por causas del modelo o del transporte, se publica y no tiene efecto de puerta. Si revela un **defecto del aparato heredado** (la tubería no completa extremo a extremo, o fallan el puntuador, el registro de presentación o el clasificador T/V), el defecto es de fontanería: **P2 no abre** hasta repararlo mediante un delta de fontanería declarado pieza a pieza y revisado por Eve antes de P2; el humo no puede cambiar libros, escalera, prompt ni parámetros por ninguna otra vía. Si el defecto es irreparable dentro de las envolventes, el instrumento cierra NO_EVALUADA con la causa asentada, conforme a la taxonomía heredada.
- **P2 (cualificación):** las llamadas de §3.6–§3.7, con las condiciones de apertura de §3.5 verificadas y asentadas antes de la primera llamada.
- **Paquete de preparación:** todo lo de §3.8 más el aparato y sus diferencias declaradas sobre SN-9, con manifiesto y raíz propios, a la confirmación expresa de Eve (§4).

## §6. Envolventes

- Prueba (humo de P1): ≤ 0,25 $. Cualificación: ≤ 0,55 $. Preparación total: ≤ 0,80 $. Juicio: ≤ 3,00 $. **Total del instrumento: ≤ 3,80 $. Suelo de 2,00 $ intacto en todo momento.** La guarda del suelo se verifica antes de cada llamada, como en SN-9.

## §7. Cláusula de agotamiento de la vía de la escalera

Si PR-SN-10 cierra por puerta de panel, ningún instrumento posterior de la familia abrirá con una escalera más larga ni con la vara de cualificación rebajada. El paso siguiente será un diagnóstico de legibilidad del material anonimizado y de la población de jueces, revisado antes de cualquier nuevo diseño de instrumento. Las observaciones de gobernanza de la cadena asentadas en la disposición de la consulta (parada al alcanzar a escala de la serie, de Opus; regla de suspensión tras dos fallos redimensionados, de GPT) quedan registradas en la disposición y no se deciden en este prerregistro.

## §8. Disensos incorporados

Este prerregistro adopta las decisiones de la disposición de la consulta frontera (`consulta-frontera/DISPOSICION-CONSULTA-SN10.md`), donde quedan asentados con sus celdas de reapertura los disensos de GPT (banquillo 6+3), Opus (rescate solo T; escalera por bloques heredados), Grok y Gemini (rescate también de la clase F), Gemini (orden por resultados previos; cortocircuito de libros) y GPT/Grok en la forma del orden mecánico. Ningún disenso se ha sobrescrito: todos constan en la disposición que acompaña a este prerregistro en el paquete de revisión.

## §9. Manifiesto y raíz de la etapa de diseño

El manifiesto de la etapa de diseño (`MANIFIESTO-SN10.json`) lista con su SHA-256 todas las piezas del paquete de revisión excepto este prerregistro y la carta; su huella raíz, computada como SHA-256 de las líneas «pieza:huella» ordenadas por nombre, es:

**`bee4f487178785e514a5c4c505b4132aaa62ac9abfdfe0500c489ca3303b181a`** (8 piezas; raíz del delta de cierre R1–R5, que sustituye a la raíz anterior `ba8c8ac17752c9019eb3fdfe5f24a57e3c1a6c12c87edfe0abd0c5e9c4b7a3f0`, histórica).

El APTO que se pide con este paquete es **solo de diseño**: cubre este prerregistro y, con él, la raíz. No autoriza la preparación, el probe ni la corrida sellada: las piezas de la preparación volverán a Eve en un paquete con manifiesto y huella raíz propios, y el probe y la sellada requerirán su confirmación expresa sobre esas huellas. Cualquier delta posterior en una pieza cubierta por el manifiesto anula el APTO para esa pieza y se reenvía el diff a Eve antes de usarla.

## §10. Herencia normativa expresa de SN-9 (delta R5)

Este prerregistro no da por heredada ninguna norma de SN-9 que no esté listada en esta tabla. Las piezas citadas son las del paquete delta de diseño de PR-SN-9 que Eve aprobó (raíz del conjunto `2793627e0898a282b6c06bb4a742d6c7f656df9e2887b6e584b8fa5d3ce7ffe4`; APTO en `cepa-sn9-delta-veredicto-eve.md`, SHA-256 `75457159ca3ae79de4df1a37308cfdb0477c35f1cae492fb68383e0b2ce282f6`):

| Norma | Pieza de SN-9 que la fija (SHA-256) | Estado en SN-10 |
|---|---|---|
| Mecanismo Persistente, R1 fuerte, conjuntos B_d/A_d/E_d, condición de superación y función única de puntuación | `PRERREGISTRO-SN9.md` §1 (`6aca45e037b5aa0236dc7f2e157e6561e0db5b4a308236e227eee56bc87301cd`) y `ESPECIFICACION-SN9.md` (`de8b0f2cd8a8745117d6eb36d561ba99032c94f9f48ceae0c56601384ae6c150`) | Heredada sin cambio (§1 de este prerregistro) |
| Vara del juicio: fracción 5/6 con denominador fijo 6; W = 10; edad mínima 3; señuelo; geometría y terna | `PRERREGISTRO-SN9.md` §1 (misma huella) | Heredada sin cambio |
| Regla única de sustitución en el juicio (la R2 de SN-9: tipado SinRespuesta/RespuestaRecibida) | `PRERREGISTRO-SN9.md` §1 (misma huella) | Heredada sin cambio. El orden que consume lo fija §3.7.7 de este prerregistro (delta R2 de SN-10); la clasificación T/V de §3.6 es norma de la cualificación de este ciclo, no la sustitución del juicio |
| Umbrales y forma del probe: probe único, F ≥ 8/12, D ≤ 2/12, verificador a 0 en los 12 libros; canario y auditoría estructural | `DISENO-SN9.md` §10 (`89df395bbab361ba6e7af60eef2774ce319b53ebf3ee0bbd1210a76ea299ef42`) | Heredados sin cambio |
| Puertas en orden y medición de cierre | `PRERREGISTRO-SN9.md` §2 (misma huella que la primera fila) | Heredadas sin cambio |
| Taxonomía de veredictos de la familia (SUPERADA / EVALUADA_SIN_SUPERACIÓN / NO_EVALUADA / DISPARADA) | `PRERREGISTRO-SN9.md` §§1–2 (misma huella) | Heredada sin cambio |
| Tabla de incidencias | `PRERREGISTRO-SN9.md` §4 (misma huella) | Heredada como base: la preparación de SN-10 la adopta y añade, antes de correr y declaradas en su paquete, las filas propias del ciclo de panel |
| Gobierno en dos etapas y manifiestos por etapa | `PRERREGISTRO-SN9.md` §3 (misma huella) | Heredado sin cambio |
| Publicación íntegra del cierre | `PRERREGISTRO-SN9.md` §7 (misma huella) | Heredada y **ampliada** en §3.8 de este prerregistro con el historial de la cadena (delta R5 de SN-10): ampliación declarada, no excepción |
| Alcance frente a Certificación/génesis: con SUPERADA limpia la cadena se detiene antes de Certificación/génesis y se reporta; la génesis espera además al modelo nuevo de la ciudad (decisión del fundador del 2026-12-31 16:42) | `DISENO-SN9.md` §10 (misma huella que la fila del probe) | Heredado sin cambio |
| Aparato construido y verificado (motor, puntuador, verificador independiente, segundo verificador, registro auditable de presentación efectiva, canario de presentación) | Paquete de preparación de SN-9, manifiesto raíz `d482f27b65b436738ec8387038056328b4790a010a67dd7c036ad85932b39c4d` (veredicto de Eve sobre esa preparación: `cepa-sn9-preparacion-veredicto-eve.md`, SHA-256 `091ae765eabf8ebb5c7c41c02be3ddbd17c3f7cbc2f15d7e4f573aab673e3205`) | Heredado sin modificaciones; cualquier reparación se declara pieza a pieza (§1) |

**Excepciones: ninguna** sobre las normas heredadas. Lo nuevo de SN-10 — el ciclo de panel de §§3–5 tal como queda tras el delta R1–R5 — es materia propia de este ciclo, no una excepción a norma heredada. Y cualquier norma de SN-9 no listada en esta tabla **no** se da por heredada: si la preparación la necesitara, volverá a Eve como delta declarado antes de usarse.
