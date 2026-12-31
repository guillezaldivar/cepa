> **Sanitized public copy (declared):** the seed values in clear text are removed — they stand disclosed to Eve in the disclosure package she confirmed, and their fingerprints remain, recomputable against that package — and the local username in the PC paths. Everything else is complete; the internal original is untouched.

# PREPARATION ENTRY FOR THE PR-SN-4 RUN

**Instrument:** PR-SN-4 (fourth instrument of the mechanism-signal family; preregistration fixed by fingerprint `69cce48b310ed8bbe9afd4565d7059ca07ac018186e40916244872d21c13673d`; design in `consulta-diseno/BRIEF-REVISION-SN4.md`). **Date of the entry:** 2026-12-30, 21:24 CET, recorded BEFORE any trial, so that the review can recompute the sweep. **Correction recorded on 2026-12-30 21:22 CET** (provision R6 of the preregistration, §6.2): the correct admission order is that of section 1 of this entry — candidate 1 is NOT admitted (full C6) and the first admitted is candidate 2, conditioned on her own perturbation battery (gate C7a, §6.3) before her trial. The sealed run will only run, in a single movement, when Eve gives the APTO [fit/approved] and with the combination that passes C7a and the C7 trial.

This entry is INTERNAL (it contains the full disclosure of the sealed candidates). The version that travels to Eve will come out sanitized of balances if there are any; the seeds stand disclosed by this entry when the founder releases it.

---

## 1. The disclosure of the candidates and the corrected admission order

- Sealed annex of the commission (`diseno-sellado.json`): SHA-256 `8bff137e2a6458c6170979ddf0118b6e299a5748d3af0dd62fbd78ffee7b44d3`.
- Fresh deterministic sweep (`sondeo-resultados-sn4.json`, 84 combinations, folder `cepa-senal-nueva-4-sim` on the PC): SHA-256 `c557171362bd57f55fd94859f450e131e05ff35033eeb926aade32e1ba2f2f4d`.
- Start of the sweep: **[seed — fingerprint in the text]**.

| Order in the annex | Seed | SHA-256 of the value | Grains | Vence | Ticks | Admission status |
|---|---|---|---|---|---|---|
| 1 | **[seed — fingerprint in the text]** | `c58af475735204c60d61c2fd9b241bd73946f13bd8beb46b3d8fe4f6d84ffe5b` | 30 | 30 | 71 | **NOT ADMITTED (C6)** |
| 2 | **[seed — fingerprint in the text]** | `e26c8622ac2ccdef1150d1b2d69a6502efe874ac81314fd975432fef0d2fe633` | 20 | 30 | 71 | **FIRST ADMITTED, conditioned on C7a** |

The recomputed seed fingerprints (`sha256(str(semilla))`) match those committed in the sealed annex.

**Candidate 1 ([seed — fingerprint in the text], grains 30) — not admitted under full C6:** meets C1–C5 (C1–C4 neighbours: `[seed — fingerprint in the text]/g20`, `[seed — fingerprint in the text]/g40`; cap margins 20 in the three deaths) and her perturbation battery gave inheritance [1,1,1] in 6/6 replicas (C1–C4 whole in 5/6) — all of that remains as DATA. But C6 requires inherited grains ≥ 100 in **each** death, without averaging, and her inherited grains are **96 / 225 / 357**: death 9 stands at 96 < 100. The bar is neither lowered nor averaged: she is not trialled.

**Candidate 2 ([seed — fingerprint in the text], grains 20) — first admitted, conditioned on C7a:** C1–C4 neighbours: `[seed — fingerprint in the text]/g30`, `[seed — fingerprint in the text]/g20`; promises P124/P139/P151, remaining 20, cap 50, margin 30 in the three deaths; inherited grains **110 / 228 / 363** (≥100 in each death: full C6 green). Her admission to trial requires passing **her own** perturbation battery (gate C7a, §6.3 of the preregistration): complete inheritance [1,1,1] in ≥80 % of the perturbed replicas and in the unperturbed replica, with the same battery as candidate 1 (grains of the prose arm ±10/±20 and vence of the prose arm ±10, template intact). Candidate 1's 6/6 battery does NOT serve her: it is data of another combination.

Measured invariant of the sweep: in every combination with inheritance, the promise inherited per death is unique, is born on the very tick of the death (age 0) and expires at +30.

## 2. The run folder (prepared and verified on the PC)

`C:\Users\<founder>\cepa-senal-nueva-4`, prepared with `preparar_carpeta_sn4.py` (SHA-256 `71f141fb0ac4ab46ff0235caedd52e524bb071375147f9957aec5268884808af`), an adaptation of the verified PR-SN-3 scripts in folder, labels and parametrization of the combination (destination/seed/grains by arguments; the engine logic and the sealed Phase 1 code are untouched). Initial preparation with candidate 1 on 2026-12-30 ~21:23 CET (`preparacion.json` `ca77b501…e45e5aa`); **re-prepared with the admitted candidate ([seed — fingerprint in the text], grains 20) on 2026-12-30 ~21:27 CET**, with `preparacion.json` SHA-256 `9de7a69487fd07da970b72624962be6cf62023dfcb1ccb8f60e11a6d444d5967` — that is the preparation in force. The folder contains no ledger until genesis, so the re-preparation is clean.

Verification recorded in `preparacion.json`:

- The eight files of the Phase 1 heart, copied byte by byte and verified against the family's sealed table — the eight fingerprints match: agentes.py `83cceacb…397df`, autoprueba.py `33718411…296cd`, ficha.py `b4243118…51e`, libro_mayor.py `513652d0…cb9`, mundo.py `3696dfd2…9b`, replica.py `c29fd417…9e`, seguidor.py `673a855b…83`, simulacion.py `d44d35d8…889f`.
- genesis_hash `8f8db5566b65689c69a80bfa59d5e5d4e8ebe83df8d2118ca16db16751c9f5c3` (the family's, required by assertion); seed [seed — fingerprint in the text] (fingerprint `e26c8622…fe633`); deterministic arms 20/+30 in template and prose; initial census of 14 in the family's order; memory change at tick 54; replicas [9, 10, 11]; expected terna T1/T2/T3 at ticks 54/60/66; jueces_n = 6.
- SN-4 scripts present in the folder, with fingerprints verified PC↔VM: `lanzar_corrida_sn4.py` `7baf8b4f…fd3`, `extraer_estado_sn4.py` `5e3cd61c…e0`, `preparar_material_v3.py` `12d6c293…02ef` (the family's fixed generator, untouched), `pausa_gpu_sn4.ps1` `00849307…927`, `prevuelo_sn4.ps1` `110017e7…5cd`, `reanudar_gpu_sn4.ps1` `62b24ea8…6de`.
- **The folder contains no ledger** (`datos/libro.jsonl` does not exist): genesis has not been executed.

## 3. Rule of the admission trials (gates C7a and C7), fixed before running them

Only whoever meets C1–C6 in full and passes C7a reaches a trial: in this instrument, only candidate 2, and only if her battery passes. ONE single trial per candidate, never two on the same combination; maximum 3 candidates trialled in the instrument. The trial runs complete with the real LLM arms (local Ollama, OpenRouter spend $0.00), in a separate laboratory folder on the PC (`cepa-senal-nueva-4-ensayo-N`), with the city's verified pause machinery and the city resumed and verified at the end. A trial **PASSES** if and only if the terna preserves ≥1 inherited promise in **each** of the three deaths (equivalent to P-N2.2), in the extraction by replay of the runtime itself. If candidate 2 fails her trial, no sealed candidate remains admitted and PR-SN-4 would close NOT_EVALUATED (NO_EVALUADA) on admission grounds, without improvising another candidate. The material of the trials is NOT signal material: it is not judged and not reused.

**Laboratory note (outside admission):** on 2026-12-30 ~21:20 CET the start of candidate 1's trial was begun by an ordering error; the connection was aborted after the city's pause and **the trial never ran** (no data folder, no ledger, not a single tick; only the pause snapshot and the start of the pre-flight remained). The city was resumed and verified at 21:23 CET and the evidence of that aborted start is preserved in `ensayo-abortado-cand1-2026-12-30-2122/` in this folder. It does not count as a trial for any purpose.

## 4. The gate that remains

This entry, with the full disclosure, travels in the review package. **Without Eve's APTO [fit/approved] there is no genesis and no judgment.** Once the APTO arrives, the launch is a single movement with the admitted combination: measurement with exclusivity → verified pause → sealed genesis and run → extraction → material → gates → judgment with the qualified panel → scoring → publication → resumption of the city.

## 5. Closing addenda of commission SN-4-B (2026-12-30 22:00 CET)

- Candidate 2's C7a battery was **PASSED** (6/6, fraction 1.0) — entry in `ASIENTO-PERTURBACION-CAND2.md`.
- Candidate 1's laboratory run (outside admission) was recorded in `ENSAYO-1.md` with its mirror.
- By deactivation order from the coordinator (22:00 CET), **candidate 2's single C7 trial, the panel qualification and the assembly of the disclosure package pass to the watcher's commission**; this commission does not execute them. The C7 trial **has not been consumed** (no folder, no ledger, no ticks: evidence in `ASIENTO-DESACTIVACION-SN4B.md`). The run folder remains prepared with candidate 2 and without a ledger, awaiting Eve's confirmation of the disclosure.
