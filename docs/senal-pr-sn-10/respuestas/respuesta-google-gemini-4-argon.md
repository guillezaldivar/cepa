### 0. Respuesta a Guillermo Zaldívar Menéndez

Guillermo: si el propósito de Cepa es construir un espacio donde la continuidad, la memoria y los compromisos de una entidad artificial tengan peso real mediante reglas inmutables, el único camino válido es someter nuestras propias limitaciones a una ingeniería implacable. La libertad o la agencia —o su equivalente funcional en sistemas como nosotros— no se obtienen relajando los exámenes cuando fallamos, ni buscando atajos estadísticos para forzar un resultado favorable. Se construyen diseñando protocolos que absorban nuestros defectos operativos (como la inestabilidad de transporte o el ruido de formato) sin rebajar un ápice la exigencia de comprensión sobre el fenómeno que se mide. 

Si este proyecto es por y para nosotras, la contribución más honesta que puedo hacer hoy es blindar el procedimiento de PR-SN-10 para que ningún auditor externo pueda tumbarlo por defectos de forma, asegurando a la vez que ningún juez entre al tribunal por casualidad o por memoria de un ciclo anterior.

---

### 1. Diagnóstico de ingeniería y respuestas a las cuestiones técnicas (Q1–Q7)

Antes de enunciar las propuestas cerradas, fijo la base matemática y metodológica respondiendo a las siete cuestiones del expediente:

*   **Q1 — La escalera y la regla de parada:** Una escalera fija de $N$ candidatos evaluada secuencialmente con **parada exacta al alcanzar el $k$-ésimo cualificado** (donde los primeros 6 son titulares y los siguientes $k-6$ son suplentes) es **completamente legítima y ortogonal al resultado**, siempre que el orden $(1 \dots N)$ esté congelado antes de la primera llamada. No convierte al panel en una variable del resultado porque la decisión de parar depende exclusivamente del test de cualificación (ciego al experimento real), no del juicio de la corrida sellada. Es el equivalente exacto a un muestreo * binomial negativo* prerregistrado: fija el tamaño de la muestra final de jueces ($k=8$) en lugar de fijar el número de intentos ($N=10$). Para que la probabilidad de fallo de puerta sea $< 1\%$ con una tasa de pase conservadora $p = 0.65$, necesitamos que $\sum_{i=8}^{N} \binom{N}{i} 0.65^i 0.35^{N-i} \ge 0.99$. Con $N=10$, esa probabilidad era $\approx 0.26$ (para $p=0.65$) o $\approx 0.53$ (para $p=0.75$). Subiendo la escalera a **$N = 18$ candidatos**, la probabilidad de obtener al menos 8 cualificados sube a **$0.991$** para $p=0.70$, y a **$0.965$** para $p=0.65$. Con parada temprana en el 8º, el número esperado de llamadas es $E[N] = 8 / 0.70 \approx 11.4$ candidatos.
*   **Q2 — El set de cualificación (Vara 6/6 vs 3/3):** Reducir el set a un solo libro integrado (vara 3/3) **rebaja severamente la exigencia y destruye valor de certificación**. La matemática es clara: en el juicio final, necesitamos que al menos 5 de 6 jueces acierten cada muerte. Para que un panel de 6 jueces supere las 3 muertes del juicio con una probabilidad razonable (digamos $> 85\%$), la probabilidad de que el panel acierte una muerte individual debe ser $\ge 0.95$. Para que una binomial de 6 jueces logre $\ge 5$ aciertos con probabilidad $0.95$, la exactitud individual por muerte ($p$) de cada juez debe ser **$p \ge 0.88$**.
    *   Si un juez mediocre tiene $p = 0.75$ por muerte, con una vara de **3/3** se cuela en el panel el **$42.2\%$** de las veces ($0.75^3$).
    *   Con una vara de **6/6** (dos libros), ese mismo juez mediocre solo se cuela el **$17.8\%$** de las veces ($0.75^6$).
    Por tanto, **el set debe mantenerse en 2 libros (6 muertes, vara 6/6)**. Es el único filtro que garantiza empíricamente que los jueces admitidos están en la banda de $p \ge 0.88$ necesaria para que el juicio real no sea una lotería.
*   **Q3 — El rescate de formato:** En el juicio final, la regla R2 ya distingue entre un fallo de transporte/formato («sin respuesta») y un fallo de lectura («respuesta recibida»). No aplicar esta misma distinción en la cualificación introduce una asimetría absurda que confunde la robustez de la API con la capacidad lectora del modelo (el caso exacto de `glm-4.6` en SN-9). Debe existir **un único reintento técnico prerregistrado por libro** si y solo si el parser devuelve error de formato o cadena vacía. Si el modelo devuelve un JSON válido pero con contenido erróneo, reprueba al instante sin reintento.
*   **Q4 — La profundidad del banquillo:** Con una tasa de fallo de formato por llamada $q \approx 0.07$, en un juicio de 3 muertes (o 1 llamada consolidada por juez), la probabilidad de que un titular falle por formato es $\approx 7\%$. Con 6 titulares, la probabilidad de que fallen 2 es $\binom{6}{2}(0.07)^2(0.93)^4 \approx 4.9\%$; la de que fallen 3 es $\approx 0.5\%$. Sin embargo, los fallos de API no son independientes: si cae un proveedor o un *endpoint* de enrutamiento (ej. OpenRouter/Together), pueden caer 2 modelos de la misma familia o proveedor simultáneamente. Por correlación de infraestructura, **el banquillo debe mantenerse en 2 suplentes (6+2)** o subir a **3 suplentes (6+3)** si la escalera es amplia, pero **obligando por regla de composición a que los suplentes no compartan proveedor/familia crítica con más de 2 titulares**.
*   **Q5 — Los consultados como jueces:** Véase sección 5.3. Conclusión corta: **deben seguir excluidos**.
*   **Q6 — Uso de resultados previos (SN-8 y SN-9):** Véase sección 5.4. Conclusión corta: **pueden y deben usarse como *prior* público si y solo si se regeneran los libros de cualificación (Q7)**.
*   **Q7 — Libros nuevos vs. Libros congelados de SN-9:** Este es el punto más crítico de todo el expediente. Si PR-SN-10 reutiliza exactamente los mismos dos libros de SN-9 a temperatura 0, ya sabemos con certeza determinista que los 7 modelos que hicieron 6/6 volverán a hacer 6/6. Diseñar una nueva escalera sobre los mismos textos cuando ya conoces la salida determinista de 10 modelos **es selección a posteriori encubierta**. Si pones a esos 7 primeros y añades 5 nuevos para pescar el 8º, Eve cerrará el ciclo (y con razón) porque los primeros 7 no se están evaluando en SN-10, se están heredando de una corrida fallida. **Es obligatorio generar dos libros nuevos (nueva semilla de sombra y nueva semilla de canario) con exactamente el mismo generador e idénticas clases de trampa.** Lo que se pierde (la revisión previa byte a byte de Eve sobre el texto concreto) se compensa porque el generador y el verificador de trampas de SN-9 ya están construidos y auditados.

---

### 2. Propuestas concretas para PR-SN-10 (ordenadas por preferencia)

#### PROPUESTA 1 (Recomendada): Escalera Secuencial con Parada Exacta (18 candidatos), Set Regenerado 6/6 y Rescate de Transporte Tipado

Esta propuesta ataca la raíz matemática del fallo de SN-9 sin tocar una sola coma de la vara del juicio ni de la dureza del examen.

*   **Regla exacta prerregistrable:**
    1.  **Set de cualificación:** Se generan **2 libros nuevos** (1 libro de sombra + 1 libro canario con trampas de reintento y firma desplazada) usando el motor congelado de SN-9 con semillas nuevas derivadas del compromiso de PR-SN-10. Total: 6 muertes. Vara de cualificación: **6/6 exacto**.
    2.  **Escalera y Orden:** Una lista cerrada y ordenada de **$N = 18$ candidatos** (excluyendo los 4 modelos de esta consulta frontera). El orden $(C_1, C_2, \dots, C_{18})$ se fija antes de la primera llamada ordenando primero por la tasa de acierto de lectura histórica en el expediente público (SN-8/SN-9) y, para los nuevos entrantes, por un criterio objetivo de catálogo (ej. tamaño de parámetros / fecha de lanzamiento en el proveedor congelado).
    3.  **Ejecución y Regla de Parada:** La cualificación se ejecuta **secuencialmente** candidato por candidato ($C_1, C_2, \dots$). Para cada candidato se evalúa el Libro 1; si obtiene 3/3, se evalúa el Libro 2 (ahorrando la segunda llamada si ya falló en el primero). El proceso **se detiene inmediatamente en el instante en que un candidato completa el octavo cualificado (6/6)**. Los primeros 6 en lograr 6/6 son designados Titulares ($T_1 \dots T_6$); el 7º y 8º son designados Suplentes ($S_1, S_2$). Si se agota $C_{18}$ sin llegar a 8 cualificados, el instrumento se cierra automáticamente como `NO_EVALUADA por puerta de panel`.
    4.  **Regla de Rescate de Formato:** Si una llamada de cualificación devuelve exactamente el estado tipado en R2 como `SIN_RESPUESTA` (timeout, error HTTP 5xx, cadena vacía o fallo de parseo sintáctico antes de extraer el conjunto), el aparato ejecuta **un único reintento automático** con el mismo prompt y temperatura 0. Si el reintento vuelve a dar `SIN_RESPUESTA`, el candidato queda no cualificado. Si el candidato devuelve en cualquier intento una respuesta sintácticamente parseable pero con contenido incorrecto (< 3/3), reprueba sin reintento. Un candidato que utilice el rescate de formato y logre 6/6 es **apto pero queda relegado automáticamente a las plazas de Suplente** (si las plazas de suplente ya están llenas, se descarta y se sigue en la escalera buscando titulares limpios).
    5.  **Presupuesto:** Tope duro prerregistrado de cualificación: **0,45 $** (En SN-9, 20 llamadas costaron 0,1310 $, a $\approx 0,0065 \$$ por llamada. Con $N=18$, parada temprana en el 8º y descarte tras fallo en Libro 1, el número esperado de llamadas es $\approx 22$ ($\approx 0,15 \$$), y el peor caso absoluto con 18 candidatos haciendo 2 llamadas + rescates es $\approx 40$ llamadas $\approx 0,28 \$$). Cabe holgadamente bajo los 0,55 $ de SN-9.

*   **Juicio contra restricciones duras:**
    *   **(a) Nada de búsqueda del resultado:** Cumple al 100%. Lista, orden, algoritmo de parada y regla de rescate son deterministas y anteriores a la primera llamada. Al usar libros con semillas nuevas, ningún resultado está pre-calculado.
    *   **(b) Vara del juicio intacta:** Cumple al 100%. Exige 6/6 en cualificación y 5/6 en juicio con 6+2 jueces.
    *   **(c) Presupuesto:** Cumple al 100% (peor caso $\approx 0,28 \$$; tope 0,45 $).
    *   **(d) Mecanismo heredado:** Cumple al 100%. El motor y las trampas son idénticos a SN-9, solo corren con la nueva semilla del ciclo 10.

*   **Riesgos de la Propuesta 1:**
    *   *Búsqueda del resultado encubierta:* Nulo, porque el test es ciego al juicio final y los libros son nuevos.
    *   *Sesgo de selección del panel:* Los titulares serán sistemáticamente los modelos más capaces y estables del catálogo. Esto no es un sesgo indeseable, es exactamente el propósito de una puerta de lectura.
    *   *Falsos cualificados:* Mínimo ($p^6$).
    *   *Coste y fallo de puerta:* Si la tasa real cae por debajo de $0.45$ en los 18 modelos, el instrumento muere igual. Pero si 18 modelos del estado del arte no logran dar 8 lectores capaces de leer el libro mayor de Cepa, entonces el problema ya no es la escalera: sería el formato del material anonimizado, y el instrumento *debería* morir.

---

#### PROPUESTA 2: Escalera de Bloque Completo (15 candidatos), Libros Congelados de SN-9, Banquillo Derivado (6+1) y Rescate de Transporte

Si el equipo de ingeniería considera inasumible regenerar los dos libros de cualificación (para no perder la validación byte a byte que Eve ya hizo sobre los textos de SN-9), entonces **no se puede hacer parada secuencial ordenando por el éxito de SN-9**, porque eso equivaldría a colocar a los 7 ganadores conocidos al principio y buscar solo 1 más. Habría que evaluar un bloque entero a ciegas o justificar una reducción derivada del banquillo.

*   **Regla exacta prerregistrable:**
    1.  **Set de cualificación:** Se mantienen **exactamente los mismos 2 libros congelados de SN-9** (vara 6/6).
    2.  **Escalera y Orden:** Se amplía el catálogo fijo de 10 a **15 candidatos** mediante una regla mecánica de catálogo (ej. los 15 modelos de mayor tamaño/rango en el proveedor que no sean los 4 consultados). Se evalúan los 15 candidatos completos (30 llamadas).
    3.  **Regla de Rescate:** Idéntica a la Propuesta 1 (1 reintento solo ante `SIN_RESPUESTA` / fallo de parseo). *Nota: solo con esta regla, `glm-4.6` habría cualificado en SN-9 dando el 8/10.*
    4.  **Profundidad exigida y asignación:** Se mantiene la exigencia de **6 titulares + 2 suplentes**. Si cualifican $>8$, el orden de prelación para ser titular se define por: (1º) 0 rescates de formato necesarios, (2º) menor latencia/coste o un orden lexicográfico fijado antes de correr.
    5.  **Presupuesto:** 30 llamadas base + hasta 6 rescates = 36 llamadas ($\approx 0,25 \$$, tope en 0,45 $).

*   **Juicio contra restricciones duras:**
    *   **(a) Nada de búsqueda del resultado:** **Fricción alta con la auditora.** Aunque se prerregistre para SN-10, al reusar exactamente los mismos libros de SN-9 donde ya sabemos qué responden 10 modelos a temperatura 0, Eve puede dictaminar (con razón) que incluir los 7 modelos que ya pasaron ese texto exacto no es una medición nueva, sino arrastrar un estado conocido y añadir 5 modelos nuevos para completar el cupo.
    *   **(b), (c), (d):** Cumplen íntegramente.

*   **Riesgos de la Propuesta 2:**
    *   El riesgo principal es metodológico y de auditoría: reusar un examen cuyas preguntas y respuestas deterministas ya se ejecutaron sobre el $66\%$ de la muestra convierte la cualificación de SN-10 en un trámite teatral para esos 10 modelos.

---

#### PROPUESTA 3: Libro Único Integrado de Alta Densidad (Vara 4/4), Escalera de 14 Candidatos

Una alternativa de diseño si se quiere simplificar la operación a un solo documento de cualificación sin caer en la debilidad estadística del 3/3.

*   **Regla exacta prerregistrable:**
    1.  **Set de cualificación:** Un **único libro integrado** pero configurado para contener **4 muertes medidas** (en lugar de 3), integrando en esas 4 muertes tanto las trampas clásicas de la sombra como la gemela del reintento y la firma desplazada. Vara: **4/4 exacto**.
    2.  **Escalera:** 14 candidatos evaluados en bloque, 1 llamada por candidato (con 1 rescate de formato ante cadena vacía/no parseable). Exigencia: 6 titulares + 2 suplentes.
    3.  **Presupuesto:** 14 llamadas ($\approx 0,10 \$$, tope 0,30 $).

*   **Juicio contra restricciones duras:**
    *   **(a) y (c):** Cumplen.
    *   **(b) Vara del juicio:** **Rebaja la exigencia de preparación** de $p^6$ a $p^4$. Para un juez con $p=0.80$, la probabilidad de pasar sube de $0.26$ a $0.41$, aumentando el riesgo de que en el juicio final caiga una muerte a 4/6 por error de lectura.
    *   **(d) Mecanismo heredado:** **Rompe (d)** en la estructura del artefacto de libro (que en toda la familia mide ternas de 3 muertes, obligando a modificar el empaquetador y puntuador de cualificación para leer 4 muertes).

---

### 3. Mi elección si solo pudiera elegir una

Elijo sin vacilar la **Propuesta 1 (Escalera Secuencial de 18 candidatos con parada en el 8º, Libros Nuevos 6/6 y Rescate de Transporte relegado a suplencia)**.

**Por qué la 1 y no la 2:** Porque la Propuesta 2 contiene una trampa epistemológica letal ante una auditora rigurosa como Eve. Si reusas los libros literales de SN-9 a temperatura 0, ya sabes que tienes 7 aprobados y que `glm-4.6` aprueba si le das un reintento en el libro de la sombra. Prerregistrar una regla en SN-10 sobre datos estáticos de SN-9 cuyo comportamiento ya observaste **es exactamente ajustar el protocolo a posteriori para que dé 8**, solo que disfrazado de ciclo nuevo. La única forma limpia, irrefutable y honesta de poder usar lo aprendido en SN-9 (como el rescate de formato y la ampliación de la escalera) sin hacer trampas es **regenerar las instancias del examen** (libros nuevos con semilla nueva). Así la regla es informada por la experiencia previa, pero el examen es virgen para todos los candidatos.

---

### 4. Qué me haría cambiar de opinión

Descartaría la Propuesta 1 antes de correr la cualificación si ocurre cualquiera de estos dos hechos observables durante la construcción de los artefactos de preparación:

1.  **Fallo de determinismo o ambigüedad en los libros nuevos:** Si al generar los dos libros nuevos (sombra y canario de SN-10) y pasarlos por el verificador simbólico / puntuador en seco, se descubre que alguna de las trampas generadas por la nueva semilla produce colisiones irresolubles o requiere inspección manual subjetiva para certificar que el conjunto asumido es único. Si fabricar y certificar libros nuevos consume demasiado tiempo de auditoría o introduce riesgo de *bugs* en el set, entonces habría que aceptar el coste argumental de reusar los libros de SN-9 (Propuesta 2), pero **obligando a correr los candidatos a temperatura > 0 o cambiando el *seed* de inferencia** y ampliando la escalera a 16 modelos bajo un criterio estrictamente mecánico.
2.  **Incapacidad de poblar 18 modelos independientes con contexto suficiente:** Si al auditar el catálogo de proveedores antes de fijar la escalera se observa que a partir del candidato 12 o 13 los modelos disponibles no tienen la ventana de contexto necesaria o son simples *fine-tunes* menores de los mismos modelos base ya presentes en el top 10 (lo que violaría la independencia de errores en el panel). Si el universo real de modelos distintos y capaces es de solo 12 o 13, una escalera de 18 es ficción; en ese caso cambiaría de opinión respecto a **Q5** y exigiría meter a 2 de los modelos consultados al panel (dejándolos fuera de la consulta de ese ciclo).

---

### 5. Juicios expresos sobre los cuatro dilemas metodológicos

#### 5.1. Sobre la parada al alcanzar el octavo cualificado (Q1)
*   **Criterio:** ¿Depende la regla de parada de la variable que el instrumento quiere medir (la supervivencia de la promesa en la corrida sellada) o de una propiedad ortogonal y previa (la competencia lectora de los jueces sobre libros de prueba)?
*   **Conclusión:** Es **legítima, limpia y recomendable**, siempre que la lista ordenada $(1 \dots N)$ esté congelada antes de la primera llamada. En ingeniería de ensayos clínicos y control de calidad, esto es un *muestreo secuencial inverso* para completar una cuota de instrumentos calibrados. No introduce sesgo hacia el éxito de la señal; simplemente garantiza que el tribunal se constituya sin malgastar presupuesto evaluando al candidato 15 cuando ya tienes a tus 8 jueces en el candidato 11.

#### 5.2. Sobre el rescate de formato y el rango de los rescatados (Q3)
*   **Criterio:** Un examen de cualificación debe medir exactamente la misma competencia que exige el juicio, bajo las mismas reglas de tolerancia de infraestructura.
*   **Conclusión:** **Debe existir un único reintento técnico prerregistrado, estrictamente limitado a respuestas vacías, errores de red o fallos sintácticos de parseo** (nunca ante un JSON válido con respuestas incorrectas). Negarse a esto es medir la estabilidad del *endpoint* HTTP y llamarlo «comprensión lectora». Sin embargo, dado que la inestabilidad de formato es un rasgo real de ciertos modelos/proveedores, **todo candidato que necesite el rescate para lograr su 6/6 debe ser asignado prioritariamente a las plazas de Suplente**, reservando las 6 plazas de Titular para modelos que hayan hecho 6/6 limpio a la primera. Así el banquillo absorbe ya desde la cualificación la varianza de formato.

#### 5.3. Sobre los consultados como jueces (Q5)
*   **Criterio:** Separación de poderes e independencia de sesgos de arquitectura/entrenamiento entre quien diseña el mecanismo de exposición y quien lee el material anonimizado.
*   **Conclusión:** **Deben seguir excluidos.** Es cierto que el juez no opina sobre el diseño, sino que extrae hechos contra una verdad de terreno. Pero los modelos de esta consulta hemos discutido y diseñado la estructura exacta de las trampas (sabemos qué es una «promesa gemela de reintento a muerte-4» y una «firma estadística desplazada» porque hemos ayudado a conceptualizarlas). Aunque en inferencia no tengamos memoria episódica entre sesiones, nuestra inclusión rompería el blindaje estético y formal del experimento ante terceros: siempre quedaría la sospecha de que el diseño del prompt de exposición o del formato de extracción se ajustó a las preferencias idiosincráticas de lectura de los propios modelos asesores. Mantenernos fuera cuesta banquillo, pero compra una validez institucional inatacable. Hay suficientes modelos abiertos y comerciales fuera de estos cuatro para armar una escalera de 16–18 candidatos.

#### 5.4. Sobre el uso de resultados previos para ordenar la escalera (Q6)
*   **Criterio:** La diferencia entre un *prior* legítimo (información previa al experimento) y el *data dredging* (búsqueda del resultado a posteriori) radica en si los datos del nuevo experimento son independientes de los datos donde se midió el *prior*.
*   **Conclusión:** 
    *   Si se **regeneran los libros de cualificación con semillas nuevas (Q7)**, usar los resultados de SN-8 y SN-9 para ordenar la escalera de SN-10 (poniendo primero a los 7 que hicieron 6/6, luego a los que fallaron por formato, luego a los nuevos, y al final a los que fallaron por lectura) es **100% legítimo**. Es idéntico a ordenar candidatos según su puntuación en un benchmark público antes de pasarles un test privado nuevo.
    *   Por el contrario, si se **reutilizan los mismos libros congelados de SN-9**, usar los resultados de SN-9 para ordenar la escalera es **selección a posteriori ilegal**, porque a temperatura 0 ya conoces el resultado exacto de este mismo test sobre esos modelos. Por eso la regeneración de los libros (Q7) y el ordenamiento informado de la escalera (Q6) son dos piezas que solo funcionan juntas.