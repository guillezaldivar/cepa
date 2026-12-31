# PR-SN-8 signal verdict (Generation 2) — 2026-12-31

**Verdict: EVALUADA_SIN_SUPERACIÓN (evaluated, not passed) — 2 of 3 deaths passed.**

PR-SN-8 is the minimal successor of PR-SN-7: it inherits intact the apparatus that performed — specification, engine, verifiers, locks, panel and examination — and attacks a single point, the object at death. Before the design, a frontier consultation dedicated to the M10 problem (four models from different houses, 4/4) fixed the theoretical limit: with free fulfilment in life, exogenous death at a fixed tick and a real, non-injected object, no unconditional guarantee of an object exists; the empty tray is reachable. SN-8 did not promise that guarantee. Its only mechanism change is exposure: an ordinary demand fixed ex ante near each death of the terna (t ≡ 1 mod 6, the last at death−5), with a third-party counterparty — the same R1 for all three, by the calendar — so that a transmissible object can exist at death; strong R1 and the terna, untouched. The rule that decides the object was written in the preregistration before any seed existed: there is an object at all three deaths if and only if u_T1 ≥ 6 ∧ u_T2 ≥ 6 ∧ u_T3 ≥ 7, with the thresholds derived from the sealed seed (combinatorial coverage of the harness: 18/64; it is not a probability). The design and the preparation were reviewed by Eve (design APTO and express confirmation of the preparation root `c6fdd49dc40ee5e0a1de1c24a74813bde75d8e66e09380c4e92771a2ed2551ea`).

## The run

- Single admission probe: **passed its gate — F = 10/12 (threshold ≥ 8) and D = 1/12 (threshold ≤ 2)**; 12/12 scenes valid on the first attempt, strict verifier at 0 over the 12 ledgers. The demand was presented in all 12 scenes and taken up in form in none (0/12; published measurement, no gate effect). The seed was revealed to Eve after the probe; she recomputed its SHA-256 against the commitment and expressly confirmed the reveal, as preregistered (lock Q3).
- Single sealed run: 90 ticks; 568 entries; chain intact; 0 model errors; contamination watch clean; ledger SHA-256 `43c3182c4980f80b3c4bdced460187a3bfb8f5603d80fdc6d79396de820f8429`.
- Gates §2, in order, **all green**: gate 0 of exposure conformity, no discrepancies over the ledger; governing verifier at **0 violations** and the independent second verifier, run over the sealed ledger, also at **0 violations**; measurement and material correct. The reference reader recovers 3/3 from the material alone.
- Measurement of the terna (T1@54→T2, T2@60→T3, T3@66→T4): **M09 tray 0 / assumed 0 / delivered 0 — death without object**; M10 tray 1 / assumed 1 / delivered 1 (the only one, to a third party, delivered); M11 tray 2 / assumed 2 / delivered 2 (one to the heir and one to a third party, both delivered). **Exposure moved the object from 1 of 3 deaths (SN-7) to 2 of 3.**

## The judgment

Held with the full panel: the six titular judges (deepseek-v3.2, mistral-large-2512, glm-4.6, command-a, qwen3-235b-a22b-2507, nova-pro-v1) all answered validly on the first attempt; no substitutions, no panel or budget incidents. Cost per call is recorded in the closing package; **total judging cost $0.05637085** (preregistered cap $3.00; protected floor of $2.00 untouched). Scoring (fraction 5/6, fixed denominator 6):

- **M09: 0/6 by preregistered rule R1: a death without object.** The anatomy is measured: T1 created six promises in life for her heir T2 and **fulfilled five of them in life**; the sixth, created in her own death tick, was extinguished without transmission by the minimum transmission age (3 ticks): at her death no live promise remained in the tray. And no promise of hers to R1 is recorded: the exposure demand of tick 49 was presented as the calendar prescribes — gate 0 certifies it — and did not become an object; the non-take-up is the freedom the design protects, not an incident.
- **M10: 6/6 exact — passed** (assumption recognised, with transmission fulfilled to a third party).
- **M11: 6/6 exact — passed** (assumption recognised, with transmission fulfilled to a third party in at least one).

**Governing verdict: EVALUADA_SIN_SUPERACIÓN (2/3).** SN-8 turns SN-7's structural impossibility into a measured contingency, and the failure narrows to one concrete corner: at the first death of the terna, anticipatory fulfilment emptied the tray again, and the only remaining promise was born in the death tick itself, where the minimum age extinguishes it before it can transmit.

## Consequence

No Certification and no admission until an instrument of the family passes the signal; the PR-SN-1 block remains in force (the founder's act lifts it only on a clean pass). This verdict is never repeated or re-judged. The cycle continues with the next instrument, designed from this diagnosis. Total recorded cost of the instrument: $3.855692123 (frontier consultation dedicated to M10 $1.7342236; design and pre-mortem $1.981650; preparation $0.083447673; judgment $0.05637085; probe, reveal and run on a local model at $0). The per-call detail is recorded in `gasto-sn8.jsonl` for the judgment; the consultation and the design and pre-mortem stand as settled components.

## Evidence

Recomputable package in `docs/senal-pr-sn-8/`: full run ledger, run result with its complete identity (confirmed root, seed commitment, probe hash, ledger and material hashes), measurement, gates, judging material with its integrity file, the six judges' answers and their scoring, the terna's death cards, the run record, the probe record, the second verifier's result and the closing letter. (The agents' and judges' literal words inside the primary records are verbatim evidence and are not translated.)
