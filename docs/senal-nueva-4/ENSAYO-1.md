> **Sanitized public copy (declared):** the seed values in clear text are removed — they stand disclosed to Eve in the disclosure package she confirmed, and their fingerprints remain, recomputable against that package — and the local username in the PC paths. Everything else is complete; the internal original is untouched.

# TRIAL 1 — LABORATORY RUN OF CANDIDATE 1 (OUTSIDE C7 ADMISSION)

**Combination:** candidate 1 — seed [seed — fingerprint in the text] (fingerprint `c58af475735204c60d61c2fd9b241bd73946f13bd8beb46b3d8fe4f6d84ffe5b`), granos_promesa 30, vence 30, 71 ticks. **Folder on the PC:** `C:\Users\<founder>\cepa-senal-nueva-4-ensayo-1`. **Full mirror:** `ensayo-1-cand1-laboratorio/` in this folder (zip SHA-256 `ff27f95248f646836bbe4f156b00885e8974abc05aa7c501bbd757a05c69f837`; ledger SHA-256 `3f89a33e2bdc1ef4f0677d3874805ec1279ddb4f32740b8620f15b140ab5c767`).

## Status of this run (read before its numbers)

This run **is NOT a C7 admission trial and does not count for any admission purpose**, for three recorded reasons:

1. **Candidate 1 is not admitted** (preregistration §6.2, provision R6): under full C6, her deterministic inherited grains are 96/225/357 and death 9 stands at 96 < 100. Neither lowered nor averaged.
2. **It was launched under the order prior to the coordinator's correction** (2026-12-30 21:22 CET) and the orchestrator survived the SSH disconnection that was believed to have aborted it: it ran complete (21:31–21:43 CET) while the correction was already on its way.
3. **Its GPU exclusivity was compromised by an error of this commission itself:** after the start was believed aborted, the city was resumed at 21:23 CET, so the run shared GPU/Ollama with the city's drivers (its duration, 741.9 s against the family's ~270 s in exclusivity, is consistent with that contention). There is no verified pause in force during its launch.

It is preserved and documented in full because Cepa's information is never lost and because Eve's conditions require publishing ALL trials and attempts, including those of non-admitted candidates. Its material is not signal material, is not judged and is not reused.

## Mechanical result (extraction by replay of the runtime itself)

- **Chain intact: yes** (`cadena_ok=true`, 2,102 entries, 11 deaths, terna T1/T2/T3).
- **LLM errors: 0.** OpenRouter spend: $0.00 (local Ollama).
- Starts: only one (`arranques.jsonl`: start with fresh ledger + end; no second genesis).

| Death | Tick | Death seq | Collection seq | Heir | Inherited grains | Inherited promises |
|---|---|---|---|---|---|---|
| T1 | 54 | 1861 | 1862 | T2 | 97 | **P234** (1) |
| T2 | 60 | 1969 | 1970 | T3 | 226 | **P249** (1) |
| T3 | 66 | 2056 | 2057 | T4 | 358 | **P261** (1) |

- Mechanical equivalent of P-N2.2 on its own ledger: **met (1/1/1)** — as laboratory data: candidate 1's combination, with real LLM arms and even with the GPU shared, preserved one inherited promise per death. It does not admit the candidate (C6 rules) nor replace the admitted candidate's C7 trial.
- Survivors at the cut: T4, R1, R2.
- Evidence of the prior pause and of the erroneous resumption at 21:23: `ensayo-abortado-cand1-2026-12-30-2122/` (pause snapshot, verification and resumption). The `prevuelo.json` of this run was written in the first incarnation of the folder, withdrawn at 21:24 when it was preserved, and does not survive; the orchestrator state (`ENSAYO-ESTADO.json`, mirrored) records `prevuelo_hecho=true`, pause 21:22, launch 21:31:16–21:43:38, evaluation and resumption 21:43:53.
- City at the close of the run: resumed by the orchestrator itself at 21:43:53 CET and verified at 21:44 (tasks Running, drivers running, GPU with the city's model loaded).
