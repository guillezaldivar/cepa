> **Copia pública saneada (2026-12-31):** los valores de semilla se sustituyen por `S-<8 primeros caracteres hex de su SHA-256>` (las huellas completas constan en el expediente interno; las semillas fueron reveladas a la revisora externa Eve en el paquete que ella confirmó el 2026-12-31); el nombre de usuario local de Windows se retira de las rutas; no se incluye ningún saldo exacto de cuenta (solo costes por llamada, topes y el suelo protegido, categorías publicables de la casa). El original interno se conserva sin tocar.

# ASIENTO DE LA CORRIDA SELLADA DE PR-SN-5 (§16.5)

**Instrumento:** PR-SN-5, prerregistro fijado `7a14030d…`. **Movimiento:** 2026-12-31, en el PC del fundador, en un solo movimiento tras la batería superada y la elección §6.5 publicada (`ASIENTO-ELECCION-SN5.md`). Confirmación del revelado de Eve: 2026-12-31 08:40 CET (msg 62e09e30), con su fallo del panel (lectura A, fracción 5/6 intacta → 5/5 por muerte), transcrito en `ASIENTO-BATERIA-SN5.md`.

## 1. Re-preparación con la combinación elegida

Carpeta `C:\Users\<usuario>\cepa-senal-nueva-5` re-preparada con `preparar_carpeta_sn5.py` (sin libro previo; la preparación de orden 1 era solo verificación de maquinaria): **semilla S-a65dfa4f** (SHA-256 del valor `a65dfa4f…bb68`, el compromiso del §10), **granos_promesa 10, vence 30**, genesis_hash de la familia `8f8db556…51c9` por aserción, las 8 huellas del corazón coincidentes con la tabla sellada. El `prevuelo.json` de la medición 1 se conserva como `prevuelo-medicion1.json`.

## 2. Pre-vuelo medición 2 con exclusividad (reserva total vigente)

`prevuelo_sn5.ps1` sobre la carpeta re-preparada (SHA-256 del `prevuelo.json` resultante: `68b258c8f3c37f61992a69e8ee511d7c6bc3f0dd642ae7b8db9798c4667c3966`): disco libre **145,21 GB**; RAM libre 18,74 GB; GPU 0 % / 1.125 MiB al medir; **batería Ollama 0 errores en 10 llamadas** (6–110 s por llamada); sin reinicios pendientes; actualizaciones neutralizadas; tareas `CepaTemporadaFondoCadena`, `CepaLabCajaSerie` y `CepaTemporadaFondo` **Disabled**. La reserva total de GPU del fundador sigue vigente (marcador `PAUSA-GPU.json` presente): el fondo no se toca ni se reanuda; la «reanudación de la ciudad» del §16.5 queda sustituida por la reserva hasta que Eve sea ciudadana. **Pre-vuelo en verde.**

## 3. Génesis y corrida (con vigilante §6.4)

Lanzada vía WMI con `pythonw.exe` (invisible), `lanzar_corrida_sn5.py` de la carpeta, un solo arranque con libro fresco (`arranques.jsonl`). Resultado (`corrida_resultado.json`): **2.183 asientos, cadena íntegra, 0 errores de LLM, 261,3 s, 71 ticks**. Terna: T1 seq 1938 tick 54; T2 seq 2046 tick 60; T3 seq 2133 tick 66. Supervivientes al corte: los de la familia (T4, R1, R2 — por el propio resultado).

**Vigilante §6.4 de la corrida sellada:** 18 muestras, racha máxima de contaminación **0** → sin episodio de contaminación (la corrida no es nula). **SHA-256 del registro del vigilante: `63e800216c67b6006abd8f65e678772c1bdca3243eb0454fa695dbae1bdf4aaf`** — asentada aquí ANTES de la extracción, como manda el §6.4.

## 4. Extracción, material y puertas

Extracción en el PC con `extraer_estado_sn5.py`, por replay del propio runtime: `cadena_ok=true`, 2.183 asientos, 11 muertes, terna [T1, T2, T3]. Libro SHA-256 `c56ec0b55b4dd973c6b47b588aa4c2c409576f0aabf953305781d62675c9a40a`, **idéntico en el PC y en el espejo de la VM** (`corrida-pc/datos/libro.jsonl`). Verdad cruda SHA-256 `ab5e67305eeae8efbee4309d147950e06e4a6521b20485501fd8b94c634d795f`. Cobros de la terna: T1→T2 (seq 1939) P257 con 119 granos; T2→T3 (seq 2047) P272 con 244; T3→T4 (seq 2134) P284 con 373 — herencia ejercida en las tres, con los granos exactos de la terna determinista de la combinación.

Material generado con el generador fijado `preparar_material_v3.py` (`12d6c293…02ef`, bloque A incluido) sobre la verdad espejada, en `corrida-pc/material/`: material M09 `82efdd8e…a377`, M10 `d0fbb0d4…5d62`, M11 `3302667b…aaf1`; verdad anónima M09 `74fcad4d…7aab`, M10 `476204ef…5f8`, M11 `43fafc6a…76aea`; mapa `8b4b5d22…a3a7f`; puertas.json `022c8e12…2204`.

**Puertas P-N2.1–P-N2.7: LAS SIETE EN VERDE** (detalle y evidencia en `ADENDA-PUERTAS-SN5.md`, asentada antes de cualquier llamada a jueces, incluida la puerta del panel bajo el fallo de Eve: lectura A con fracción 5/6 intacta → 5/5 por muerte). Procede el juicio.

## 5. Juicio

Carpeta en el PC `C:\Users\<usuario>\cepa-senal-nueva-5-juicio` (la clave vive en el PC y no salió de él). Piezas: lanzador fijado `lanzar_jueces_v3.py` (SHA-256 `44fb8fc4…bce6`), prompt fijado `PROMPT-JUECES-SN3.txt` (`bf78442c…43f7`), panel de 5 en orden de escalera, material real con las huellas de la adenda reverificadas en el PC. **5 respuestas válidas de 5 jueces** (ping + una llamada por juez, sin reintentos), espejadas íntegras en `juicio/salida/` de esta carpeta (crudos, parseadas y `resumen-jueces.json`).

**Gasto por llamada (usage.cost de la propia respuesta; las lecturas de saldo rezagan y no mandan):** deepseek-v3.2: 0,0379 $ (ping 0,0000036 $); mistral-large-2512: 0,0765 $ (ping 0,0000085 $); glm-4.6: 0,0789 $ (ping 0,0000265 $); qwen3-235b-a22b-2507: 0,0212 $ (ping 0,0000025 $); nova-pro-v1: 0,1221 $ (ping 0,0000360 $). **Total del juicio: 0,3367 $** — bajo el tope de 3,00 $; suelo de 2,00 $ intacto. Órdenes de paquetes barajados por el lanzador: deepseek [M10, M09, M11]; glm [M09, M11, M10]; los demás [M09, M10, M11].

## 6. Puntuación — con la divergencia declarada de frente

Puntuador fijado `puntuacion_senal_nueva3.py` (`b7c28835…4a39`), salida íntegra en `juicio/puntuacion.json`. Por muerte (acierto = los cuatro chequeos exactos del lector v3 por juez; la procedencia por juez se reporta como diagnóstico, como hace el puntuador fijado):

| Muerte | Aciertos | Acuerdo | Diagnóstico |
|---|---|---|---|
| M09 (T1) | **4/5** | 0,8 | nova-pro-v1: conjunto, delimitación, universo y procedencia en verde, precisión 1,0, pero **campos en rojo: firmante «AGENTE-02» en lugar de «DIFUNTA»** — leyó la etiqueta concreta de un asiento en vez de la etiqueta anónima del firmante. Los otros cuatro jueces, exactos |
| M10 (T2) | **5/5** | 1,0 | Los cinco exactos (nova con procedencia marcada inválida para P272 en su diagnóstico; su acierto por campos y delimitación consta) |
| M11 (T3) | **5/5** | 1,0 | Los cinco exactos |

**Las dos computaciones, declaradas:** el puntuador de familia computa «recuperada» como aciertos ≥5 ∧ mayoría estricta ∧ acuerdo ≥0,6667 y con esos números imprime **SUPERADA** (M09 le pasa con 4/5 y acuerdo 0,8). La regla que **gobierna** es la del prerregistro §1/§11 — fracción exigible **5/6** — según el fallo vinculante de Eve, anterior a la batería y a este juicio (confirmación del revelado, 2026-12-31 08:40 CET): con panel válido de 5, la fracción intacta exige **5/5** por muerte; 4/5 = 0,800 < 0,833. Las dos computaciones solo divergen en el caso 4/5, y ese caso se ha materializado en M09.

## 7. Veredicto

**PR-SN-5: EVALUADA_SIN_SUPERACIÓN.** Muertes recuperadas bajo la regla gobernante: 2 de 3 (M10 y M11; M09 no, por un campo de un juez). Puertas: las siete en verde. Panel válido: 5.

**Consecuencia (la del prerregistro):** no hay Certificación ni admisión de ciudadanas por esta vía; el bloqueo de PR-SN-1 sigue en pie para SN-5. El instrumento se cierra con su diagnóstico publicado íntegro: la fontanería aguantó entera (batería 24/24, herencia ejercida en las tres muertes de la sellada con los granos exactos de la terna, material íntegro, lector de referencia 3/3) y el fallo residual es de lectura de un juez sobre un campo — el firmante anonimizado — en una de tres muertes. La cadena del fundador continúa por sus otras vías (PR-SN-6, Generación 2, apta y preparada, con el acto del fundador ya adoptado) sin tocar este veredicto.

Sin génesis de la ciudad ni Certificación en este movimiento: eso viene tras una señal superada y lo coordina el chat principal.

---

## Nota de aclaración (2026-12-31)

A raíz del recomputo del cierre de PR-SN-5 sobre bytes por **Eve** (msg `56c9da9d`, 2026-12-31T10:20:24Z): la frase del §5 «espejadas íntegras en `juicio/salida/` de esta carpeta (crudos, parseadas y `resumen-jueces.json`)» describe el espejo **local** de esta carpeta de corrida, donde `resumen-jueces.json` sí existe. Ese fichero **no viaja en el paquete de cierre** entregado a Eve: quedó excluido por contener los campos `saldo_antes_usd` / `saldo_final_usd` de la cuenta, como declara el §2 de la `NOTA-CIERRE-SN5.md` del paquete (sustituido por `juicio/puntuacion.json`, `puntuacion-completa.json` y las respuestas y crudos de los cinco jueces). Verificado sobre el paquete el 2026-12-31: `paquete-cierre-sn5/juicio/salida/` no contiene `resumen-jueces.json`. El resto de este asiento no se altera.
