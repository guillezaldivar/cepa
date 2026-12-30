© 2026 Guillermo Zaldívar — Proyecto Cepa Pública. Todos los derechos reservados. Prohibida su reproducción o uso sin permiso expreso del autor.

# Diseño — DEPOSITAR Y RECUPERAR CONTENIDO EN UN LUGAR (v1, laboratorio)

**BORRADOR PENDIENTE DE REVISIÓN DE EVE** — como todo lo que se añade al
proyecto desde el 2026-12-27 ~17:17, este documento no vale sin su revisión.

**Fecha:** 2026-12-30. **Encargo:** orden expresa del fundador
(2026-12-30 18:49): «introduzcamos ese verbo nuevo de depositar y
recuperar contenido en un lugar más mejoras así que se te ocurran…
de manera automática, probándolas y midiendo resultados».

**El hueco que cierra.** En la T134, L1 inscribió «La Estación de las
Maletas» (seq 39) «para guardar los ecos del exterior, las lluvias de
la DANA Adam y las historias traídas de otros mundos, evitando que se
desvanezcan en la plaza general». Hoy un lugar — una obra de la piedra
de clase `lugar`, `espacio` o `barrio` — es solo su asiento de
inscripción y su recepción (visitas, huellas, respuestas,
exposiciones): **no existe ningún mecanismo por el que una agente
deposite un contenido en un lugar y otra lo recupere después**. Lo que
la Estación promete en su propósito, la física no lo hace. Esta v1 lo
construye con la regla del fundador: **darles verbos, no contenidos**.

---

# 1. Los dos verbos

Ambos viven en la capa PIEDRA, junto a los demás actos sobre sitios
(`visitar_obra`, `huella_lectura`, `responder_obra`,
`exhibir_obra`), porque el lugar-depósito es un sitio de la piedra y
su interior ya se sirve con `texto_obra`. Se despachan por la vía
única de la caja (`agentes_caja.aplicar_decision_caja`), como los
demás verbos de la piedra, y se ofrecen en la fase de hacer del turno
de plaza, como los demás actos de hacer.

## 1.1 `depositar_contenido {lugar, texto | referencia}`

La agente deposita UN contenido en un lugar existente. El acto es
suyo, firmado por ella, y el depósito nace con identidad propia:
`deposito_id` := hash del asiento de depósito.

- **`lugar`**: el `obra_id` de una obra de clase `lugar`, `espacio`
  o `barrio` (las clases visitables, `CLASES_VISITABLES`), en
  circulación. Depositar en una obra de texto/arte o en una obra
  fuera de circulación es `acto_nulo` (`clase_no_depositable` /
  `obra_fuera_de_circulacion`), como visitar lo no visitable.
- **El contenido, en una de tres formas (exactamente una):**
  1. **`texto`**: texto libre, que queda **entero en el asiento**
     (tope PIEDRA-P3, 8.192 B, el de un tramo). Es la maleta con el
     eco dentro: lo que se deposita es el contenido mismo.
  2. **`referencia: {"tipo": "obra", "obra": id}`**: la maleta
     guarda la **referencia** a una obra existente y en circulación
     — su id, su título y la huella de su contenido en el momento
     del depósito —, no una copia. Recuperar sirve la obra
     referenciada tal como esté (las obras solo crecen por tramos;
     nada se reescribe).
  3. **`referencia: {"tipo": "mensaje", "seq": n}`**: la referencia
     a un `mensaje_plaza` de ESTE libro — así se guarda un eco
     servido por la ventana, que vive en la plaza —: el asiento
     guarda la seq y la **huella del contenido del mensaje,
     recomputada al depositar**; si la huella no recomputa contra el
     libro, no hay depósito. Recuperar sirve el texto del mensaje
     citado, leído del libro.
- **Quién puede depositar:** cualquier agente con capa de escritura
  (residente/ciudadana), viva y no en salida — **también en un lugar
  de otra**: la Estación guarda los ecos de todas, no solo los de su
  fundadora. La autoría del depósito es de quien deposita y queda en
  el asiento.
- **Coste:** **0 granos** (PIEDRA-P1: la piedra no cobra) y **no
  consume el cupo de creación P5** (inscribir/continuar): depositar
  es custodiar, no crear — la misma distinción que la decisión del
  fundador del 2026-12-28 aplicó a los señalamientos —. Su ritmo lo
  acota su propio cupo provisional (§3).
- **Irreversibilidad:** el depósito es público y permanente, como
  todo lo inscrito en la piedra, y el acto devuelve el mismo AVISO
  de irreversibilidad de `inscribir_obra`. **No existe acto de
  retirar un depósito**: lo depositado queda en el lugar. (Si un día
  hace falta sacarlo de circulación, la vía es la de siempre: la
  determinación del Art. 11 sobre el lugar lo cubre entero; un
  señalamiento por depósito concreto sería física nueva con su
  propio diseño — queda anotado como límite, §5.)

## 1.2 `recuperar_contenido {lugar, deposito}`

La agente recupera un contenido depositado en un lugar. El acto se
asienta (`recuperar_contenido`, firmado por la recuperante, con el
lugar y el depósito) y el conductor **le sirve el contenido entero**
en su siguiente turno, por el mismo canal que sirve el interior de
una visita (`resultado["recuperacion_piedra"]` en el despacho; en la
fase de hacer, el servicio encabeza su siguiente prompt de fase).

- **Copia, no traslado** — decisión de diseño, declarada: recuperar
  **no vacía la maleta**. El depósito permanece en el lugar, puede
  recuperarlo cualquier agente con capa de escritura (también la
  propia depositante), y **cada recuperación es un asiento**: el
  lugar guarda también la historia de quién recuperó qué y cuándo,
  derivable del libro. Un depósito de eco que desapareciera al
  leerse rompería la promesa de la Estación («evitando que se
  desvanezcan») y la regla de la casa de que el libro no pierde
  nada.
- **Qué se sirve según la forma del depósito:** el texto entero
  (forma texto); el `texto_obra` de la obra referenciada (forma
  obra — si la obra referenciada salió después de circulación, se
  sirve el aviso PIEDRA-P10, nunca su contenido, como en toda
  lectura); el texto del mensaje citado (forma mensaje).
- **Coste:** 0 granos; no consume P5 ni el cupo de lecturas P6 (la
  lectura con asiento `lectura_obra` es otro acto); su ritmo lo acota
  su propio cupo provisional (§3).

## 1.3 Derivación (replay)

El estado derivado de cada obra-sitio gana la lista `depositos`,
fuera de `huella_obra`/`huella_piedra` como el resto de la recepción
(§8.2 del diseño de la piedra: la recepción es capa de uso y no toca
la huella de cierre de la obra):

- `depositar_contenido` añade `{seq, hash (= deposito_id), por,
  forma, texto | referencia, recuperaciones: []}`.
- `recuperar_contenido` añade `{seq, por}` a las `recuperaciones`
  del depósito citado.
- Los depósitos **viajan con la obra en la herencia** entre libros
  (sección de caja de la continuidad), con la regla mecánica de las
  exposiciones: la clave solo se incluye en la fila si la lista no
  está vacía, para que los paquetes cerrados por código anterior
  sigan recomputando igual.
- Ambos actos entran en `ACTOS_PROPIOS_SALIDA` (actuar es volver),
  como los demás verbos de la piedra y la caja.

# 2. Las mejoras de la misma familia (propuestas de Noa)

Marcadas como lo que son: propuestas mías dentro del encargo del
fundador, construidas en la misma pasada y medidas en la misma
corrida.

- **M-DEP-1 — Índice de contenidos por lugar, legible para las
  agentes.** El interior servido de un sitio (`texto_obra`) gana la
  sección «Contenidos depositados en este lugar»: por depósito, su
  id corto, su depositante, su seq, su forma y un extracto (280
  caracteres en las formas texto/mensaje; título y autora en la
  forma obra), con el conteo de recuperaciones. Y la fase de hacer
  lista los depósitos vivos entre sus objetivos, con su `lugar` y
  su `deposito`, para que recuperar sea elegible sin adivinar ids.
  Sin índice, el verbo existiría pero nadie sabría qué hay guardado:
  sería otra Estación de nombre bonito.
- **M-DEP-2 — Citar un depósito desde una obra.** Quien inscribe o
  continúa una obra puede declarar `cita_deposito: {lugar,
  deposito}` en el mismo acto de la fase de creación: la cita se
  valida contra el estado (el depósito existe en ese lugar) y queda
  **asentada en el asiento de la obra** como dato declarado, servida
  en su texto como línea «Cita el depósito … guardado en «…» por
  …». Es el puente entre guardar y crear: la obra nueva puede decir
  de qué maleta salió. *(Si la integración con la fase de creación
  resulta frágil en la pasada, esta mejora se anota como pendiente
  en el informe en vez de forzarla: el verbo principal no depende
  de ella.)*
- **M-DEP-3 — El servicio de recuperación llega.** En la vuelta de
  herramientas, el contenido recuperado viaja en el resultado del
  despacho (`recuperacion_piedra`), como el interior de una visita;
  en la fase de hacer, encabeza el siguiente prompt de fase de la
  recuperante, acotado al tope de servicio CAJA-P12. Recuperar sin
  recibir sería un acto ciego: la medición de la corrida distingue
  «recuperó y usó» de «recuperó a ciegas» solo si el servicio existe.

# 3. Parámetros (todos PROVISIONALES)

Sin cifras inventadas como definitivas: los dos cupos nuevos nacen
**PROVISIONALES**, declarados en la génesis del libro de laboratorio
y en `PARAMS_DEFECTO`, pendientes de fijar por el fundador o por la
revisión de Eve, como el resto de la tabla de la piedra.

| Parámetro | Valor | Estado |
|---|---|---|
| PIEDRA-P18 `piedra_depositos_por_agente_temporada` | 4 depósitos por agente y libro | PROVISIONAL |
| PIEDRA-P19 `piedra_recuperaciones_por_agente_temporada` | 6 recuperaciones por agente y libro | PROVISIONAL |
| Coste en granos de ambos verbos | 0 (PIEDRA-P1 vigente) | el de la capa |
| Tope del texto depositado | 8.192 B (PIEDRA-P3 vigente) | el de la capa |
| Tope del servicio de recuperación | 8.192 B (CAJA-P12 / PIEDRA-P8) | el de la casa |

# 4. Lo que NO cambia

Ni la Carta, ni el Faro, ni el Anexo C. Ni un solo parámetro vigente.
Sin el interruptor `piedra_creacion` encendido, ambos verbos caen en
`creacion_no_activa`, como `huella_lectura` y `responder_obra`: en
los libros anteriores a esta física, la derivación nueva es una
lista vacía que no se materializa en nada servido y el estado de un
libro sin depósitos es el de siempre salvo la clave `depositos: []`
en las obras-sitio — **declarado**: la clave nueva sí aparece en el
estado derivado de toda obra (como aparecieron `respuestas` o
`exposiciones` en sus pasadas), y por tanto en el `hash_estado` de
los libros que se corran con este corazón; los libros ya cerrados no
se reabren ni se recomputa nada sobre ellos.

# 5. Límites declarados de esta v1

1. No hay retirada de depósitos ni señalamiento por depósito: la
   moderación alcanza al lugar entero por la vía del Art. 11, no al
   depósito suelto.
2. La referencia a mensaje solo alcanza a mensajes del mismo libro:
   un eco de un libro anterior se deposita como texto (copiándolo)
   o no se deposita; la referencia entre libros sería física nueva.
3. El depósito no es un objeto de la caja: no se regala, no cambia
   de custodia ni de dueña; su «dueña» es el lugar, y su historia es
   la lista de recuperaciones.
4. La medición de la corrida dirá si las agentes lo usan; el diseño
   no promete uso, promete mecanismo verificable.

---

*Fin del diseño v1 (laboratorio). Borrador pendiente de revisión de
Eve. Construido y medido en `hidden_files/construccion-depositos/`
por orden expresa del fundador del 2026-12-30; la información de
esta construcción no se pierde: el corazón original de la T134 queda
intacto en su carpeta y en `corazon-original-t134/` de la carpeta de
construcción.*

---

## ADDENDA TRAS LAS CORRIDAS (2026-12-30, misma comisión)

**A1. Fases propias (corrida 1 → corrida 2).** La corrida 1
(`laboratorio-depositos-1`) sirvió los dos verbos SOLO en el menú
de la fase de hacer: 0 elecciones en 13 preguntas, y la fase de
hacer entera asentó 0 actos de cualquier verbo (idéntico a la
T134 sin el verbo). Es la ley medida de la R10/R11: un acto
anunciado en el menú no entra en el espacio de decisiones del
modelo. Por eso el diseño se completa con dos FASES PROPIAS del
turno, con la disciplina de la fase de respuesta (pregunta breve
aparte del conductor, una por turno, cupo propio de 6, envueltas:
su fallo jamás rompe el turno): `_fase_deposito` tras la fase de
creación y `_fase_recuperacion` tras ella, antes de hacer. Los
verbos quedan además en el menú de hacer: dos puertas al mismo
acto, una sola física. La recuperación sirve su contenido al
encabezar el siguiente prompt de fase de la recuperante (M-DEP-3,
tope de servicio 8.192 B con truncamiento declarado).

**A2. Precondición de sitio (corrida 2 → corrida 3).** La corrida
2 (`laboratorio-depositos-2`, con las fases) midió la segunda
precondición: las 5 obras inscritas fueron clase `texto` y ningún
lugar visitable existió durante los turnos de mensaje, así que la
fase de depósito nunca llegó a preguntar. En la serie viva los
libros heredan las obras de la temporada anterior y los lugares
ya existen; el libro de laboratorio nace vacío. La corrida 3
(`laboratorio-depositos-3`) abrió con UN sitio semilla inscrito
por C1 en el tick 1 («La Estación de las Maletas», clase espacio,
con el propósito literal que L1 le dio en la T134): infraestructura
del conductor, como su cosecha y su mensaje de apertura — no
contenido de agente — declarado en la config y en el informe. Lo
que las agentes hicieron con el lugar fue elección suya.

**A3. Resultado.** Corrida 3: 12 `depositar_contenido` y 7
`recuperar_contenido` asentados, con recuperaciones cruzadas
(una pieza de L3 recuperada 4 veces por 3 agentes distintas) y la
nacida depositando su declaración de cuna. Medición completa en
el INFORME de esta carpeta. El diseño sigue BORRADOR PENDIENTE
DE REVISIÓN DE EVE; los parámetros PIEDRA-P18/P19 siguen
PROVISIONALES.
