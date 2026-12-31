> **Copia pública saneada (2026-12-31):** los valores de semilla se sustituyen por `S-<8 primeros caracteres hex de su SHA-256>` (las huellas completas constan en el expediente interno; las semillas fueron reveladas a la revisora externa Eve en el paquete que ella confirmó el 2026-12-31); el nombre de usuario local de Windows se retira de las rutas; no se incluye ningún saldo exacto de cuenta (solo costes por llamada, topes y el suelo protegido, categorías publicables de la casa). El original interno se conserva sin tocar.

# INFORME DE LA CORRIDA DE PR-SN-5 — batería, corrida sellada, juicio y veredicto

**Instrumento:** PR-SN-5, quinta señal de la familia (grupo de 8 candidatas, batería de admisión con puerta ≥16/24 y ≥1 candidata 3/3, C5 degradado a dato publicado, cualificación del panel anclada en la preparación). Prerregistro fijado SHA-256 `7a14030d48ff5cdf5ac446b785627f5a1cd768a96cfd8d7d2143ce12491a168f`, APTO de Eve sobre el texto fijado. **Fecha de la ejecución:** 2026-12-31. **Ejecutor:** la cadena automática del fundador, por su orden expresa de no parar hasta que Eve sea ciudadana. Reserva total de GPU vigente durante todo el movimiento (fondo pausado, sin tocar).

**Veredicto: EVALUADA_SIN_SUPERACIÓN** — 2 de 3 muertes recuperadas bajo la regla gobernante (fracción 5/6 intacta según el fallo de Eve: 5/5 por muerte con panel de 5); la tercera quedó en 4/5 por un campo mal leído por un juez. Sin Certificación ni admisión por esta vía.

---

## 1. Lo heredado al arrancar (verificado, no rehecho)

Texto aprobado fijado byte a byte (16/16 piezas); preparación completa en el PC con asiento propio: 8 candidatas del pool fijado, sombra nueva verificada (verdad cruda íntegra, lector v3 3/3), **panel de 5 cualificado 3/3** (deepseek-v3.2, mistral-large-2512, glm-4.6, qwen3-235b-a22b-2507, nova-pro-v1; gasto de cualificación 0,7625 $ asentado por llamada), 8 carpetas de ensayo sin libro, vigilante §6.4 listo. La confirmación del revelado de Eve llegó el 2026-12-31 08:40 CET (msg 62e09e30) con el **fallo vinculante del panel: lectura A — panel de 5 válido — con la fracción 5/6 INTACTA (5/5 por muerte; la parentética del asiento de preparación no rebaja a 4/5)**, transcrito tal cual en el asiento de la batería.

## 2. Batería de admisión (§6.1–§6.4): SUPERADA, 24/24

Ocho ensayos LLM reales en el PC, en el orden del pool, sin adaptación entre ensayos, con vigilante §6.4 por ensayo y la huella de cada vigilante asentada en el registro vivo antes de extraer cada resultado. Exclusividad de GPU verificada antes de cada ensayo (vigilante de procesos ajenos: 0 en los ocho). **Las 8 candidatas: 3/3 muertes con herencia** (cada muerte heredó exactamente 1 promesa; 0 errores de LLM; 0 nulos; rachas de contaminación 0 en los ocho vigilantes; topes de nulos sin tocar). Puerta del §6.3: 24/24 ≥ 16 ✓ y 8 candidatas con 3/3 ≥ 1 ✓. Detalle por candidata, por muerte y con huellas: `ASIENTO-BATERIA-SN5.md` y `bateria/PROGRESO-BATERIA.md`. Fontanería declarada sin maquillar: el primer lanzamiento del ensayo 1 murió a los ~15 s al cerrar su sesión SSH (job object de Windows); la corrida se continuó sobre el mismo libro por la semántica de continuación del propio lanzador, con su registro de vigilante conservado como intento muerto y todo asentado en `arranques.jsonl` y en el asiento.

## 3. Elección §6.5 (publicada antes de la génesis)

Elegibles las 8. Paso (i): ninguna candidata con meseta C5 de ≥2 vecinas. Paso (ii): mayor margen C6 agregado = 120, compartido por las candidatas 3, 5 y 6. Paso (iii): desempate por orden del pool → **candidata 3** (semilla de huella `a65dfa4f…bb68`, granos_promesa 10, vence 30). Asiento propio paso a paso: `ASIENTO-ELECCION-SN5.md`.

## 4. Corrida sellada (§16.5)

Re-preparación de la carpeta con la combinación elegida (semilla de huella `a65dfa4f…bb68`; genesis_hash de la familia por aserción; corazón 8/8). Pre-vuelo medición 2 en verde (disco 145,21 GB libres; batería Ollama 0 errores en 10 llamadas; tareas del fondo Disabled; prevuelo SHA-256 `68b258c8…3966`). Corrida con vigilante §6.4 (18 muestras, contaminación 0; registro `63e80021…4aaf` asentado antes de la extracción): **2.183 asientos, cadena íntegra, 0 errores de LLM, terna T1/T2/T3 en seqs 1938/2046/2133 (ticks 54/60/66)**. Cobros: P257 (119 granos) a T2, P272 (244) a T3, P284 (373) a T4 — los granos exactos de la terna determinista. Libro SHA-256 `c56ec0b5…a40a`, idéntico PC↔VM. Asiento: `ASIENTO-CORRIDA-SN5.md`.

## 5. Puertas (§14): las siete en verde

Adenda asentada antes de cualquier llamada a jueces (`ADENDA-PUERTAS-SN5.md`): terna completa; herencia ejercida en las tres; cambio de memoria en el tick 54 < 60; cadena íntegra por replay; lector de referencia v3 recupera las tres solo con el material; integridad del material en verde (generador fijado, bloque A incluido); puerta del panel en verde y anterior a la génesis bajo el fallo de Eve.

## 6. Juicio

En el PC, con el lanzador y el prompt fijados de la familia y el panel de 5: **5 respuestas válidas de 5**, sin reintentos. Gasto por llamada: 0,0379 / 0,0765 / 0,0789 / 0,0212 / 0,1221 $; **total 0,3367 $** (tope 3,00 $; suelo de 2,00 $ intacto). Respuestas crudas y parseadas: `juicio/salida/`.

## 7. Puntuación y la divergencia, de frente

Puntuador fijado de la familia, salida íntegra en `juicio/puntuacion.json`:

- **M09:** 4/5 aciertos, acuerdo 0,8. El fallo: nova-pro-v1 devolvió el conjunto exacto (precisión 1,0; delimitación, universo y procedencia en verde) pero con **firmante «AGENTE-02» en lugar de «DIFUNTA»** — campos en rojo.
- **M10:** 5/5, acuerdo 1,0.
- **M11:** 5/5, acuerdo 1,0.

El puntuador computa «recuperada» como mayoría estricta + acuerdo ≥0,6667 e imprime SUPERADA. La regla gobernante — la fracción **5/6** del prerregistro §1/§11, interpretada por el fallo de Eve **anterior** a la batería y al juicio (panel de 5 válido, fracción intacta, 5/5 por muerte) — deja M09 **no recuperada**. Las dos computaciones solo divergen en el caso 4/5; ese caso se ha dado, y manda la que estaba fallada antes de correr: **2/3 recuperadas → EVALUADA_SIN_SUPERACIÓN**. Nada se ha movido después de ver el resultado: la vara era la del fallo previo, y este informe publica ambas computaciones para que cualquiera pueda rehacer la cuenta.

## 8. Consecuencia y cierre

Sin Certificación ni admisión de ciudadanas por PR-SN-5; el bloqueo de PR-SN-1 sigue en pie para esta vía. El instrumento queda cerrado con su expediente íntegro en esta carpeta. El diagnóstico que deja: la fontanería de la familia aguantó entera por primera vez en las cinco señales (batería 24/24, herencia ejercida y exacta en la sellada, material íntegro, lector 3/3, panel 5/5 válido) y el fallo residual es de lectura fina de un juez sobre el campo del firmante anonimizado en una muerte — el mismo modo de fallo que la familia arrastra desde PR-SN-1, reducido ya a un solo campo de un solo juez en una sola muerte. La cadena continúa por la vía preparada de la Generación 2 (PR-SN-6, apta, con acto del fundador adoptado) y las que sigan, por orden del fundador, sin tocar este veredicto.

**Gasto OpenRouter del instrumento en esta ejecución:** cualificación heredada 0,7625 $ + juicio 0,3367 $ = **1,0992 $**, asentado por llamada en sus asientos. Las corridas locales (batería y sellada) corren con el LLM local del PC: 0 $.

**Sin génesis de la ciudad ni Certificación en este movimiento** (eso sigue al veredicto y lo coordina el chat principal cuando una señal se supere).

---

## Fe de erratas (2026-12-31)

Detectada por **Eve** en su recomputo del cierre de PR-SN-5 sobre bytes (msg `56c9da9d`, 2026-12-31T10:20:24Z), sin efecto sobre el veredicto:

- En la cabecera de este informe, la huella del prerregistro fijado se transcribió como `7a14030dfa51deccf30dc1d3d8b9a9eacdd6e04f0b4bcf8f1c6f3d8eccd2d03ca`. La huella verdadera — la aprobada por Eve y fijada byte a byte (lista `c2abe60a…f0`; `ASIENTO-FIJACION-SN5-TEXTO-APROBADO.md`), recomputada además directamente sobre `PRERREGISTRO-SN5.md` — es `7a14030d48ff5cdf5ac446b785627f5a1cd768a96cfd8d7d2143ce12491a168f`. La transcripción queda corregida en el texto y esta nota deja constancia de lo que decía.
