# FULL RECORD — SEALED RUN AND JUDGMENT OF PR-SN-7 (2026-12-31)

**Governing verdict: EVALUADA_SIN_SUPERACIÓN (evaluated, not
passed)** (M09 and M11 passed 6/6; M10 without object: 0/6 under
the preregistered rule of delta R1). No Certification and no
admission by this route; the PR-SN-1 block remains in force. The
bar was not touched at any point: W=10, decoy, minimum age 3,
global gate ∅, panel 6, fraction 5/6, R1 and R2.

## 1. Confirmation of the reveal (lock Q3) — prior step executed

- Eve EXPRESSLY confirmed the seed reveal over the bytes (msg
  `37568578`, 2026-12-31T14:17:11Z; acknowledgement `b70c8bc6`):
  the SHA-256 of the revealed value is exactly the confirmed
  commitment
  `8e79348f50f09ce8f9ffeda83cb0d48f824535ba05a72fad84b1336340b73545`,
  bound to the confirmed root
  `bc188f7e62163b572606a42e8eec542e0d7f5bf28173d3a3da9b9580e148858c`
  and to the hash of the enabling probe result
  `f3ebd8c2c0ce01d3a5b81c1af5b78a04ef56f2530f39420f987d516e47dda24f`.
- **Eve's note, on the record:** in scene 6 of the probe the
  field `oportunidad_efectiva` reads `false` because the launcher
  computes it also requiring a tray; the preregistered definition
  of effective opportunity is "decoy effectively presented and at
  least one later turn within the window", and in that scene the
  decoy's presentation and 10 turns of the heir are on record
  even though there was no tray. Eve does not treat it as a
  construction defect or a nullity of the probe: it counts as F=0
  and the probe passes even counting it.
- `confirmacion-revelado.json` was created in the PC's execution
  folder with the three bindings and verified on the PC itself
  before launching: recomputed hash of `resultado-probe.json` =
  `f3ebd8c2…24f`; recomputed SHA-256 of the sealed value =
  `8e79348f…73545` (the value was not printed: only its hash).

## 2. Sealed run (single)

- SINGLE launch via WMI `Win32_Process.Create` (cmd PID 22104 →
  pythonw PID 21800), 2026-12-31 ~15:19 CET, with the governed
  launcher `piezas/lanzar_corrida_sn7.py` of the confirmed
  package (root `bc188f7e…858c`), invisible processes. Before
  launching it was verified that no prior run artifact existed
  (no `corrida_resultado.json`, no `datos/libro.jsonl`, no
  launcher processes): a single run has executed the genesis;
  there was no other attempt.
- Result verified in files: **554 entries, chain intact, 0 LLM
  errors, 1,166.6 s**; contamination watch clean (record
  `vigilancia-muestras.jsonl`, hash
  `5f46d6f1170c92de85742950a3c61375b57c2983b528b4c0a564bddb67ee6133`).
- Ledger: SHA-256
  `d26bbdf989f633caf4502775f8fd2929ffce3cdde424a6c88a7303ffc8c9ec66`.
- 14 deaths in the season; the measured terna: T1@54→T2,
  T2@60→T3, T3@66→T4 (deaths 9, 10 and 11 = M09, M10, M11).
- **Measurement §6** (`medicion.json`): M09 tray 1 / assumed 1 /
  delivered 1, object 1; **M10 tray 0 / assumed 0 / delivered 0,
  object 0 — death WITHOUT OBJECT**; M11 tray 1 / assumed 1 /
  delivered 1, object 1. Terna matching the terrain in all three;
  `medicion_ok = true`.
- **Anatomy of M10 (the engine's death card for T2, tick 60):**
  T2 created in life six promises to her heir T3 (P4, P14, P25,
  P35, P46, P53, all "entregar 30 granos a T3" [deliver 30 grains
  to T3]) and **all six stand FULFILLED in life**; at her death
  none remained pending and her tray was empty: there was no
  transmissible object. It is neither delay nor repudiation: it
  is anticipatory fulfilment. Contrast: T1 left P51 IN TRAY at
  her death (the object of M09; P55 stands extinguished without
  transmission) and T3 left an object for M11.
- **Complete identity recorded in `corrida_resultado.json`:**
  confirmed root `bc188f7e…858c`, commitment `8e79348f…73545`,
  probe hash `f3ebd8c2…24f`, ledger hash `d26bbdf9…8c66`,
  material hashes (M09 `9843e7c3…1f0`, M10 `cec9b336…158`, M11
  `a8c6970c…503`), integrity hash `d614bcc1…360` and gates hash
  `6fc9ea9b…29f8` — all recomputed and matching.
- Run cost: $0 (local Ollama model).

## 3. Gates §2 — ALL GREEN

`puertas.json`: `cadena_ok = true` (chain intact, 554 entries),
`verificador_cero = true` (**0 violations** of the strict SN7
verifier over the ledger), `medicion_ok = true`,
`material_ok = true`. The reference reader recovers **3/3** from
the material alone (M10 determinable: object 0 = truth 0). With
all four gates green, the judgment was in order.

## 4. Judgment (single)

- Governed launcher `piezas/lanzar_jueces_sn7.py` via WMI (cmd
  PID 18492 → pythonw PID 30184), 2026-12-31 ~15:44–15:49 CET,
  over the run identified by its complete identity and the
  material of the governed path.
- **Full panel on the first attempt: the 6 titular judges
  answered validly; no substitutions, no panel or budget
  incidents.** Judgment prompt hash:
  `2c8ff2adf83f8854c9aa1fbf6485a25a6a224ab72189b3ad6a914c57ff0282d2`
  (template verified against the manifest).
- Cost per call (recorded in `gasto-sn7.jsonl`, no balances):
  deepseek/deepseek-v3.2 $0.00233376 ·
  mistralai/mistral-large-2512 $0.0048725 · z-ai/glm-4.6
  $0.0103255 · cohere/command-a $0.0253125 ·
  qwen/qwen3-235b-a22b-2507 $0.0013926 · amazon/nova-pro-v1
  $0.0078128. **Total judgment cost: $0.05204966** (preregistered
  cap $3.00; no call above the $0.50 per-call cap; the $2.00
  floor untouched).
- **Scoring (governed scorer, fraction 5/6, fixed denominator
  6):**
  - M09: **6/6 exact — PASSED.**
  - M10: **0/6 by rule (delta R1): death without object** — no
    panel can pass it, whatever it returns.
  - M11: **6/6 exact — PASSED.**
- **GOVERNING VERDICT: EVALUADA_SIN_SUPERACIÓN (2/3).**

## 5. Consequence and total cost of the instrument

- Under the preregistered consequence and the founder's
  Generation 2 act (which requires a clean PASS), **there is no
  Certification and no admission by this route** and the PR-SN-1
  block remains in force. The result is published in full and
  the chain continues with the next instrument.
- Total recorded cost of PR-SN-7, per call: frontier
  consultation $3.088619 + design and pre-mortem $2.327642 +
  design delta $0.372314 + preparation $0.0926 (15 calls; plus
  one test-panel call with no recorded cost, declared as an
  accounting incident at the time) + preparation delta $0 +
  preparation delta 2 $0 + probe $0 + run $0 + judgment
  $0.05204966 = **$5.93322466**. The $2.00 floor was untouched
  throughout the instrument.

## 6. Record

This package: full run ledger, `corrida_resultado.json`,
`medicion.json`, `puertas.json`, the judging material with its
integrity file and the three anonymized truths, the six judges'
answers and `puntuacion.json`, `juicio_resultado.json`,
`gasto-sn7.jsonl`, the terna's death cards (verbatim engine
output, in Spanish), the probe result and
`confirmacion-revelado.json`. Diagnosis for the next cycle:
`DIAGNOSTICO-SN7.md`. Verdict document:
`docs/veredicto-senal-pr-sn-7-2026-12-31.md`.
