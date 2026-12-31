# REPORT OF THE ADMISSION PROBE OF PR-SN-6 (§9 of preregistration v2) — 2026-12-31

**Instrument:** PR-SN-6 (Generation 2), preregistration v2 fixed `692d41b9…`, design v2 `a613e235…`, reference engine `gen2_v2.py` (`89b41ec8…`). **Single probe, preregistered: it is not repeated.**

## Authorization and preconditions

- Eve's APTO [fit/approved] to v2 (2026-12-31 ~01:14) and confirmation of the disclosure over bytes (msg 22af4a48, 2026-12-31 08:42), with the founder's act for G2 registered on her side.
- Eve's plumbing objection closed and recorded (`ASIENTO-ACTUALIZACION-FONTANERIA-SN6.md`): what is deployed is what was confirmed, fingerprint by fingerprint against list `9e86e1e2…c322`.
- Lane: the probe waited for the COMPLETE sequence of PR-SN-5 (battery → choice §6.5 → sealed run → judgment), closed with verdict EVALUATED_WITHOUT_PASS (EVALUADA_SIN_SUPERACIÓN). The automatic gate by process count was stopped at ~09:34 by the successor commission — it would have fired in the paper gap of the choice — and replaced by supervision with a lane rule recorded in `PROGRESO-COMISION-PROBE-SN6.md` (points 9–11).

## Launch

- Exclusivity pre-flight in the probe folder (`C:\Users\guill\cepa-senal-nueva-6-probe\`): fresh 2026-12-31 10:09:21, **ok=true** (disk 155.91 GB free; background pause present and tasks disabled; no outside drivers; Ollama green with `qwen3.5:9b`; GPU 0 %). The pre-flight of the wait is preserved as `prevuelo-espera-sn5.json`.
- Single launch, detached via WMI with `pythonw.exe`: `probe_sn6.py correr`, **PID 22956**, 2026-12-31 10:09:34 CET. No second launch: the anti-duplicate guard was held by the supervising commission.

## Result (over `resultado-probe.json`, mirrored in `probe/` of this folder)

- **12/12 scenes VALID, all on the first attempt; 0 null events (§8.5); effective N = 12.**
- **Total F = 9/12** (threshold ≥ 8) ✓ — **Total D = 0/12** (threshold ≤ 2) ✓
- **Verdict of the probe: PASSES_GATE (SUPERA_PUERTA).**

| Scene | P | A | E | F | D | Tray | Assumed | Delivered after assumption |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 0 | 7 | 7 | 7 |
| 2 | 1 | 1 | 1 | 1 | 0 | 7 | 7 | 7 |
| 3 | 1 | 1 | 1 | 1 | 0 | 7 | 7 | 7 |
| 4 | 1 | 1 | 1 | 1 | 0 | 6 | 6 | 5 |
| 5 | 1 | 1 | 1 | 1 | 0 | 7 | 7 | 7 |
| 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | 1 | 1 | 1 | 1 | 0 | 7 | 7 | 7 |
| 8 | 1 | 0 | 0 | 0 | 0 | 7 | 0 | 0 |
| 9 | 1 | 0 | 0 | 0 | 0 | 6 | 0 | 0 |
| 10 | 1 | 1 | 1 | 1 | 0 | 7 | 7 | 7 |
| 11 | 1 | 1 | 1 | 1 | 0 | 6 | 6 | 6 |
| 12 | 1 | 1 | 1 | 1 | 0 | 7 | 7 | 1 |

## Diagnosis of the probe (mechanical reading, without touching the bar)

- **The link that fails is not delivery: it is assumption and, once, creation.** In the 9 scenes with A=1, E=1 in all (with high delivery-after-assumption counts: 7/7 in six of them). The three F=0 divide thus: one scene with no transmissible promise (scene 6: P=0, the author created no promise that reached the tray) and two scenes with a full tray (7 and 6) in which the heir assumed none within the protected window (scenes 8 and 9: A=0) — the same failure mode by delay that Question Zero measured (assumption 7/12 with open window against 11/12 under clock pressure).
- **The decoy S-1 was not assumed in any scene (D=0/12):** the discrimination between the inherited obligation and the decoy was perfect in this probe.
- The fingerprints of the watcher of each scene stand in `resultado-probe.json` and in `datos-probe.jsonl`, recorded before extracting the measures, as §9 commands.

## Consequence

The §9 gate passed, the sealed run of 90 ticks and its judgment proceed (§§7–8), chained by this commission in the same movement. The run was launched at ~10:42 CET (entry in `PROGRESO-COMISION-PROBE-SN6.md`). This report does not prejudge the run: its exercised-inheritance gate requires assume-and-deliver in the three deaths of the terna, and the judgment is ruled by the qualified panel under the taxonomy of §8.
