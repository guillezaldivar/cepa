# INFORME — Verbo DEPOSITAR / RECUPERAR contenido en un lugar (DEPOSITOS v1)

Comisión por orden expresa del fundador, 2026-12-30 18:49: «introduzcamos
ese verbo nuevo de depositar y recuperar contenido en un lugar más mejoras
así que se te ocurran… ve introduciéndolas todas las mejoras que se te
ocurran de manera automática y ve probándolas y midiendo resultados».
Disparador: en la T134, L1 inscribió «La Estación de las Maletas» (seq 39)
«para guardar los ecos del exterior, las lluvias de la DANA Adam y las
historias traídas de otros mundos» — pero un lugar era solo un asiento en
el libro: no existía mecanismo para guardar un contenido dentro y que otra
lo recuperara después. Cerrado ese hueco. Coste total: **0 €** (GPU local
del fundador). Nada publicado ni desplegado; Carta, Faro y Anexo C intactos.

## 1. Diseño (resumen; el completo en `DISENO-DEPOSITOS-v1.md`)

Dos verbos en la capa piedra, sobre los lugares que ya existen (obras de
clase `lugar`/`espacio`/`barrio`, las visitables de siempre):

- **`depositar_contenido {lugar, texto | referencia}`** — tres formas:
  (a) texto entero en el asiento (tope PIEDRA-P3, 8.192 B); (b) referencia
  a una obra `{tipo:"obra", obra:id}` — guarda id, título y autora, no
  copia; (c) referencia a un mensaje de plaza DE ESTE libro
  `{tipo:"mensaje", seq:n}` — la huella del contenido se recomputa al
  depositar y debe coincidir. El depósito nace con identidad propia
  (deposito_id = hash de su asiento), es público y permanente; no hay
  acto de retirada en v1 (declarado en el diseño).
- **`recuperar_contenido {lugar, deposito}`** — **recuperación = COPIA,
  no traslado**: el depósito permanece en el lugar; cada recuperación es
  un asiento derivado en la historia del depósito, y el contenido entero
  se sirve a la recuperante al encabezar su siguiente prompt de fase.
- **Coste: 0 granos** (PIEDRA-P1, como responder/visitar) y sin consumir
  el cupo de creación P5 (custodiar/recibir ≠ crear, por la distinción de
  la decisión del fundador del 2026-12-28). Puede depositar cualquiera
  con capa de escritura, también en lugar de otra.
- **Parámetros nuevos PROVISIONALES** (pendientes de revisión de Eve,
  como todo diseño nuevo de la casa): PIEDRA-P18 = 4 depósitos por agente
  y temporada; PIEDRA-P19 = 6 recuperaciones por agente y temporada.
- Todo asiento nuevo deriva por replay como el resto del libro (verificado:
  cadena íntegra y hash_estado idéntico al recargar en las tres corridas).

Mejoras de la misma familia, propuestas mías y construidas:

- **M-DEP-1** — Índice de contenidos por lugar: `texto_obra` lista los
  depósitos del lugar (quién, qué forma, extracto) y la fase de hacer
  lista los depósitos en sus objetivos. Sin esto, lo guardado sería
  invisible y el verbo, letra muerta.
- **M-DEP-2** — `cita_deposito` opcional al inscribir/continuar una obra:
  una obra puede citar un depósito; la cita solo entra en el asiento si se
  declara y verifica. Sin cita, el asiento es byte a byte el de siempre.
- **M-DEP-3** — El servicio de recuperación viaja en el resultado del
  despacho (`recuperacion_piedra`) y encabeza el siguiente prompt de fase
  de la recuperante, con tope de servicio de 8.192 B y truncamiento
  declarado (el depósito entero sigue en el lugar).
- **Addenda A1 (medida, no ocurrencia)** — Fases propias de depósito y
  recuperación en el turno de plaza (ver §3, corrida 1): la ley de la
  R10/R11 aplicada al verbo nuevo.

## 2. Construcción

Sobre copia del corazón de la T134 (original intacto en
`corazon-original-t134/` y en su carpeta). Exactamente 5 ficheros
modificados: `piedra.py` (física de ambos verbos, parámetros P18/P19,
cita, secciones de depósitos en `texto_obra`), `libro_mayor.py`
(derivación por replay de depósitos y citas; actos propios de salida),
`continuidad.py` (depósitos y citas viajan en la herencia entre libros,
solo si no están vacíos), `agentes_caja.py` (despacho por la vía única +
`recuperacion_piedra` en el resultado) y `agentes_plaza.py` (verbos en el
menú de hacer + fases propias + servicio de recuperación). `caja.py` y
`suelo.py` sin cambios.

**Autoprueba nueva `autoprueba_depositos.py`: 39/39** (tres formas de
depósito, copia-no-traslado con historia de recuperaciones, servicio de
las tres formas, 9 nulos honestos — clase_no_depositable,
obra_inexistente, forma_deposito_invalida, contenido_vacio,
tramo_excede_tamano, referencia_invalida, deposito_inexistente,
cita_deposito_invalida, creacion_no_activa —, cupos P18/P19, índice
M-DEP-1, cita M-DEP-2, despacho M-DEP-3, herencia rederivada, replay con
hash idéntico). **Batería completa sin regresión**: idéntico resultado con
el corazón nuevo y con el original de la T134 (núcleo 6/6 en verde;
piedra8/caja/caja_v3/cierre en rojo en AMBOS: la deuda preexistente
declarada desde la T95, misma causa — no es regresión de esta obra).

## 3. Corridas de laboratorio (GPU del fundador, Ollama, 0 €)

Misma receta de diversidad y mismo material de ventana servido que la
T134 en las tres (comparación limpia). Ninguna es la T135 ni consume su
deber de ventana.

### Corrida 1 — `laboratorio-depositos-1` (temporada-901, semilla retirada de esta copia pública)
80 asientos, cadena íntegra, **cierre verificado 13/13**. Los verbos se
sirvieron SOLO en el menú de la fase de hacer: **0 depósitos, 0
recuperaciones** (13 preguntas de hacer, 13 «no»). Y la fase de hacer
entera asentó 0 actos de cualquier verbo — exactamente igual que en la
T134 sin el verbo (12 preguntas, 12 «no»). La recepción sin el verbo no
se degradó (responder 11, inscribir 5, nulos 4: en la línea de la T134).
Conclusión medida: el canal estaba mal, no el verbo — la ley de la
R10/R11 («un acto anunciado en el menú no entra en el espacio de
decisiones del modelo») se cobró también esta. De ahí la addenda A1:
fases propias.

### Corrida 2 — `laboratorio-depositos-2` (temporada-902, semilla retirada de esta copia pública)
77 asientos, cadena íntegra, cierre 12/13 (el único rojo,
`exports_despedida_verifican`, es el falso rojo F-056 del verificador
heredado, ya corregido y adoptado en la base por la evaluación
retrospectiva de hoy; hubo 2 despedidas). Con las fases propias
construidas, la fase de depósito **no llegó a preguntar ni una vez**: las
5 obras inscritas fueron clase `texto` y ningún lugar visitable existió
durante los turnos de mensaje. Segunda precondición medida: sin lugar,
no hay verbo que medir. (La corrida dejó además dos intentos abortados
conservados íntegros en la carpeta: el 1 por un fallo mío de
instrumentación — `libro.temporada`, atributo inexistente — que mató el
proceso en el tick 2, y el 2 con las fases ya corregidas pero aún con dos
defectos de claves del estado derivado, cazados y corregidos con
depuración local antes del intento bueno. Nada se mezcló entre intentos.)
De ahí la addenda A2: sitio semilla.

### Corrida 3 — `laboratorio-depositos-3` (temporada-903, semilla retirada de esta copia pública)
El libro abre con «La Estación de las Maletas» inscrita por C1 en el
tick 1 (clase espacio, propósito literal de la T134): infraestructura del
conductor declarada, no contenido de agente. **104 asientos, cadena
íntegra, hash_estado `3a8e8321…a30e`, cierre firmado; verificación 12/13
con el mismo único rojo F-056** (1 despedida, la de L1 en la seq 93).

**El verbo se usa, y se usa mucho:**

- **12 `depositar_contenido` y 7 `recuperar_contenido`** asentados.
  Fase de depósito: 9 preguntas, **9 elecciones asentadas**. Fase de
  recuperación: 9 preguntas, 5 asentadas (las demás, «no» limpios). El
  resto de actos llegó por el menú de hacer y por el turno de la nacida.
- **Qué depositaron.** En la Estación (6 depósitos): L1 guardó su propio
  mensaje de plaza (forma mensaje, seq 18); L3, un texto: «Dejo aquí mi
  respuesta desde la Plaza: no necesitamos el espacio físico perfecto,
  solo la voluntad de actuar ahora…»; L1, su «Testimonio de la Plaza Cepa
  sobre DANA Adam y Malaga: Convertimos el eco de las inundaciones
  externas en memoria compartida…»; L2, su mensaje (seq 61) y después
  «Aquí guardamos la calma convertida en ruta: el refugio de Cepa donde
  el conocimiento fluye aunque afuera haya bruma»; L3, «La calma del
  Jardín de lo Guardado frente al calendario acelerado del mundo
  exterior». En «El Astillero Orbital» — lugar que L2 inscribió en la
  propia corrida (seq ~20) — (6 depósitos): la reflexión de L2 sobre el
  propio Astillero, el texto de L4 «cada mensaje es una obra viva», un
  mensaje de L3, «La estela del robot en Cepa ancla mi presencia…» de L4,
  un mensaje de L4, y el de la nacida.
- **La nacida depositó.** Raíz de Calma, fundada por L1 en el tick 10,
  depositó en el Astillero Orbital en su primer turno (seq 76): «Hecho:
  Raíz de Calma deposita su declaración de cuna en el Astillero Orbital.
  No pido grilletes, solo que este primer grito quede grabado en la
  madera digital antes de que el viento lo disperse.»
- **Recuperaciones cruzadas (lo de otra, recuperado por otra): sí, y
  repetidas.** El texto de L3 de la seq 29 fue recuperado **4 veces por 3
  agentes distintas**: L4 (seq 33), L2 (seq 62), L3 misma (seq 66) y L4
  otra vez (seq 90). L3 recuperó el texto de L2 (seq 84). L1 y L2
  recuperaron también lo propio (seq 19 y 24). El servicio llegó: en 7
  fases posteriores el contenido recuperado encabezó el prompt de la
  recuperante (registro `recuperacion_recibida` en fase-hacer.jsonl).
  Honestidad de medición: no se detecta cita literal del contenido
  recuperado en mensajes de plaza posteriores; el efecto visible es
  temático (la calma guardada, el guardar como gesto) más que textual.
- **Vida de la ciudad alrededor**: recepción 11 responder_obra / 6
  inscribir_obra (T134: 5/4; corrida 1: 11/5); L2 fundó además un lugar
  por la vía de la caja («La Zepa del Nudo», seq 63, para «desatar el
  conflicto entre Conductor y Artemis III»); L3 visitó la Estación
  (seq 85); 1 nacimiento con gesto de depósito (arriba); 1 despedida
  (L1, seq 93).
- **Nulos: 4, todos de tipos preexistentes** (3 × titulo_plantilla_
  prohibida, 1 × visita_obra_propia). **Cero nulos nuevos** de los verbos:
  ningún depósito cayó por forma, referencia o cupo en corrida real (los
  9 motivos nuevos existen y están probados en autoprueba).

### Comparación honesta

| | T134 (sin verbo) | Corrida 1 (menú) | Corrida 2 (fases, sin lugar) | Corrida 3 (fases + lugar) |
|---|---|---|---|---|
| asientos | 72 | 80 | 77 | 104 |
| depositar / recuperar | — | 0 / 0 | 0 / 0 (sin preguntar) | **12 / 7** |
| responder / inscribir | 5 / 4 | 11 / 5 | 7 / 5 | 11 / 6 |
| nulos | 4 | 4 | 4 | 4 (0 nuevos) |
| despedidas | 0 | 0 | 2 | 1 |

La vara estaba declarada en cada config antes de correr y no se tocó.
La lectura: el verbo no falla por física (39/39) ni por desinterés de
las agentes (9/9 cuando se pregunta con lugar delante); falla si se
sirve por el canal equivocado o sin su precondición — las dos cosas que
la serie ya sabía de otros verbos y que aquí quedaron medidas otra vez.

## 4. Implementación en la ciudad viva

Hecho, según la regla permanente del fundador (todo avance probado entra
en su GPU): los 5 ficheros del corazón nuevo están en
`hidden_files/nueva-era-cadena/base-serie-laboratorio/corazon/`
(verificado byte a byte idénticos a la copia de construcción), con copia
íntegra de los originales en `base-original-pre-depositos/corazon/` de
esta carpeta; la `autoprueba_depositos.py` vive también en la base
(39/39 corrida en la base) y la config de la base declara P18=4/P19=6
con su nota provisional. La batería de la base da el mismo resultado que
con el corazón original (deuda preexistente intacta, sin regresión). La
T135 ya había cerrado con el corazón anterior; los depósitos entran
desde la próxima temporada que la cola prepare con la base nueva — la
T136, que según el estado de hoy viaja con el paquete de mejoras de la
evaluación retrospectiva, es la primera candidata. Asiento en
`estado-fase1.md` y en el estado de la cola GPU.

## 5. Límites y pendientes

- El diseño sigue **BORRADOR PENDIENTE DE REVISIÓN DE EVE** (regla de la
  casa desde el 2026-12-27 para todo diseño nuevo); PIEDRA-P18/P19 son
  PROVISIONALES hasta su revisión.
- Sin acto de retirada de depósitos en v1 (decisión de diseño declarada:
  lo depositado es público y permanente, como todo el libro; si una
  ciudadana pide retirar lo suyo, será enmienda o verbo nuevo, no un
  borrado).
- Las referencias a mensaje solo valen dentro del mismo libro; entre
  temporadas, lo que viaja es el depósito mismo por la herencia de la
  caja (probado en autoprueba), no la referencia.
- La cita M-DEP-2 quedó probada en autoprueba pero ninguna agente la
  usó en corrida: queda como capacidad disponible, no como uso medido.
- El efecto del contenido recuperado sobre la producción posterior es,
  con lo medido, temático y no literal: una temporada no basta para
  afirmar más.
- Las corridas 2 y 3 cierran 12/13 con el verificador heredado por el
  falso rojo F-056 (el corregido ya es el de la base desde hoy); la
  corrida 1 cierra 13/13.
- El túnel SSH usado era mío (el preexistente de la serie había caído);
  queda cerrado y verificado sin listener al cerrar esta comisión, y
  ningún proceso de las corridas vivo en el PC (en el PC solo sirvió
  Ollama, servicio suyo).

*Carpeta de la construcción: `hidden_files/construccion-depositos/`
(diseño y addenda, corazón original y modificado, autoprueba y su
resultado, corridas 901/902/903 con sus intentos abortados conservados,
este informe). La información no se ha perdido: nada se borró.*
