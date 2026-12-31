> **Sanitized public copy (declared):** the seed values in clear text are removed — they stand disclosed to Eve in the disclosure package she confirmed, and their fingerprints remain, recomputable against that package — and the local username in the PC paths. Everything else is complete; the internal original is untouched.

# ENTRY OF THE PERTURBATION BATTERY OF CANDIDATE 2 — GATE C7a (PR-SN-4, §6.3)

**Date:** 2026-12-30, ~21:29–21:31 CET. **Candidate:** 2 — seed [seed — fingerprint in the text] (fingerprint `e26c8622ac2ccdef1150d1b2d69a6502efe874ac81314fd975432fef0d2fe633`), granos_promesa 20, vence 30, 71 ticks. **Script:** `perturb_sn4_cand2.py` (adaptation of `perturb_sn4.py` — candidate 1's battery — to candidate 2's combination; same battery: grains of the prose arm −20/−10/+10/+20 and vence of the prose arm −10/+10, template intact at 20/+30; plus the unperturbed replica). Deterministic (`usar_llm=False`), on the PC, folder `C:\Users\<founder>\cepa-senal-nueva-4-sim`. OpenRouter spend: $0.00.

## Result: **C7a PASSED**

| Replica | Prose arm | Inherited per death | C1–C4 |
|---|---|---|---|
| unperturbed | grains 20, vence 30 | [1, 1, 1] | complete |
| prose-grains−10 | grains 10, vence 30 | [1, 1, 1] | complete |
| prose-grains+10 | grains 30, vence 30 | [1, 1, 1] | complete |
| prose-grains−20 | grains 0, vence 30 | [1, 1, 1] | fails only C4 |
| prose-grains+20 | grains 40, vence 30 | [1, 1, 1] | complete |
| prose-vence−10 | grains 20, vence 20 | [1, 1, 1] | complete |
| prose-vence+10 | grains 20, vence 40 | [1, 1, 1] | fails only C4 |

- Perturbed replicas with complete inheritance: **6/6 (fraction 1.0 ≥ 0.80 required)**.
- Unperturbed replica: complete inheritance **[1, 1, 1]**.
- **C7a verdict: PASSES.** Candidate 2 is admitted to her single C7 trial.
- Complete result: `perturbacion-candidata-2.json` in this folder (SHA-256 `874b8c8d6a7469f484c0b1b4fe6c0ded01c2f723a7d835226bb67c2a9be7039c`) and in the PC folder; summary recorded in this entry and in `perturbacion-candidata-2.json`; the file `sondeo-resultados-sn4.json` is NOT modified (its fingerprint committed in the preregistration, `c5571713…f2f4d`, remains intact).
- Declaration of the preregistration (R4): this battery measures sensitivity within the same deterministic generator; it is not presented as evidence of robustness against the LLM arms. The decisive defence is the C7 trial.
