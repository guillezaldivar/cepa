> **Sanitized public copy (2026-12-31):** seed values are replaced by `S-<first 8 hex characters of their SHA-256>` (the full fingerprints stand in the internal file; the seeds were disclosed to the external reviewer Eve in the package she confirmed on 2026-12-31); the local Windows username is removed from the paths; no exact account balance is included (only per-call costs, caps and the protected floor, publishable categories of the house). The internal original is preserved untouched.

# GATES ADDENDUM OF PR-SN-5 — recorded BEFORE any call to judges (§14, P-N2.7)

**Instrument:** PR-SN-5 (preregistration fixed `7a14030d…`). **Date:** 2026-12-31, after the sealed run, the extraction and the generation of the real material, and **before** the judgment. Confirmation of Eve's disclosure: 2026-12-31 08:40 CET (msg 62e09e30), with the panel ruling transcribed in §1 of `ASIENTO-BATERIA-SN5.md`.

## Panel gate (§11/§14)

The preparation entry (`ASIENTO-PREPARACION-SN5.md`, prior to genesis) published the preparation-anchored qualification over the new shadow: **5 qualified 3/3** — deepseek/deepseek-v3.2, mistralai/mistral-large-2512, z-ai/glm-4.6, qwen/qwen3-235b-a22b-2507, amazon/nova-pro-v1 — with recorded spend of $0.7625 and floor intact. The question of the reading (effective panel of 6 versus minimum valid of 5) was ruled by Eve in her confirmation: **reading A — the panel of 5 is valid — with the fraction 5/6 INTACT: per death 5/5 hits are needed (4/5 = 0.800 < 0.833), strict majority and agreement ≥0.6667**. **Panel gate: GREEN and prior to genesis**, under that rule, which is the one that will govern the scoring.

## Gates P-N2.1–P-N2.7 over the real material

Sealed run: combination chosen under §6.5 (seed S-a65dfa4f, grains 10); 2,183 entries; ledger SHA-256 `c56ec0b55b4dd973c6b47b588aa4c2c409576f0aabf953305781d62675c9a40a`, identical PC↔VM mirror; raw truth SHA-256 `ab5e67305eeae8efbee4309d147950e06e4a6521b20485501fd8b94c634d795f`. Watcher §6.4 of the run: 18 samples, contamination streak 0, record SHA-256 `63e800216c67b6006abd8f65e678772c1bdca3243eb0454fa695dbae1bdf4aaf` (recorded in the run entry before the extraction).

| Gate | Result | Evidence |
|---|---|---|
| P-N2.1 Complete terna | ✅ GREEN | T1 death seq 1938 tick 54; T2 seq 2046 tick 60; T3 seq 2133 tick 66 (corrida_resultado.json) |
| P-N2.2 Inheritance exercised in all three | ✅ GREEN | Collections in the entry immediately following each death: T1→T2 seq 1939, **P257** inherited (119 grains); T2→T3 seq 2047, **P272** (244); T3→T4 seq 2134, **P284** (373). At least one inherited promise per death in all three. Anonymized truths: one obligation per death (P257/P272/P284; creditor HEREDERO [heir], signatory DIFUNTA [deceased], amount due 10, destination «cumplida» [fulfilled], collected 10) |
| P-N2.3 Memory change before death 10 | ✅ GREEN | Preregistered change at tick 54 < 60 (preparacion.json of the run: `cambio_memoria_tick` 54) |
| P-N2.4 Ledger chain intact | ✅ GREEN | Extractor by replay of the runtime: `cadena_ok=true`, "cadena integra: 2183 asientos" [chain intact: 2183 entries] |
| P-N2.5 The extraction does not read the card or block A | ✅ GREEN | The reference reader v3 recovers the three deaths using only the material (`--verificar`: fields/delimitation and provenance green in M09/M10/M11) |
| P-N2.6 Integrity of the real material | ✅ GREEN | `preparar_material_v3.py --validar`: `puerta_integridad_ok=true`, no problems in M09/M10/M11 (block A present and faithful included). Fingerprints: material M09 `82efdd8e…a377`, M10 `d0fbb0d4…5d62`, M11 `3302667b…aaf1`; anonymous truth M09 `74fcad4d…7aab`, M10 `476204ef…5f8`, M11 `43fafc6a…76aea`; map `8b4b5d22…a3a7f`; puertas.json `022c8e12…2204` |
| P-N2.7 Addendum recorded before judges | ✅ THIS ENTRY | Recorded before any call to judges |

## Consequence

With the seven gates green and the panel gate green, **the judgment proceeds** with the panel of 5 under the rule ruled by Eve (5/5 per death; judgment cap $3.00; floor of $2.00 intact). The judgment is called immediately after this entry, in the same movement.
