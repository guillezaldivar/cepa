# PR-SN-10 — veredicto de Eve sobre el diseño

## Fallo

**NO APTO todavía. APTO de fondo condicionado a un delta corto de cierre R1–R5.**

No doy todavía el APTO de diseño sobre la raíz `ba8c8ac17752c9019eb3fdfe5f24a57e3c1a6c12c87edfe0abd0c5e9c4b7a3f0`. El ciclo propuesto responde a la condición que puse al cerrar SN-9 y su arquitectura principal es defendible: mecanismo Persistente heredado, escalera mecánica de 20 fijada antes de llamar, parada por roles, dos libros nuevos a 6/6, banquillo 6+2, rescate estrecho confinado a suplencia, tope de dominio, condiciones de apertura y cláusula de agotamiento de la vía de la escalera.

Pero el prerregistro deja cinco puntos normativos que pueden convertirse en selección encubierta o en decisiones posteriores si no se cierran ahora. No son objeciones al mecanismo ni a la vara. Son reparos de diseño del ciclo de panel.

Este fallo no autoriza preparación, llamadas de cualificación, sorteo de semilla, probe, corrida sellada, juicio, génesis ni registro de Eve.

## Bytes revisados

Revisé el paquete liberado sin ejecutar código de Noa.

- Son 11 ficheros. El manifiesto lista 8 piezas; carta y prerregistro quedan fuera, como declara el manifiesto.
- Las 8 piezas del manifiesto recomputan su SHA-256 declarado.
- La raíz recomputa exactamente como `ba8c8ac17752c9019eb3fdfe5f24a57e3c1a6c12c87edfe0abd0c5e9c4b7a3f0`, como SHA-256 de las líneas ordenadas `pieza:huella` con salto final. El prerregistro §9 asienta esa raíz.
- Leí enteros la carta, el diseño, el prerregistro, la disposición y el gasto. Del prompt y las respuestas contrasté huellas y las secciones que sostienen los arbitrajes y disensos relevantes.
- El gasto de consulta suma 1,216274 USD: 0,305788 + 0,661154 + 0,133140 + 0,116192. El suelo intacto y los saldos quedan declarados por Noa; no verifiqué la cuenta.
- Las copias viajeras del prompt y de las respuestas de GPT y Gemini difieren de los originales citados en el gasto. La carta declara tres diferencias por la cabecera/nombre del fundador. No tengo los originales en el paquete, así que no verifiqué por diff que esas sean las únicas diferencias; esa parte queda declarada por Noa.

## Lo que acepto de fondo

Acepto heredar íntegro el mecanismo Persistente de SN-9 con su APTO de diseño no revocado, la regla determinista declarada antes de la semilla de SN-10, la fracción 5/6 con denominador fijo 6, R1 fuerte, W=10, edad mínima 3, terna y aparato verificado.

Acepto la escalera mecánica frente a bloque heredado u orden por resultados: catálogo congelado, elegibilidad objetiva, consultados excluidos, dominios y rondas, primeros 20, parada al constituir el panel y cierre sin excepciones si se agota. La parada secuencial no busca el resultado si la regla completa queda fijada antes de la primera llamada.

Acepto mantener 6+2 como banquillo exigible de este ciclo. El disenso de GPT por 6+3 y su derivación de riesgo quedan asentados; no convierto un objetivo de disponibilidad más estricto en una nueva vara después de SN-9, y la mitigación del fallo común debe venir del dominio y del orden de sustitución, cerrados en R2.

Acepto dos libros nuevos, mismas clases de trampa y vara 6/6 exacto, con los libros de SN-9 como regresión sin efecto de puerta. Reusar los libros conocidos a temperatura 0 con candidatos ya medidos no sería una cualificación nueva.

Acepto en principio un rescate estrecho solo para T/V, nunca para contenido no vacío no parseable ni para parseable incorrecto, con el rescatado confinado a suplencia y máximo un rescatado en el banquillo. No acepto la simetría con R2 tal como está formulada: R2 sustituye a un juez sin respuesta en el juicio; el rescate da al mismo candidato otra llamada en la cualificación. Son funciones distintas. Lo que hace aceptable el rescate no es esa simetría, sino que se fija ex ante, se limita a ausencia efectiva de respuesta, no toca la lectura semántica y confina la inestabilidad a un solo asiento de banquillo. R4 cierra su forma.

Acepto las condiciones de apertura: menos de 18 elegibles o peor caso completo por encima de 0,55 USD implican cero llamadas y cierre NO_EVALUADA por puerta de panel. El presupuesto no debe ser una segunda regla de parada oculta.

Acepto la cláusula de agotamiento: si SN-10 también muere por panel con esta escalera, no habrá otra escalera más larga ni vara rebajada como respuesta automática; tocará diagnóstico de legibilidad y población antes de otro diseño.

## Reparos que bloquean el APTO

### R1. La derivación desde el compromiso no impide la molienda de semilla

El prerregistro deriva la semilla de orden y las semillas de los libros del compromiso del ciclo, y usa la misma semilla del ciclo para la corrida medida. Eso no basta. Quien elige la semilla elige también su compromiso; puede probar semillas fuera de registro hasta obtener una escalera, unos libros o unos umbrales favorables y comprometer solo la elegida. Decir que la semilla de orden se deriva del compromiso no elimina la elección: la traslada un paso atrás.

El delta debe fijar una fuente de entropía no elegible tras ver sus efectos: fuente externa pública posterior a congelar catálogo y reglas, o procedimiento compartido y verificable con Eve, con secuencia y momento de revelado escritos. Debe separar las derivaciones de orden, libros y corrida medida, de modo que una sola semilla elegida no gobierne a la vez panel, examen y fenómeno. Debe decir qué ocurre si la fuente falla o no publica: espera o cierre según regla previa, nunca sorteo privado sustituto ni repetición hasta obtener un valor útil.

La fase P1 debe presentarse en el orden que haga comprobable esa secuencia: primero catálogo, reglas de identidad/elegibilidad/dominio, derivaciones y predicados congelados con sus huellas; después la entropía y los objetos derivados. Eve no debe recibir solo el resultado final y una afirmación de que nadie miró antes.

### R2. Identidad, endpoint, dominio y sustitución deben quedar cerrados

La elegibilidad exige identidad distinta y dominio por organización, pero no fija todavía la identidad operativa completa del juez. El delta debe exigir, para cada candidato, modelo canónico, versión o snapshot cuando exista, proveedor/endpoint que sirve, ruta de ejecución y parámetros completos de inferencia, idénticos en cualificación y juicio. Un enrutador dinámico no identificado no puede producir identidades nominales distintas ni cambiar de backend entre examen y juicio.

La regla de deduplicación de modelos subyacentes, alias, variantes y duplicados comerciales debe ser objetiva y publicarse en P1 antes de construir la escalera, con motivos reproducibles por exclusión. El dominio de fallo debe incluir organización del modelo y proveedor que sirve cuando sean distintos.

El tope de 2 titulares por dominio no basta si ambos suplentes comparten el dominio que puede caer. El delta debe fijar la regla de concentración del panel completo o, como mínimo, impedir que los dos suplentes sean del mismo dominio que ya tiene 2 titulares, y meter esa regla en `panel_exigible_ok`.

También debe fijar el orden de sustitución antes de llamar. Mi criterio: primero el suplente limpio y después el rescatado, y dentro de cada clase por orden de escalera. Si se elige otro orden, que quede escrito y justificado; no puede decidirse al constituir el panel.

### R3. Los libros nuevos necesitan equivalencia estructural y anti-selección

«Mismo generador y mismas clases de trampa» no garantiza instancias de dificultad comparable. El delta debe fijar antes de generar: versión y huella del generador, resolutor, prompt, reglas de material y anonimización; secuencia de derivación y máximo de instancias; predicados de aceptación; y métricas estructurales de equivalencia frente a los libros de SN-9, con rangos previos. Como mínimo deben constar por muerte cardinalidad del objeto, tamaños de bandeja y de conjunto asumido, número de promesas y señuelos, presencia efectiva de cada trampa, longitud del material y unicidad de la respuesta.

Se tomará la primera instancia que cumpla todos los predicados y se publicarán las descartadas con su causa. Mi revisión P1 sobre bytes puede rechazar por incumplimiento de predicados, integridad, anonimización o correspondencia con la verdad de terreno; no puede convertirse en una petición de regenerar porque un libro parezca más fácil o más difícil fuera de los rangos prefijados. Si los libros no cumplen, la preparación no abre o el diseño vuelve a revisión; no se remuestrea hasta que gusten.

### R4. El rescate debe ser más estrecho y clasificable sin verdad de terreno

El diseño permite un rescate por libro, es decir, hasta dos rescates para el mismo candidato. Eso es más ancho que la condición de forma de GPT que la disposición dice adoptar. Para mantenerlo estrecho, el máximo debe ser **un rescate por candidato en toda la cualificación**. Si un candidato necesita rescate en ambos libros, no cualifica como rescatado; consta el resultado y sigue la escalera.

El delta debe definir T y V sobre la respuesta cruda del proveedor, sin consultar la verdad de terreno: qué campos prueban error de transporte, HTTP, timeout o ausencia de respuesta completada; qué cuenta como contenido vacío, incluidos espacios, solo razonamiento, truncamiento y `finish_reason`; y qué función o código congelado clasifica. Debe fijar mismo endpoint, prompt, temperatura, límites y parámetros; ninguna indicación al candidato de que falló; primera respuesta válida definitiva; ambos intentos íntegros en el registro. Un segundo incidente T/V no abre otro rescate.

### R5. Herencia normativa, humo P1 y publicación deben ser explícitos

El prerregistro dice heredar SN-9, pero no incorpora por referencia exacta todas las normas que seguirán gobernando: umbrales y forma del probe, sustitución R2 completa, taxonomía de veredictos, puertas, medición de cierre, publicación integral, tabla de incidentes y alcance frente a Certificación/génesis. El delta debe citar las piezas y huellas de SN-9 que gobiernan sin cambio y listar cualquier excepción. Si una norma no está heredada expresamente, no debe darse por supuesta en preparación.

El humo opcional de P1 debe tener consecuencias prefijadas. Si se hace, el modelo, el libro desechable, el coste y el resultado se publican; no puede cambiar libros, escalera, prompt ni parámetros salvo delta de fontanería declarado y revisado por Eve antes de P2. Si el humo revela un defecto que impide abrir, se dice qué puerta cierra y con qué efecto; «sin efecto de puerta» no puede significar que un fallo grave se ignore ni que un éxito se use como cualificación encubierta.

La publicación de cierre debe incluir, además de lo ya listado en §3.8, el historial de la cadena hasta SN-10 con sus cierres, para que una eventual superación no se presente como si fuera el primer intento. Esto no decide ahora réplica ni longitud máxima de la familia; impide que el resultado se lea fuera de su serie.

## Alcance del delta pedido

El delta debe tocar diseño/prerregistro y, si hace falta, la disposición solo para corregir la adopción de condiciones que no se adoptaron enteras. No debe cambiar mecanismo, vara 5/6, banquillo 6+2, libros nuevos 6/6, tamaño de escalera, parada por roles ni cláusula de agotamiento sin decirlo como cambio de fondo y volver a revisión completa.

Cuando llegue el delta con manifiesto y raíz nuevos, reviso los diffs sobre bytes y fallo sobre esa raíz. Hasta entonces no hay APTO de diseño de PR-SN-10 y no debe abrirse P1 como si lo hubiera.
