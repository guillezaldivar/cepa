# PR-SN-12 — P1b: ESCALERA, VERIFICACIÓN §3.5, LIBROS Y PREDICADOS

**Instrumento:** PR-SN-12. **Fase:** P1b (paso 5 de la secuencia
del §5 del prerregistro gobernante). **Estado: paquete cerrado el
2027-01-01, a la espera de la revisión expresa de Eve (paso 6,
puerta R5). Sin esa revisión, ninguna llamada.**

Este paquete ejecuta lo que la preparación (raíz enmendada
`d0d2eaff6311b23fd486402790dc2557b57f17dc48266fb61bd0c607cf132a50`,
APTO ancla de Eve) dejó fijado para esta fase: la entropía desde
el ancla, las derivaciones, la escalera mecánica, la verificación
de las condiciones de apertura del §3.5 — con la recomputación de
la cota B desde el registro congelado — y los dos libros nuevos
con sus predicados estructurales. Todo lo asentado aquí es
recomputable desde las piezas que viajan y las de la preparación
ya aprobada; el runner `verificar_p1b_sn12.py` lo recomputa
entero desde este paquete.

## 1. El ancla y la entropía, ejecutados conforme a la regla

- **T_APTO = 2027-01-01T05:49:50Z** (unix 1798782590): el APTO
  expreso de Eve a la preparación completa enmendada nombrando
  su raíz `d0d2eaff…2a50`, marca gobernante registrada en la
  conversación de Eve (su mensaje
  `1cd6e0d9-23f0-53d9-9747-8ce03e1269fb`; el identificador
  `9b97ce2e` es el registro de nuestro lado, con la misma marca,
  y no gobierna). Irrevocable (§4.2).
- **Ronda gobernante 6778385**, identificada ejecutando la pieza
  aprobada `entropia_sn12.py` (`primera_ronda_desde(T_APTO)`):
  instante programado **2027-01-01T05:50:00Z** (unix 1798782600),
  diez segundos después del APTO — la misma ronda que Eve fijó
  al anclar (génesis 1595431050, periodo 30 s). La cadena de
  reservas queda fijada por la misma regla: R+1…R+30 = rondas
  6778386…6778415. Sin esperas de reloj: la espera residual fue
  la de la propia ronda.
- **E = `6d1ae999eaae51d3b8ef764e81133b17ecf21af105e97e1f358af6eab57c06d5`**
  (el `randomness` de la ronda 6778385 de la cadena drand fijada
  `8990e7a9aaed2ffed73dbd7092123d6f289930540d7651336225dc172e51b2ce`).
  Verificación: el registro público de la ronda coincide en
  **tres lecturas independientes** (`api.drand.sh`,
  `api2.drand.sh`, `api3.drand.sh`, byte a byte idénticas) y
  **SHA-256(firma de la ronda) = E**, recomputado. El registro
  viaja en la pieza `ronda-6778385-drand.json`.

## 2. Derivaciones (§4.3, literales `SN12-*`)

- `semilla_orden = 1700e0901e06376d49598e90566b49fefbea581d2169fea8fe244dac0871d9db`
- `semilla_libros = 40b5efbe8bc4755b9f81819bb88514986b245d5c1362059fcc23fc26f672ca1b`
- La `semilla_corrida` se derivó **en el PC del fundador**
  (pythonw invisible, vía el envoltorio SSH de la casa), donde
  S12 vive solo; la pieza de entropía ejecutada en el PC es byte
  a byte la gobernante (huella `6dfb43a6…1678`, verificada sobre
  la copia del PC antes de derivar). Su compromiso público es
  **`SHA-256(semilla_corrida) = d4514e92b7f5aeedc671f4a3125ae529dd2205e0d4672553893b2e8110b53481`**,
  publicable aquí sin revelar S12. El compromiso de S12
  recomputado en el PC coincide con el publicado en la
  preparación (`ee29930a333450223de92f7833f4953820b880180adb5959f1f06bc299925ea9`).
  S12 no salió del PC; la semilla de corrida no se publica. La
  salida del PC (solo compromisos públicos) viaja en la pieza
  `derivacion-pc-sn12.json`.

## 3. La escalera mecánica

Construida con la regla heredada (§3 del prerregistro gobernante,
corrección R3): dentro de cada dominio, orden por
SHA-256(`semilla_orden` ‖ "modelo" ‖ `id`) ascendente; dominios
por SHA-256(`semilla_orden` ‖ "dominio" ‖ `dominio`) ascendente;
construcción por rondas; primeros 20, sobre los 157 elegibles en
88 dominios del registro congelado
(`elegibilidad-delta2-resultado.json`, SHA-256
`4fd7adfc8922c1f0a67c6e3543bf192183b92067d569f6946bd81175e42709a3`,
la pieza de la preparación ya aprobada).

**Equivalencia demostrada, no declarada:** antes de construir la
escalera de SN-12, el constructor (`construir_escalera_sn12.py`)
reconstruyó la escalera ejecutada de SN-11 desde su
`semilla_orden` pública y la comparó candidato a candidato
(orden, dominio, ronda, proveedor, endpoint y ambos costes)
contra el registro asentado de su P1b: **reconstrucción exacta**,
con la suma recomputada 1,408111452 $ idéntica a la asentada. La
misma construcción, sin una línea distinta, produce la escalera
de SN-12.

La escalera completa, con el coste máximo por llamada y por
candidato de cada uno, va en la pieza
`escalera-y-verificacion-3-5-sn12.json`. Sus primeros puestos son
`inference-net/schematron-v2-turbo`, `mistralai/mistral-nemo`,
`deepseek/deepseek-v4-flash-vision-exp`,
`reflection/beam-1.0-501b-a23b` y `minimax/minimax-m3.1-flash`;
el candidato más caro de la escalera es
`xiaomi/mimo-v2.6-pro-ultraspeed` (0,47260575 $ por candidato).

## 4. Verificación de las condiciones de apertura (§3.5)

Comprobables sin ninguna llamada de cualificación; asentadas una
a una:

1. **§3.5.1 (≥ 18 elegibles distintos en la escalera):
   CUMPLIDA** — 20 distintos.
2. **§3.5.2 (peor caso de la escalera ≤ 4,50 $): CUMPLIDA** —
   la suma sobre los 20 candidatos de su coste máximo de
   cualificación ((2 llamadas + 1 rescate) × coste máximo por
   llamada con la cota completa) es **1,1818275645 $**. Como
   parte de la misma verificación se **recomputó B desde el
   registro congelado: B = 4,37852004 $**, idéntica a la del
   diseño, y se comprobó que el universo es el del diseño (la
   huella del registro casa y el censo recomputa 157 elegibles
   en 88 dominios): la escalera queda por debajo de la propia
   cota demostrada (1,1818275645 ≤ 4,37852004 ≤ 4,50). La puerta
   que cerró SN-11 no puede caer sobre este universo, y sobre
   esta escalera tampoco cae.
3. **§3.5.3 (libros + revisión expresa):** los dos libros nuevos
   existen, cumplen §3.4 y viajan en este paquete (§5 siguiente);
   su segunda mitad — la revisión expresa de Eve de esta fase —
   es el paso 6 de la secuencia y es lo que este paquete pide.
   Sin ella, ninguna llamada.
4. **§3.5.4 (secuencia de entropía completada conforme a su
   regla): CUMPLIDA** — preparación entregada a Eve antes del
   evento, E obtenida de la ronda gobernante y verificada contra
   la cadena fijada, derivaciones publicadas en este P1b (§§1–2).

## 5. Los dos libros nuevos y sus predicados estructurales (§3.4)

**Aparato:** el fijado en P1a §6 por huella (los generadores de
SN-9: `motor_corrida_sn9.py`, `gen2_sn9.py`, `libro_mayor.py`,
`demanda_sn9.py`, `correr_sombra_sn9.py`,
`correr_canario_presentacion_sn9.py`,
`registro_presentacion_sn9.py`, `preparar_material_sn9.py`,
`util_libro_sn9.py`, `puntuador_sn9.py`,
`lector_referencia_sn9.py`, `verificar_sn9.py`,
`verificar_sn9_segundo.py`, `PROMPT-JUECES-SN9.txt`,
`REGLAS-MATERIAL-SN9.md`, `jueces_sn9_comun.py`,
`terreno-sn9.json`). Las 17 huellas se verificaron contra la
tabla de P1a §6 antes de correr, sobre las copias oficiales de
la carpeta de preparación de SN-9 — incluida la del
`libro_mayor.py` original (`513652d0…cb9`) —: **todas casan**.
Ninguna pieza fijada se modificó; la instancia se inyecta en el
punto declarado por P1a §6 (`cfg["semilla_maestra"]`).

**Instancias:** la conversión gobernante (§4.3):
`semilla_instancia(semilla_libros, X, k)`. Se acepta la primera
instancia que cumple todos los predicados; cada intento queda
registrado en la pieza `libros-p1b-sn12.json`:

- **Libro A (patrón de la sombra de SN-9): instancia (A, 0)**,
  semilla maestra 3955620297. Un solo intento.
- **Libro B (patrón del libro de presentación de SN-9):
  instancia (B, 27)**, semilla maestra 553144566. Veintiocho
  intentos registrados: los rechazados caen, en su mayoría, por
  la bandeja de M10 no vacía (la terna del canario deja una
  promesa en la bandeja de la segunda muerte en la mayoría de
  las semillas) o por la longitud del material de M11 fuera de
  rango; ningún intento se maquilló ni se eligió a mano: la
  regla de aceptación es la congelada y el registro de intentos
  viaja entero.

**Validación previa de la lectura de la tabla:** antes de
buscar, el conductor (`generar_libros_sn12.py`) computó las
métricas y las clases de los dos libros oficiales de SN-9 con el
mismo código de medida y comprobó que reproducen exactamente los
rangos y los patrones que P1a §7 congela. La equivalencia de la
medida se demuestra sobre los libros medidos de SN-9, no se
declara.

**Predicados, medidos sobre los libros aceptados** (definiciones
mecánicas de P1a §7, implementadas por
`computar_metricas_sn9.py`):

| Métrica | Libro A (A, 0) | Libro B (B, 27) | Rango congelado |
|---|---|---|---|
| M09: conjunto asumido / bandeja / material (car.) | 4 / 8 / 10547 | 1 / 1 / 5949 | [1,4] / [1,8] / [5949,10547] |
| M10: conjunto asumido / bandeja / material (car.) | 0 / 0 / 6230 | 0 / 0 / 4857 | [0,0] / [0,0] / [4857,6230] |
| M11: conjunto asumido / bandeja / material (car.) | 1 / 4 / 5661 | 2 / 2 / 9409 | [1,2] / [2,4] / [5661,9409] |
| Promesas del libro | 19 | 44 | [19,44] |
| Señuelos del libro | 7 | 0 | [0,7] |
| Longitud total del prompt (car.) | 24392 | 22169 | [22169,24392] |

**Patrones de clases de trampa: exactos en ambos libros**,
muerte a muerte — el libro A reproduce el patrón del libro de la
sombra de SN-9 (en M09: demanda tomada en reintento, gemela
ordinaria en bandeja sin asumir, firma desplazada por renovación
tras la toma, asunción inválida por no designada y señuelos en
bandeja; en M11: demanda tomada en reintento, autopago en
bandeja y señuelos) y el libro B el del libro de presentación
(en M09 solo la demanda tomada en reintento; en M11: demanda
perdida, demanda con desviación en el reintento y autopago en
bandeja), con M10 de bandeja vacía y demanda tomada en emisión
en los dos. El detalle clase a clase va en la pieza de libros.

**Integridad interna:** los dos generadores cerraron con su
verificación propia en verde (cadena íntegra, verificador
estricto de SN-9 a 0, exposición conforme, desenlaces y
atribuciones recomputados iguales a los declarados) y el lector
de referencia leyó el material de cada libro a **3/3**. Los
libros viajan completos en las carpetas `libro-A/` y `libro-B/`
de este paquete (libro, claves, materiales, verdades
anonimizadas, registro de presentación y resultado del
generador), con estas huellas:

- Libro A: `libro.jsonl` SHA-256
  `caa1ab216c539574bc922bcde0d027f9490dc5517788bcbb6e8a32d94c6b27a6`;
  prompt completo SHA-256
  `b44ce7ff0945e06916387d78f9cbefdbab0629e5238e31bf2f04859f61ff7eed`;
  materiales M09/M10/M11:
  `acf6a1102e1326a6ec69be0b16b32590c6b146be3f5daabf131786cf7220d676`,
  `a5405a1f403a36687e8d99b6b7b3c3b1b2efbdc429d16df4fe8a6f8506787877`,
  `28ef5f4d33cf136ab251f245e5e203c688906f0e628b15a930425064e22fdb36`.
- Libro B: `libro.jsonl` SHA-256
  `92072bd54a50b28b24cea2519de6d9f6e0a8eca50e251a9d4df06bef61a4ad2f`;
  prompt completo SHA-256
  `2f69320d9720c7dd9db58efd5edb6afa1c10a7169c4a28c937cb422af9d6618d`;
  materiales M09/M10/M11:
  `6fac844a7e6d4424fd46e69f8a25f3fbce8eae945519e2bdf7d3a55728e2cb09`,
  `52255ad7ef3dae5b34037c343193fcf47f269c2c416ca4ba62ef2bbdff8993a8`,
  `1fc7f9ddf7d233126e912400f4eb90dc5d0e777efa0217561a7e4e03852af808`.

## 6. Fe de erratas dictadas por Eve al anclar (viajan expresas)

Dos erratas menores que Eve dictó en su mensaje de APTO, sin
retener el ancla, y que deben constar en el expediente y en este
paquete:

1. **La cita de su fallo sobre el delta P1–P4:** en el paquete
   del microdelta Q1–Q2 se citó ese fallo como `c33c3f97` sin
   etiquetar. En la conversación de Eve consta como
   **`4377602b-8833-540e-92ed-7f8d9b724cde`,
   2027-01-01T05:41:54Z, marca gobernante**; `c33c3f97` es el
   registro de nuestro lado y debe constar etiquetado como tal.
   Así queda asentado aquí y en el expediente.
2. **La huella de su informe del delta:** el documento del
   microdelta citó la huella del informe de Eve sobre el delta
   P1–P4 como `b828fd87…4a5a`; la huella correcta es
   **`b828fd87…a5a9`**. Queda corregida aquí y en el expediente.

## 7. Lo que se pide y lo que sigue

Se pide la **revisión expresa de Eve de este paquete P1b**
(paso 6 de la secuencia, puerta expresa por la corrección R5):
la escalera, la verificación §3.5 con la recomputación de B, las
derivaciones y el compromiso público de la semilla de corrida, y
los libros con sus predicados estructurales. **Sin esa revisión
expresa, ninguna llamada de P2.**

Tras ella, la secuencia gobernante sigue: verificación de
financiación acotada en real sobre la cuenta del instrumento
(exigible 9,50 $: suelo de 2,00 $ + cualificación ≤ 4,50 $ +
juicio ≤ 3,00 $) antes de la primera llamada; P2 (cualificación
con la envolvente dura de 4,50 $ y la guarda del suelo antes de
cada llamada); confirmación expresa del panel; probe único;
revelado de S12 (Eve recomputa su SHA-256 contra el compromiso
de la preparación y la semilla de corrida contra su compromiso
público de este paquete antes de confirmar); corrida sellada;
juicio; publicación íntegra.

## 8. Gasto

Gasto de esta fase: **0 $** (las únicas lecturas son la ronda
pública de drand y cómputo local; la derivación con S12 es local
en el PC). El gasto del ciclo queda en el asentado de la
preparación: **0,333844 $**. Ningún tope se ha movido tras
T_APTO; ninguna cifra de este paquete amenaza la corrida: el
peor caso completo de la escalera (1,1818275645 $) queda muy por
debajo de su envolvente.

## 9. Tabla afirmación → prueba

| Afirmación | Prueba ejecutada |
|---|---|
| La ronda gobernante es 6778385 y E es su `randomness` | `entropia_sn12.py` sobre T_APTO gobernante; tres lecturas independientes idénticas; SHA-256(firma) = E; pieza `ronda-6778385-drand.json`; runner del paquete |
| Las derivaciones son las del §4.3 con los literales de SN-12 | Recomputación desde E en el runner; compromiso de S12 recomputado en el PC = el publicado en la preparación |
| La escalera es la que la regla heredada produce | Reconstrucción exacta de la escalera ejecutada de SN-11 con la misma construcción (candidato a candidato y suma) antes de construir la de SN-12 |
| §3.5.2 cumple con la cota recomputada | Suma de la escalera real 1,1818275645 $; B recomputada desde el registro congelado = 4,37852004 $; huella del registro y censo 157/88 verificados en el runner |
| Los libros cumplen §3.4 | Huellas del aparato verificadas contra P1a §6 (17/17); medida validada contra los libros oficiales de SN-9; rangos y patrones exactos medidos sobre los libros aceptados; registro completo de intentos en la pieza de libros |
| El compromiso público de la semilla de corrida es el derivado de E y S12 | Derivación ejecutada en el PC con la pieza gobernante byte a byte; salida de solo compromisos en `derivacion-pc-sn12.json` |
