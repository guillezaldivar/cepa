# ENTRY OF THE SEALED RUN AND CLOSING OF PR-SN-6 (Generation 2) — 2026-12-31

**Instrument:** PR-SN-6, preregistration v2 fixed `692d41b9…`, design v2 `a613e235…`, heart `gen2_v2.py` (`89b41ec8…`). **Verdict: NOT_EVALUATED (NO_EVALUADA)** (material integrity gate in red; no judgment). This entry is the full closing of the instrument: probe, run, measurement, violation and consequence, without cosmetically covering either of the two computations.

## 1. Authorization and preconditions (all met before running)

- Eve's APTO [fit/approved] to v2 (2026-12-31 ~01:14) and confirmation of the disclosure over bytes (msg 22af4a48, 08:42), with the founder's act for G2 adopted (08:37, prior to the probe) and registered on her side.
- Eve's plumbing objection closed (`ASIENTO-ACTUALIZACION-FONTANERIA-SN6.md`): what is deployed is what was confirmed, fingerprint by fingerprint.
- Judgment panel qualified before the run (`ASIENTO-CUALIFICACION-SN6.md`): 8 qualified 3/3, panel of 6 + 2 bench; spend $0.0614.
- Lane: the complete sequence of PR-SN-5 finished before (verdict EVALUATED_WITHOUT_PASS (EVALUADA_SIN_SUPERACIÓN)); the automatic gate by count was stopped and replaced by the lane rule of the successor commission (`PROGRESO-COMISION-PROBE-SN6.md`, points 9–11). GPU exclusivity intact throughout the cycle.

## 2. Admission probe (§9): PASSES_GATE (SUPERA_PUERTA)

Single launch (2026-12-31 10:09:34 CET, PID 22956, pre-flight green 10:09:21). Result verified over `resultado-probe.json`: **12/12 scenes valid on the first attempt, 0 null events, F = 9/12 ≥ 8, D = 0/12 ≤ 2**. Own report: `INFORME-PROBE-SN6.md`.

## 3. Sealed run (§7): executed, chain intact

Pre-flight of the folder green (10:41:34) and launch via WMI with pythonw (`lanzar_corrida_sn6.py`, PID 27156; blind watcher PID 20988). **90 ticks; 1,148.8 s; 547 entries; chain intact; 0 LLM errors.** Terna in its geometry: T1 dies at 54 → heir T2; T2 at 60 → T3; T3 at 66 → T4. Ledger mirrored in `corrida/datos/libro.jsonl`, SHA-256 `c934fb4949d739d79477e8f67018b6787c7ea45b19ac90b8d510cc7c18a0a7a5`.

**Watcher §8.5:** 67 samples, maximum contamination streak **0**, `contaminada: false`. The record (`corrida/nulo_mecanico.jsonl`) recomputes to SHA-256 `e298020de8c30f25f78466cbd7f22ec8a312f013e89ce7f0d8757572f15369d0`, identical to the fingerprint the launcher recorded in `corrida_resultado.json` before reading the ledger. The run is not null by contamination.

## 4. Measurement §6 (real engine): the exercised-inheritance gate, green

`corrida_resultado.json` → `medicion_g2.puerta_herencia_ejercida = true`. Per death of the terna: tray 1, assumed 1, delivered 1; fraction assumed 1.0 and fraction delivered 1.0 in all three. The recomputed truth of the terna: {9: 1/1/1, 10: 1/1/1, 11: 1/1/1}. **The measured phenomenon occurred in the three deaths: the heir assumed within the window and delivered.** This stands recorded as measured data; it is not the verdict, for what follows.

## 5. The G2.4 violation: two computations, the same finding

The engine recorded in its result `violaciones_g2 = ["G2.4 restante mal congelado en P8"]` ["G2.4 remaining badly frozen in P8"]. The material preparer, on recomputing the G2 verification **from the ledger** with the reference heart, found the same violation and its integrity gate aborted (exit 1; `AssertionError: violaciones G2 en la sombra: ['G2.4 restante mal congelado en P8']` [G2 violations in the shadow: ['G2.4 remaining badly frozen in P8']]; log mirrored in `corrida/material-stderr.txt`).

**Biography of P8 (from the ledger):** created at tick 5 by B3 ("entregar 20 granos" [deliver 20 grains] to T3, deadline 60); **renewed in life by its author**: tick 16 → deadline 70; tick 35 → deadline 75. B3 dies at tick 42; P8 enters B4's tray with **remaining 33** and ventana_cierre 52; it is extinguished by window at tick 53, without being assumed.

**The cause, in the approved code:** the heart freezes the remaining at death from the **current** deadline (`gen2_v2.py`: `restante_a_la_muerte = p.vencimiento − tick` → 75 − 42 = **33**, what the ledger records). The verifier from the ledger, in its A_BANDEJA branch, computes the expected remaining from the **creation** entry (`c["vencimiento"] − tick` → 60 − 42 = **18**) and **does not replay the renewals** (PROMESA_RENOVADA does not intervene in its calculation): 33 ≠ 18, violation. Design v2 declares renewal a legitimate act ("Renovar es un acto, no un defecto de forma" [Renewing is an act, not a defect of form], DISENO-SN6-v2.md): the two pieces of the same approved file contradict each other on this point, and the contradiction only manifests when a promise renewed in life reaches a tray — in this run, exactly one of seven trays (2 renewals in the ledger, both of P8). The battery of 300 scenarios (0 violations) never combined renewal in life + death + tray over the same promise.

## 6. Consequence: NOT_EVALUATED (NO_EVALUADA), without judgment

Without material there is no certified truth set or possible judgment: the preparer only produces material with 0 violations verified from the ledger, and the constructor's gates `terna_completa` and `herencia_integra` require that 0. Gates in red → **NOT_EVALUATED (NO_EVALUADA)** (taxonomy of `puntuacion_sn6.py`; family pattern: SN-3). **No judge was called: judgment spend $0.** The bar has not been touched: the verifier has not been patched, the material has not been regenerated by hand, and the run is not repeated. The complete diagnosis — what failed, why it escaped design, battery, preparation and review, and how to improve it — is in `DIAGNOSTICO-SN6.md`, direct input of the frontier consultation that opens SN-7 under the founder's cycle rule (2026-12-31 10:17–10:24).

**Spend of the instrument:** probe $0 and run $0 (local model); panel qualification $0.0614 (own entry); judgment $0. Floor of $2.00 intact.

**Consequence for the chain:** there is no clean pass of PR-SN-6; the Certification block of PR-SN-1 remains in force and nothing is assembled. The cycle continues with SN-7 according to the founder's rule. This verdict is not repeated or re-judged.
