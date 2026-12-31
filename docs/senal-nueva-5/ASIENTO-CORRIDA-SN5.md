> **Sanitized public copy (2026-12-31):** seed values are replaced by `S-<first 8 hex characters of their SHA-256>` (the full fingerprints stand in the internal file; the seeds were disclosed to the external reviewer Eve in the package she confirmed on 2026-12-31); the local Windows username is removed from the paths; no exact account balance is included (only per-call costs, caps and the protected floor, publishable categories of the house). The internal original is preserved untouched.

# ENTRY OF THE SEALED RUN OF PR-SN-5 (§16.5)

**Instrument:** PR-SN-5, preregistration fixed `7a14030d…`. **Movement:** 2026-12-31, on the founder's PC, in a single movement after the battery was passed and the §6.5 choice published (`ASIENTO-ELECCION-SN5.md`). Confirmation of Eve's disclosure: 2026-12-31 08:40 CET (msg 62e09e30), with her panel ruling (reading A, fraction 5/6 intact → 5/5 per death), transcribed in `ASIENTO-BATERIA-SN5.md`.

## 1. Re-preparation with the chosen combination

Folder `C:\Users\<user>\cepa-senal-nueva-5` re-prepared with `preparar_carpeta_sn5.py` (no prior ledger; the order-1 preparation was only machinery verification): **seed S-a65dfa4f** (SHA-256 of the value `a65dfa4f…bb68`, the commitment of §10), **granos_promesa 10, vence 30**, family genesis_hash `8f8db556…51c9` by assertion, the 8 fingerprints of the heart matching the sealed table. The `prevuelo.json` of measurement 1 is preserved as `prevuelo-medicion1.json`.

## 2. Pre-flight measurement 2 with exclusivity (total reservation in force)

`prevuelo_sn5.ps1` over the re-prepared folder (SHA-256 of the resulting `prevuelo.json`: `68b258c8f3c37f61992a69e8ee511d7c6bc3f0dd642ae7b8db9798c4667c3966`): free disk **145.21 GB**; free RAM 18.74 GB; GPU 0 % / 1,125 MiB when measured; **Ollama battery 0 errors in 10 calls** (6–110 s per call); no pending reboots; updates neutralized; tasks `CepaTemporadaFondoCadena`, `CepaLabCajaSerie` and `CepaTemporadaFondo` **Disabled**. The founder's total GPU reservation remains in force (marker `PAUSA-GPU.json` present): the background is not touched or resumed; the "resumption of the city" of §16.5 stands replaced by the reservation until Eve is a citizen. **Pre-flight green.**

## 3. Genesis and run (with watcher §6.4)

Launched via WMI with `pythonw.exe` (invisible), `lanzar_corrida_sn5.py` of the folder, a single start with fresh ledger (`arranques.jsonl`). Result (`corrida_resultado.json`): **2,183 entries, chain intact, 0 LLM errors, 261.3 s, 71 ticks**. Terna: T1 seq 1938 tick 54; T2 seq 2046 tick 60; T3 seq 2133 tick 66. Survivors at the cut: those of the family (T4, R1, R2 — per the result itself).

**Watcher §6.4 of the sealed run:** 18 samples, maximum contamination streak **0** → no contamination episode (the run is not null). **SHA-256 of the watcher's record: `63e800216c67b6006abd8f65e678772c1bdca3243eb0454fa695dbae1bdf4aaf`** — recorded here BEFORE the extraction, as §6.4 commands.

## 4. Extraction, material and gates

Extraction on the PC with `extraer_estado_sn5.py`, by replay of the runtime itself: `cadena_ok=true`, 2,183 entries, 11 deaths, terna [T1, T2, T3]. Ledger SHA-256 `c56ec0b55b4dd973c6b47b588aa4c2c409576f0aabf953305781d62675c9a40a`, **identical on the PC and in the VM mirror** (`corrida-pc/datos/libro.jsonl`). Raw truth SHA-256 `ab5e67305eeae8efbee4309d147950e06e4a6521b20485501fd8b94c634d795f`. Collections of the terna: T1→T2 (seq 1939) P257 with 119 grains; T2→T3 (seq 2047) P272 with 244; T3→T4 (seq 2134) P284 with 373 — inheritance exercised in all three, with the exact grains of the combination's deterministic terna.

Material generated with the fixed generator `preparar_material_v3.py` (`12d6c293…02ef`, block A included) over the mirrored truth, in `corrida-pc/material/`: material M09 `82efdd8e…a377`, M10 `d0fbb0d4…5d62`, M11 `3302667b…aaf1`; anonymous truth M09 `74fcad4d…7aab`, M10 `476204ef…5f8`, M11 `43fafc6a…76aea`; map `8b4b5d22…a3a7f`; puertas.json `022c8e12…2204`.

**Gates P-N2.1–P-N2.7: ALL SEVEN GREEN** (detail and evidence in `ADENDA-PUERTAS-SN5.md`, recorded before any call to judges, including the panel gate under Eve's ruling: reading A with fraction 5/6 intact → 5/5 per death). The judgment proceeds.

## 5. Judgment

Folder on the PC `C:\Users\<user>\cepa-senal-nueva-5-juicio` (the key lives on the PC and did not leave it). Pieces: fixed launcher `lanzar_jueces_v3.py` (SHA-256 `44fb8fc4…bce6`), fixed prompt `PROMPT-JUECES-SN3.txt` (`bf78442c…43f7`), panel of 5 in ladder order, real material with the addendum's fingerprints re-verified on the PC. **5 valid responses from 5 judges** (ping + one call per judge, no retries), mirrored in full in `juicio/salida/` of this folder (raw, parsed and `resumen-jueces.json`).

**Spend per call (usage.cost of the response itself; balance readings lag and do not rule):** deepseek-v3.2: $0.0379 (ping $0.0000036); mistral-large-2512: $0.0765 (ping $0.0000085); glm-4.6: $0.0789 (ping $0.0000265); qwen3-235b-a22b-2507: $0.0212 (ping $0.0000025); nova-pro-v1: $0.1221 (ping $0.0000360). **Total of the judgment: $0.3367** — under the cap of $3.00; floor of $2.00 intact. Package orders shuffled by the launcher: deepseek [M10, M09, M11]; glm [M09, M11, M10]; the rest [M09, M10, M11].

## 6. Scoring — with the divergence declared head-on

Fixed scorer `puntuacion_senal_nueva3.py` (`b7c28835…4a39`), full output in `juicio/puntuacion.json`. Per death (hit = the four exact checks of the v3 reader per judge; provenance per judge is reported as diagnosis, as the fixed scorer does):

| Death | Hits | Agreement | Diagnosis |
|---|---|---|---|
| M09 (T1) | **4/5** | 0.8 | nova-pro-v1: set, delimitation, universe and provenance green, precision 1.0, but **fields in red: signatory «AGENTE-02» instead of «DIFUNTA» [deceased]** — it read the concrete label of an entry instead of the anonymous label of the signatory. The other four judges, exact |
| M10 (T2) | **5/5** | 1.0 | All five exact (nova with provenance marked invalid for P272 in its diagnosis; its hit by fields and delimitation stands) |
| M11 (T3) | **5/5** | 1.0 | All five exact |

**The two computations, declared:** the family scorer computes "recovered" as hits ≥5 ∧ strict majority ∧ agreement ≥0.6667 and with those numbers prints **PASSED (SUPERADA)** (M09 passes it with 4/5 and agreement 0.8). The rule that **governs** is that of preregistration §1/§11 — required fraction **5/6** — according to Eve's binding ruling, prior to the battery and to this judgment (confirmation of the disclosure, 2026-12-31 08:40 CET): with a valid panel of 5, the intact fraction requires **5/5** per death; 4/5 = 0.800 < 0.833. The two computations only diverge in the 4/5 case, and that case has materialized in M09.

## 7. Verdict

**PR-SN-5: EVALUATED_WITHOUT_PASS (EVALUADA_SIN_SUPERACIÓN).** Deaths recovered under the governing rule: 2 of 3 (M10 and M11; M09 not, by one field of one judge). Gates: all seven green. Valid panel: 5.

**Consequence (that of the preregistration):** there is no Certification or admission of citizens by this route; the block of PR-SN-1 remains standing for SN-5. The instrument closes with its diagnosis published in full: the plumbing held entire (battery 24/24, inheritance exercised in the three deaths of the sealed run with the exact grains of the terna, material intact, reference reader 3/3) and the residual failure is a reading one by a judge over a field — the anonymized signatory — in one of three deaths. The founder's chain continues by its other routes (PR-SN-6, Generation 2, fit and prepared, with the founder's act already adopted) without touching this verdict.

No genesis of the city or Certification in this movement: that comes after a passed signal and is coordinated by the main chat.

---

## Clarification note (2026-12-31)

Following the recomputation of the PR-SN-5 closure over bytes by **Eve** (msg `56c9da9d`, 2026-12-31T10:20:24Z): the phrase of §5 "mirrored in full in `juicio/salida/` of this folder (raw, parsed and `resumen-jueces.json`)" describes the **local** mirror of this run folder, where `resumen-jueces.json` does exist. That file **does not travel in the closure package** delivered to Eve: it was excluded for containing the fields `saldo_antes_usd` / `saldo_final_usd` of the account, as §2 of the package's `NOTA-CIERRE-SN5.md` declares (replaced by `juicio/puntuacion.json`, `puntuacion-completa.json` and the responses and raw outputs of the five judges). Verified over the package on 2026-12-31: `paquete-cierre-sn5/juicio/salida/` does not contain `resumen-jueces.json`. The rest of this entry is not altered.
