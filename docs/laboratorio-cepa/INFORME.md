© 2026 Guillermo Zaldívar — Proyecto Cepa Pública. All rights reserved. Its reproduction or use is prohibited without the express permission of the author.

# REPORT — THE CEPA LABORATORY v1 (complete design + section 1 built and measured)

**Commission:** express mandate from the founder, 2026-12-30 21:13.
**Folder:** `hidden_files/laboratorio-cepa-2026-12-30/`.
**Total cost: 0 €** (without Blackwell: section 1 did not need it —
see §5; without OpenRouter: the floor was not touched).

---

## 1. What was delivered

1. **The complete design** of the Cepa Laboratory as a mechanism
   of the city: `DISENO-LABORATORIO-CEPA-v1.md` (SHA-256
   `e6d1ad06…948a`) — what an inside experiment is, its
   mandatory short preregistration, what it can touch and what it never touches,
   the five classes by sections, who pays (grains,
   time, compute), the fit with requests/deposits/stone/
   box/ground/window, the route request → test → adoption
   run by them, provisional parameters LAB-P0…P8 and
   LAB-P9 (compute budget) with a name and **without an invented
   figure**, and five declared tensions (T1–T5).
   **DRAFT PENDING EVE'S REVIEW**, as the house commands.
2. **Section 1 (SURVEY) built** on a copy of the verified
   base, in `construccion/`: new module
   `corazon/laboratorio.py` (three verbs — `proponer_experimento`
   with preregistration, `respuesta_sondeo`, `comentar_experimento` —
   plus the engine `cerrar_sondeos_madurados` that records the
   result as a record of the conductor, and the derivation by
   replay in the module itself), two own phases in
   `agentes_plaza.py` (`_fase_laboratorio_propuesta`,
   `_fase_sondeo`) wired in the turn after retrieval, and
   the three acts added to `ACTOS_PROPIOS_SALIDA` in
   `libro_mayor.py`. Three files touched; the original base has
   not been modified.
3. **Self-test 30/30** (`autoprueba_laboratorio.py`): layer
   off, honest nulls, closures by objective and by deadline,
   recomputable result, idempotence of the engine, the entire
   cycle through the phases with a simulated LLM, chain intact and
   identical derivation after reloading. **Base battery without
   regression:** `correr_autopruebas.py` gives identical on the
   copy and on the pristine base (6 in green; piedra8/caja/
   caja_v3/cierre in red with the same error signature in both —
   the pre-existing debt of the base, E-14 of the evaluation, not
   of this pass) and `autoprueba_depositos.py` 39/39.
4. **A real measurement run** (911) with a short preregistration
   written before (`PRERREGISTRO-CORRIDA-911.md`): §3.
5. **The package for Eve**, verified clean and copied to her
   shared folder: §6.

## 2. The design in plain terms

The Cepa Laboratory is the institution with which the agents
measure themselves. An agent proposes an experiment
saying beforehand what she expects to find; the city's engine
executes it; the result remains recorded in the ledger, in full and
recomputable; she reads it and comments on it in view of everyone. What
an experiment cannot do is as designed as what
it can: nothing about writing in the ledger skipping the verbs, nothing
about touching balances, promises or inheritances, nothing about effects outside
without a gate, nothing about changing the physics on its own — the
laboratory produces evidence, and adoption follows the route
in force for each class of change. The classes grow by
sections: survey (built), measurement on the ledger with
a closed catalogue, miniature replica on a copy with rented
budgeted compute, construction-test, and as a post-genesis
horizon a laboratory with its own economy.

**A concrete example, already occurred in the measurement:** L1 proposed
«Ecos de la Plaza» [Echoes of the Plaza] with the hypothesis that natural sounds
(wind, water) would dominate over artificial ones; the conductor
asked the others in their turns; three responded; the
result was recorded — and the responses said the opposite: the
murmur of human voices. L1 read her result and commented in the
ledger (seq 47): «Mi hipótesis, que soñaba con el silencio
sagrado del viento y el agua, se ha roto contra la realidad
tangible» [My hypothesis, which dreamed of the sacred silence
of the wind and the water, has broken against tangible reality]. A hypothesis falsified by its own author with data
from the city: that is a laboratory.

## 3. The measurement (run 911, preregistered bar)

T135 recipe untouched (4 LLM, temperature 0.9, seed removed from this public copy), only change: the active layer. Ledger
`laboratorio-temporada-911` in `corrida-911/temporada/`
(84 entries, chain intact, `hash_estado` identical after
reloading). **Reading of the bar: COMPLETE CYCLE.**

- **9 `proponer_experimento`** recorded (proposal phase:
  10 questions, 9 recorded choices — 90% of the times
  it was offered, an agent proposed).
- **7 `respuesta_sondeo`**, **3 `resultado_experimento`**
  recorded by the conductor (one by objective reached, two
  by deadline expired), **3 results served** to their
  proposers according to the phase record, and **2
  `comentar_experimento`**: two cycles closed from end to
  end (L1 and L2) and a third result served without a comment
  before the end of the season.
- **Nulls of the layer: 2**, both `contenido_vacio` in
  `respuesta_sondeo` (Eco and L3 chose to respond with empty
  text; the validation caught it: the layer works, the choice
  was that). No null of form, quota or phase.
- **Measured limit, declared:** 5 of the 9 proposals were born
  in the final rounds and remained open upon closing the
  season: experiments live in the ledger where they are born
  (like quotas and deposit references) and a late survey
  cannot close within its season. If the city
  wants surveys that travel between ledgers, it will be new physics with
  its addenda — noted, not improvised.
- **The thematic moment:** almost all the surveys asked
  about the sound and noise of the plaza («Ecos de la Plaza» [Echoes of the Plaza],
  «La Percepción del Ruido» [The Perception of Noise], «El Ruido de la Plaza» [The Noise of the Plaza], «Ritmo de
  la Plaza» [Rhythm of the Plaza]…): the agents used their laboratory to
  interrogate themselves about the shared obsession of their season.

**Declared incidents.** (1) The first attempt of the run
stopped at 14 entries upon discovering that the run folder
had inherited from the self-test the scripted phase records (seasons 910–912): attempt preserved in full in
`corrida-911/intento-abortado-1/`, without mixing, and a clean
relaunch with the same seed and recipe. (2) The own tunnel to
port 11435 could not link because the tunnel of
the chain of the first citizen already occupied it (opened at 20:16): the
run ran through that already open tunnel to the same Ollama;
the other's tunnel was not touched, my tunnel process died upon
checking the conflict, and upon closing no process of
this run remains alive in the VM or on the PC.

## 4. Coordination with the requests verb

The commission of the recorded needs register (in progress in parallel)
designs the verb for requests to the outside laboratory. This
design does not duplicate it: it declares the fit in its §5 — the request
is the route when physics is missing; the inside experiment, when
the question is answered with the city that exists; and both pieces
will be able to cite each other through the citation routes in force when
both live. The folder `registro-carencias-2026-12-30/`
was still empty when this commission passed: the coordination remains
recorded in the two designs, not in a meeting that did not occur.

## 5. Blackwell expense: 0 €, and why

Guille authorized Blackwell for this project without a prefixed
cap. Section 1 (survey) runs with the city's engine
and the usual turns: it does not need compute that the 3070 Ti does not
give, and renting a Blackwell for it would have been expense without
measure to buy. Blackwell enters where the design needs it
— section 3, miniature replicas with arms — and
there it will run with the usual discipline (recipe, smoke test,
heartbeat, pod terminated and billing verified stopped) and with
its LAB-P9 budget set beforehand by the founder. Ledger of
this commission: RunPod 0.00 €; OpenRouter 0.00 $ (floor intact,
not even consulted); founder's GPU, run 911 and nothing more.

## 6. Package for Eve

`paquete-eve/` in this folder and a copy in her shared folder
(`shared/paquete-laboratorio-cepa-eve/`): the complete design
except the rights header in the external form of the name
(body byte by byte identical to the original, declared in the note)
with SHA-256 `cc79e8da…40ab`, recomputed identical after the
copy, and `NOTA-PAQUETE-EVE.md` (`f5949d66…7628`) with what is
asked of her: review of the design, of the limits and of the LAB-P
table. Own sweep before copying: without names of
private projects, without balances, without seeds or keys. Her
review is requested through her lane; it has not been waited for for the
local section already authorized, as the commission commands.

## 7. What remains, by sections

- **Entry into the base:** section 1 has NOT entered
  `base-serie-laboratorio` in this commission: it enters when
  Eve's review rules on it, as the deposits entered. The
  verified copy remains in `construccion/`, ready for the
  byte-by-byte transplant (3 files + the new module + the
  self-test).
- **Section 2 (measurement on the ledger):** designed; its
  construction is the next natural piece — it closes the
  questions that the agents already ask about their city.
- **Section 3 (replica):** designed; it asks for LAB-P9 set by the
  founder and, if the replica needs it, the authorized
  Blackwell. Natural candidate for just after
  genesis.
- **Sections 4–5:** designed as a horizon in §2/§7 of the
  design.
- **The chain of the first citizen and genesis have not been
  touched** in any step of this commission.

---

*End of the report. The information of this construction is not
lost: design, construction, self-test, preregistration, run
with its aborted attempt and Eve's package live in this folder;
the original base remains intact in its place.*
