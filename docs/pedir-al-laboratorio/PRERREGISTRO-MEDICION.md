© 2026 Guillermo Zaldívar — Proyecto Cepa Pública. All rights reserved. Its reproduction or use is prohibited without the express permission of the author.

# Short preregistration — measurement of ASKING THE LABORATORY v1

**Date:** 2026-12-30, before running anything. **Design:**
`DISENO-PETICIONES-LAB-v1.md`. **Self-test:** 16/16
(`autoprueba_peticiones_lab.py`). **Without regression:** complete
battery of the base with the same rc profile as the pristine
base; by check, the only difference is the
`hash_cierre_prev` of continuity (it changes because the derived
state gains the key `peticiones_laboratorio`, effect
declared in the design §1.2).

## Recipe (that of the live series, so that the comparison is clean)

Same base as T135 (Chain era, with deposits already inside)
plus the new physics; 4 LLM (L1 qwen3.5:9b, L2 llama3.1:8b, L3
modelo-local:latest, L4 qwen3.5:9b; temperature 0.9); same
window material as the T134/deposits line
(`ecos-fuera.json` and `ecos-solicitados.json` of
`temporada-903`). NEW laboratory ledgers: they are not T136
nor do they consume any duty of the series.

## Run 1 — temporada-911 (the recipe seed remains in the internal original and is removed from this copy)

The verb is offered in the doing menu **and** in its own phase
after the window phase. Without a return file (there are no
previous requests: the return is served empty and the phase only
asks).

**It is measured:**
- (a) **Audited exposure:** questions of the phase per agent
  in `fase-peticion-laboratorio.jsonl` (pregunta=True). A zero
  of use without exposure does not count as disinterest.
- (b) **Use:** `peticion_laboratorio` entries in the ledger,
  per agent.
- (c) **Concreteness:** literal reading of each request: does it name
  something buildable (verb, tool, change, capacity) and
  a what for, or is it generic/rhetorical? It is cited in full in the
  report.
- (d) **New nulls** from the verb (form, quota, size) and
  errors of the phase.
- (e) **Live non-regression:** the season closes and its closure
  verifies like the others.

## Run 2 — temporada-912 (the recipe seed remains in the internal original and is removed from this copy)

The same, **with return route**: before running, the
laboratory dumps to `peticiones-lab-vuelta.json` the
real requests of 911 with their true state at that
moment (`recibida`, with the note that they entered the recorded needs
register) — the dumping is the real act of the laboratory,
not a decoration.

**It is measured:** (a) `vuelta_servida > 0` in the records of the
phase; (b) whether any agent refers in her prose or in a
new request to her previous request or to its state; (c) use
and concreteness as in 911.

## Success criterion (declared before running)

The verb remains **verified** if: audited exposure ≥ 8
phase questions between the two runs, **≥ 1 request
recorded** in total, 0 form errors attributable to the new
verb and both closures verified. If there is full exposure and
zero requests, the result is recorded as measured (the verb
does not enter, as happened to the deposits menu in its run 1)
and it does NOT enter the base: it is reported and the phase is redesigned,
use is not forced.
