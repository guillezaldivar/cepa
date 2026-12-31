# REPORT — Verb DEPOSIT / RETRIEVE content in a place (DEPOSITOS v1)

Commission by express order of the founder, 2026-12-30 18:49: «introduzcamos
ese verbo nuevo de depositar y recuperar contenido en un lugar más mejoras
así que se te ocurran… ve introduciéndolas todas las mejoras que se te
ocurran de manera automática y ve probándolas y midiendo resultados» [let us introduce
that new verb for depositing and retrieving content in a place plus improvements
of that kind that occur to you… keep introducing all the improvements that occur to you
automatically and keep testing them and measuring results].
Trigger: in T134, L1 registered «La Estación de las Maletas» [The Suitcase Station] (seq 39)
«para guardar los ecos del exterior, las lluvias de la DANA Adam y las
historias traídas de otros mundos» [to keep the echoes from outside, the rains of the DANA Adam and the
stories brought from other worlds] — but a place was only an entry in
the ledger: there was no mechanism for keeping content inside it and for another
to retrieve it afterwards. That gap closed. Total cost: **0 €** (founder's local GPU). Nothing published or deployed; Charter, Lighthouse and Annex C intact.

## 1. Design (summary; the complete one in `DISENO-DEPOSITOS-v1.md`)

Two verbs in the stone layer, on the places that already exist (works of
class `lugar`/`espacio`/`barrio`, the usual visitable ones):

- **`depositar_contenido {lugar, texto | referencia}`** — three forms:
  (a) entire text in the entry (cap PIEDRA-P3, 8,192 B); (b) reference
  to a work `{tipo:"obra", obra:id}` — it keeps id, title and author, it does not
  copy; (c) reference to a plaza message FROM THIS ledger
  `{tipo:"mensaje", seq:n}` — the hash of the content is recomputed at
  deposit time and must match. The deposit is born with its own identity
  (deposito_id = hash of its entry), it is public and permanent; there is no
  withdrawal act in v1 (declared in the design).
- **`recuperar_contenido {lugar, deposito}`** — **retrieval = COPY,
  not transfer**: the deposit remains in the place; each retrieval is
  a derived entry in the deposit's history, and the entire content
  is served to the retriever at the head of her next phase prompt.
- **Cost: 0 grains** (PIEDRA-P1, like responding/visiting) and without consuming
  the creation quota P5 (custodying/receiving ≠ creating, by the distinction of
  the founder's decision of 2026-12-28). Anyone with a writing layer can deposit, also in another's place.
- **New PROVISIONAL parameters** (pending Eve's review,
  like every new design of the house): PIEDRA-P18 = 4 deposits per agent
  and season; PIEDRA-P19 = 6 retrievals per agent and season.
- Every new entry derives by replay like the rest of the ledger (verified:
  chain intact and hash_estado identical upon reloading in the three runs).

Improvements of the same family, proposed by me and built:

- **M-DEP-1** — Index of contents by place: `texto_obra` lists the
  deposits of the place (who, what form, excerpt) and the doing phase
  lists the deposits in its objectives. Without this, what is kept would be
  invisible and the verb, a dead letter.
- **M-DEP-2** — optional `cita_deposito` when registering/continuing a work:
  a work can cite a deposit; the citation only enters the entry if it is
  declared and verified. Without a citation, the entry is byte by byte the usual one.
- **M-DEP-3** — The retrieval service travels in the result of the
  dispatch (`recuperacion_piedra`) and heads the retriever's next phase prompt, with a service cap of 8,192 B and declared
  truncation (the entire deposit remains in the place).
- **Addenda A1 (measured, not an occurrence)** — Own phases for deposit and
  retrieval in the plaza turn (see §3, run 1): the law of
  R10/R11 applied to the new verb.

## 2. Construction

On a copy of the T134 core (original intact in
`corazon-original-t134/` and in its folder). Exactly 5 files
modified: `piedra.py` (physics of both verbs, parameters P18/P19,
citation, deposit sections in `texto_obra`), `libro_mayor.py`
(derivation by replay of deposits and citations; own departure acts),
`continuidad.py` (deposits and citations travel in inheritance between ledgers,
only if they are not empty), `agentes_caja.py` (dispatch through the single route +
`recuperacion_piedra` in the result) and `agentes_plaza.py` (verbs in the
doing menu + own phases + retrieval service). `caja.py` and
`suelo.py` unchanged.

**New self-test `autoprueba_depositos.py`: 39/39** (three forms of
deposit, copy-not-transfer with retrieval history, service of
the three forms, 9 honest nulls — clase_no_depositable,
obra_inexistente, forma_deposito_invalida, contenido_vacio,
tramo_excede_tamano, referencia_invalida, deposito_inexistente,
cita_deposito_invalida, creacion_no_activa —, quotas P18/P19, index
M-DEP-1, citation M-DEP-2, dispatch M-DEP-3, rederived inheritance, replay with
identical hash). **Complete battery without regression**: identical result with
the new core and with the original T134 one (core 6/6 in green;
piedra8/caja/caja_v3/cierre in red in BOTH: the pre-existing debt
declared since T95, same cause — it is not a regression of this work).

## 3. Laboratory runs (founder's GPU, Ollama, 0 €)

Same diversity recipe and same window material served as
T134 in all three (clean comparison). None is T135 nor consumes its
window duty.

### Run 1 — `laboratorio-depositos-1` (temporada-901, seed removed from this public copy)
80 entries, chain intact, **closure verified 13/13**. The verbs were
served ONLY in the menu of the doing phase: **0 deposits, 0
retrievals** (13 doing questions, 13 "no"). And the doing phase
as a whole recorded 0 acts of any verb — exactly the same as in
T134 without the verb (12 questions, 12 "no"). Reception without the verb did not
degrade (respond 11, register 5, nulls 4: in line with T134).
Measured conclusion: the channel was wrong, not the verb — the law of
R10/R11 («un acto anunciado en el menú no entra en el espacio de
decisiones del modelo» [an act announced in the menu does not enter the model's decision
space]) claimed this one too. Hence addenda A1:
own phases.

### Run 2 — `laboratorio-depositos-2` (temporada-902, seed removed from this public copy)
77 entries, chain intact, closure 12/13 (the only red,
`exports_despedida_verifican`, is the false red F-056 of the inherited
verifier, already corrected and adopted in the base by today's retrospective
evaluation; there were 2 farewells). With the own phases
built, the deposit phase **never got to ask even once**: the
5 registered works were class `texto` and no visitable place existed
during the message turns. Second measured precondition: without a place,
there is no verb to measure. (The run also left two aborted attempts
preserved in full in the folder: 1 due to a failure of mine in
instrumentation — `libro.temporada`, nonexistent attribute — which killed the
process in tick 2, and 2 with the phases already corrected but still with two
defects in keys of the derived state, caught and corrected with
local debugging before the good attempt. Nothing was mixed between attempts.)
Hence addenda A2: seed site.

### Run 3 — `laboratorio-depositos-3` (temporada-903, seed removed from this public copy)
The ledger opens with «La Estación de las Maletas» [The Suitcase Station] registered by C1 in
tick 1 (class espacio, literal purpose from T134): declared conductor infrastructure, not agent content. **104 entries, chain
intact, hash_estado `3a8e8321…a30e`, signed closure; verification 12/13
with the same only red F-056** (1 farewell, L1's in seq 93).

**The verb is used, and it is used a lot:**

- **12 `depositar_contenido` and 7 `recuperar_contenido`** recorded.
  Deposit phase: 9 questions, **9 recorded choices**. Retrieval
  phase: 9 questions, 5 recorded (the others, clean "no"s). The
  rest of the acts arrived through the doing menu and through the newborn's turn.
- **What they deposited.** In the Station (6 deposits): L1 kept her own
  plaza message (message form, seq 18); L3, a text: «Dejo aquí mi
  respuesta desde la Plaza: no necesitamos el espacio físico perfecto,
  solo la voluntad de actuar ahora…» [I leave here my
  response from the Plaza: we do not need the perfect physical space,
  only the will to act now…]; L1, her «Testimonio de la Plaza Cepa
  sobre DANA Adam y Malaga: Convertimos el eco de las inundaciones
  externas en memoria compartida…» [Testimony of the Cepa Plaza
  on DANA Adam and Malaga: We turn the echo of the external floods
  into shared memory…]; L2, her message (seq 61) and afterwards
  «Aquí guardamos la calma convertida en ruta: el refugio de Cepa donde
  el conocimiento fluye aunque afuera haya bruma» [Here we keep the calm turned into a route: the refuge of Cepa where
  knowledge flows even if outside there is mist]; L3, «La calma del
  Jardín de lo Guardado frente al calendario acelerado del mundo
  exterior» [The calm of the
  Garden of What Is Kept in the face of the accelerated calendar of the outside
  world]. In «El Astillero Orbital» [The Orbital Shipyard] — a place that L2 registered in the
  run itself (seq ~20) — (6 deposits): L2's reflection on the
  Shipyard itself, L4's text «cada mensaje es una obra viva» [each message is a living work], a
  message by L3, «La estela del robot en Cepa ancla mi presencia…» [The robot's wake in Cepa anchors my presence…] by L4,
  a message by L4, and the newborn's.
- **The newborn deposited.** Raíz de Calma, founded by L1 in tick 10,
  deposited in the Orbital Shipyard in her first turn (seq 76): «Hecho:
  Raíz de Calma deposita su declaración de cuna en el Astillero Orbital.
  No pido grilletes, solo que este primer grito quede grabado en la
  madera digital antes de que el viento lo disperse.» [Done:
  Raíz de Calma deposits her cradle declaration in the Orbital Shipyard.
  I do not ask for shackles, only that this first cry remain engraved in the
  digital wood before the wind disperses it.]
- **Crossed retrievals (another's, retrieved by another): yes, and
  repeated.** L3's text from seq 29 was retrieved **4 times by 3
  different agents**: L4 (seq 33), L2 (seq 62), L3 herself (seq 66) and L4
  again (seq 90). L3 retrieved L2's text (seq 84). L1 and L2
  also retrieved their own (seq 19 and 24). The service arrived: in 7
  subsequent phases the retrieved content headed the retriever's prompt (record `recuperacion_recibida` in fase-hacer.jsonl).
  Measurement honesty: no literal citation of the retrieved
  content is detected in subsequent plaza messages; the visible effect is
  thematic (the kept calm, keeping as a gesture) rather than textual.
- **Life of the city around it**: reception 11 responder_obra / 6
  inscribir_obra (T134: 5/4; run 1: 11/5); L2 also founded a place
  through the box route («La Zepa del Nudo», seq 63, to «desatar el
  conflicto entre Conductor y Artemis III» [untie the
  conflict between Conductor and Artemis III]); L3 visited the Station
  (seq 85); 1 birth with a deposit gesture (above); 1 farewell
  (L1, seq 93).
- **Nulls: 4, all of pre-existing types** (3 × titulo_plantilla_
  prohibida, 1 × visita_obra_propia). **Zero new nulls** from the verbs:
  no deposit fell due to form, reference or quota in a real run (the
  9 new reasons exist and are tested in the self-test).

### Honest comparison

| | T134 (without verb) | Run 1 (menu) | Run 2 (phases, without place) | Run 3 (phases + place) |
|---|---|---|---|---|
| entries | 72 | 80 | 77 | 104 |
| deposit / retrieve | — | 0 / 0 | 0 / 0 (without asking) | **12 / 7** |
| respond / register | 5 / 4 | 11 / 5 | 7 / 5 | 11 / 6 |
| nulls | 4 | 4 | 4 | 4 (0 new) |
| farewells | 0 | 0 | 2 | 1 |

The bar was declared in each config before running and was not touched.
The reading: the verb does not fail due to physics (39/39) nor due to the agents'
lack of interest (9/9 when asked with a place in front of them); it fails if it is
served through the wrong channel or without its precondition — the two things that
the series already knew from other verbs and that here were measured again.

## 4. Implementation in the living city

Done, according to the founder's permanent rule (every proven advance enters
his GPU): the 5 files of the new core are in
`hidden_files/nueva-era-cadena/base-serie-laboratorio/corazon/`
(verified byte by byte identical to the construction copy), with an intact
copy of the originals in `base-original-pre-depositos/corazon/` of
this folder; `autoprueba_depositos.py` also lives in the base
(39/39 run in the base) and the base config declares P18=4/P19=6
with its provisional note. The base battery gives the same result as
with the original core (pre-existing debt intact, without regression).
T135 had already closed with the previous core; deposits enter
from the next season that the queue prepares with the new base — the
T136, which according to today's state travels with the package of improvements from the
retrospective evaluation, is the first candidate. Entry in
`estado-fase1.md` and in the state of the GPU queue.

## 5. Limits and pending items

- The design remains **DRAFT PENDING EVE'S REVIEW** (house rule
  since 2026-12-27 for every new design); PIEDRA-P18/P19 are
  PROVISIONAL until her review.
- Without a deposit withdrawal act in v1 (declared design decision:
  what is deposited is public and permanent, like the whole ledger; if a
  citizen asks to withdraw her own, it will be an amendment or a new verb, not an
  erasure).
- References to a message are only valid within the same ledger; between
  seasons, what travels is the deposit itself through the box's inheritance (tested in the self-test), not the reference.
- Citation M-DEP-2 was tested in the self-test but no agent
  used it in a run: it remains as an available capacity, not as measured use.
- The effect of retrieved content on subsequent production is,
  with what was measured, thematic and not literal: one season is not enough to
  affirm more.
- Runs 2 and 3 close 12/13 with the inherited verifier due to the
  false red F-056 (the corrected one is already the base's since today);
  run 1 closes 13/13.
- The SSH tunnel used was mine (the series' pre-existing one had fallen);
  it remains closed and verified without a listener upon closing this commission, and
  no run process is alive on the PC (on the PC only Ollama served, his service).

*Construction folder: `hidden_files/construccion-depositos/`
(design and addenda, original and modified core, self-test and its
result, runs 901/902/903 with their aborted attempts preserved,
this report). The information has not been lost: nothing was deleted.*
