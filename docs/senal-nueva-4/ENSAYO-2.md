> **Sanitized public copy (declared):** the seed values in clear text are removed — they stand disclosed to Eve in the disclosure package she confirmed, and their fingerprints remain, recomputable against that package — and the local username in the PC paths. Everything else is complete; the internal original is untouched.

# TRIAL 2 — C7 ADMISSION TRIAL OF CANDIDATE 2 (PR-SN-4, §6.4)

**Combination:** candidate 2 — seed [seed — fingerprint in the text] (fingerprint `e26c8622ac2ccdef1150d1b2d69a6502efe874ac81314fd975432fef0d2fe633`), granos_promesa 20, vence 30, 71 ticks. **Folder on the PC:** `C:\Users\<founder>\cepa-senal-nueva-4-ensayo-2`. **Full mirror:** `ensayo-2-cand2/` in this folder (zip SHA-256 `84b94869dad0406dcdba6ea979fae39b70befcbdb1f2e88901b7e29c55d671ab`; ledger SHA-256 `7d298c72e9c4284c876871de75dec83c6df8c0cd5697f2d3b084984024da5028`, identical PC↔VM). **Executed by:** the forced-continuation commission of the watcher `vigia-cadena-ciudadana` (pass of 2026-12-30 21:57; stall threshold of 10 min), after verifying the anti-duplicate guard (see §1).

## 1. Anti-duplicate guard (before trialling)

Verified on the PC at 22:00:30 CET and in the SN-4 folder: **there was no C7 trial of candidate 2 in existence or in progress** — `cepa-senal-nueva-4*` folders on the PC: only the run folder, `…-calificacion`, `…-consulta`, `…-ensayo-1` (candidate 1's laboratory run), `…-sim` and `…-sombra`; python processes: only the review web server and the city's two drivers. The previous commission B had shown ~30 min without file activity. This single trial was therefore launched.

## 2. Mechanical result (extraction by replay of the runtime itself): **DOES NOT PASS**

- **Chain intact: yes** (`cadena_ok=true`, 2,149 entries, 11 deaths, terna T1/T2/T3).
- **LLM errors: 0.** OpenRouter spend: $0.00 (local Ollama).
- Starts: only one, with fresh ledger (`arranques.jsonl`: start 22:09:46 + end 22:25:41 CET). Duration of the run: 954.5 s.
- Preparation verified in the trial itself (`preparacion.json`): seed [seed — fingerprint in the text], fingerprint `e26c8622…fe633`, arms 20/+30, family genesis_hash, sealed code verified against the table.

| Death | Tick | Death seq | Collection seq | Heir | Inherited grains | Inherited promises |
|---|---|---|---|---|---|---|
| T1 | 54 | 1907 | 1908 | T2 | 140 | **none (0)** |
| T2 | 60 | 2015 | 2016 | T3 | 244 | **P269 (1)** |
| T3 | 66 | 2101 | 2102 | T4 | 399 | **none (0)** |

- Mechanical equivalent of P-N2.2 on its own ledger: **NOT met (0/1/0)** → verdict of the trial: **DOES NOT PASS** (`evaluacion_ensayo.json` of the mirror: `pasa_PN22_equivalente=false`).
- Survivors at the cut: T4, R1, R2.

## 3. Circumstance declared without cosmetic cover: exclusivity was compromised

§6.4 of the preregistration requires the trial "with pause and GPU exclusivity as in the family". The pause was executed and verified at 22:02:11 CET (`PAUSA-GPU-verificacion.json` of the mirror: GPU 0 %, Ollama with no model loaded, tasks `CepaTemporadaFondoCadena` and `CepaLabCajaSerie` disabled, no driver alive) and the pre-flight measured 0 errors in 10 calls. **But at 22:07:17 CET the task `CepaTemporadaFondoCadena` was re-enabled and relaunched by an agent outside this commission** (LastRunTime 22:07:17; its driver, pid 11324, already appears in the process inventory of the `prevuelo.json` itself and stayed alive throughout the trial), and the immediate re-pause prior to launch that this commission attempted at 22:09:44 failed because the PowerShell execution policy rejected the `.ps1` scripts invoked without `-ExecutionPolicy Bypass` in that combined order (error recorded in the order's output). The trial therefore ran **sharing GPU/Ollama with the city's driver** — its duration, 954.5 s against the family's ~270 s in exclusivity, is consistent with that contention, as already happened with trial-1 —. The city was left resumed and verified at the close (22:26:25 CET: both tasks Running, drivers running; `REANUDACION-GPU.json` of the mirror).

## 4. Status of this trial (a decision this commission does NOT arrogate to itself)

By its mechanical result, the trial **DOES NOT PASS**. By its circumstance, **it did not meet the exclusivity condition that §6.4 itself preregisters**. Both things stand recorded in full, and the question of whether this trial consumes candidate 2's single C7 trial or whether it should be repeated under verified exclusivity is put expressly to Eve in the disclosure package and to the founder via the main chat: this commission does not repeat it on its own (if the trial counts, repeating it would violate "a single trial per candidate"; if it does not count, the repetition requires the same bar and real exclusivity) and does not declare PR-SN-4's admission closed in either sense. What does stand fixed: **there is no genesis and no signal run** — this trial does not admit the combination, and there is no confirmation from Eve of the disclosure (her binding condition 2) — and no judgment has been consumed.

## 5. Publication

This entry, with its result and its circumstance, forms part of the full publication of the admission trials required by Eve's condition 3 and §17 of the preregistration, together with TRIAL-1 (laboratory, candidate 1, outside C7 admission).
