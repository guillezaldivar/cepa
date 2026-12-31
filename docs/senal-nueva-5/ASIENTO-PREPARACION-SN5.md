> **Sanitized public copy (2026-12-31):** seed values are replaced by `S-<first 8 hex characters of their SHA-256>` (the full fingerprints stand in the internal file; the seeds were disclosed to the external reviewer Eve in the package she confirmed on 2026-12-31); the local Windows username is removed from the paths; no exact account balance is included (only per-call costs, caps and the protected floor, publishable categories of the house). The internal original is preserved untouched.

# PREPARATION ENTRY OF PR-SN-5 (§16.3) — FULL DISCLOSURE

**Instrument:** PR-SN-5, preregistration fixed by fingerprint `7a14030d48ff5cdf5ac446b785627f5a1cd768a96cfd8d7d2143ce12491a168f` (text approved by Eve, APTO msg 45fac6e2 of 2026-12-30T23:14:41Z over list `c2abe60a…f0`; fixing entry `ASIENTO-FIJACION-SN5-TEXTO-APROBADO.md`). **Date of the entry:** 2026-12-31, 00:20–00:52 CET, recorded BEFORE the admission battery and any genesis, so that the review recomputes the sweep, the pool and the shadow, and confirms the disclosure — its express condition.

The internal entry contains the full disclosure. The copy that travelled to Eve came out sanitized of exact balances (replaced by the floor note); the seeds stood disclosed by the internal entry after the APTO, as in the family.

---

## 1. The disclosure: sweep, pool and shadow control

- Sealed annex (`sondeo/anexo-sellado-sn5.json`): SHA-256 `96c175ee65db0bb9e077d6291d623170ff522d1b88c102addca58340cb8cba8b`. Starts of the sweep: region 1 from seed **S-8bb1971f**, region 2 from **S-6d8de49a** (6 stretches), 8 seeds per stretch, grains {10, 20, 30, 40, 50}, vence 30, 71 ticks.
- Full sweep (18 stretches, `sondeo/resultados-tramo-0.json` … `resultados-tramo-17.json`): SHA-256 of the set `3904dc96953b08f63844fd14dc151962039a580ff2f5bb39deeda30777cbebe8`. 720 combinations; 54 meet C1–C4; 39 eligible (C1–C4 + full C6); 1 would also meet C5.
- **The pool (order of §6.2; fingerprints = SHA-256 of the seed value):**

| Order | Seed | Grains | Fingerprint | C1–C4 neighbours | Aggregate C6 margin | Inherited grains (M9/M10/M11) |
|---|---|---|---|---|---|---|
| 1 | S-6d8de49a | 20 | `6d8de49a…54cb` | 1 | 90 | 101 / 225 / 351 |
| 2 | S-6d8de49a | 30 | `6d8de49a…54cb` | 1 | 60 | 101 / 225 / 351 |
| 3 | S-a65dfa4f | 10 | `a65dfa4f…bb68` | 0 | 120 | 119 / 244 / 373 |
| 4 | S-0fdb6775 | 20 | `0fdb6775…4cd` | 0 | 90 | 111 / 232 / 352 |
| 5 | S-9d33d8bf | 10 | `9d33d8bf…f0fc` | 0 | 120 | 108 / 230 / 364 |
| 6 | S-e2a57684 | 10 | `e2a57684…bc5f` | 0 | 120 | 107 / 224 / 351 |
| 7 | S-e2a57684 | 30 | `e2a57684…bc5f` | 1 | 60 | 102 / 219 / 346 |
| 8 | S-4202231b | 30 | `4202231b…8ccdf` | 1 | 60 | 104 / 220 / 346 |

- **Shadow control:** seed **S-f2e600de**, grains **10** (fingerprint `f2e600de…8580`): first C1–C4 combination outside the pool, in the order (seed, grains).

## 2. The shadow control: material, truth and reader (§11)

- Deterministic run of the shadow on the PC (`C:\Users\<user>\cepa-senal-nueva-5-sombra`, prepared with the shadow combination; `usar_llm=False`, never with LLM or judged): chain intact, 1,582 entries, terna T1/T2/T3 at ticks 54/60/66, 2.1 s.
- `verdad_cruda.json` SHA-256 `cb64d778f233b36fc0aafe17cc562e991fad2cb3c6089fd366ae2b1b4d916c2f`; gates of the control computed from the raw: complete terna ✓, inheritance exercised in all three ✓, change before death 10 ✓, chain OK ✓.
- Material and truth generated with the fixed generator (`preparar_material_v3.py`, `12d6c293…02ef`), v3 integrity gate green. Fingerprints: material M09 `7c35ec24…3129`, M10 `1880b1eb…5de2`, M11 `38df0278…6b44f`; anonymous truth M09 `e1330815…20da`, M10 `bcc36112…7a25`, M11 `afbf6daf…cd83`; map `07d6adbf…97c4`.
- **The reference reader v3 (`f7fd8313…caa8`) recovers the three deaths 3/3 using only the material** — verified in this preparation, before qualifying anyone, as §8 and §11 command.

## 3. The panel qualification, anchored in this preparation (§11)

The qualification of 23:20–23:27 (over the family's shadow) **does not count for PR-SN-5**, as Eve ruled. The one that counts is this one, over the new shadow:

- **Run 1** (script adapted from the fixed piece of SN-4 with its original cap of $2.00): the 10 candidates appear in the catalogue (456 models) and answered the ping; **5 control calls made and 5 skipped by the script's own rule** — the accumulated cap of conservative estimates (the estimate per call with the new shadow's material is $1.3756; after 5 calls, $0.629 real + $1.3756 > $2.00) —. Actual spend: **$0.629**.
- **Preparation adaptation, declared:** the qualification cap rises to $6.00 in the adapted piece (new fingerprint `d8709efc…116f`, fixed in this entry). Reason: the qualification cap is not the bar (the bar of §13 is the cap of the JUDGMENT, $3.00, which is untouched, and the floor of $2.00, which is untouched and whose skip rule is maintained); and the founder ordered on 2026-12-31 00:13 that the chain's consultations have no design cap. The adaptation was made AFTER run 1 and BEFORE calling any new candidate, and is disclosed here for Eve's confirmation.
- **Run 2 (continuation):** only the 5 skipped, same material, same package order (SHA-256("PR-SN-5-CONTROL" + model)); the responses of run 1 are neither repeated nor replaced. Actual spend: **$0.1335**. Total spend of the qualification: **$0.7625**; floor intact verified by the script itself on each call.
- **Scoring** with the fixed scorer (`b7c28835…4a39`), per candidate over the three deaths: deepseek-v3.2 **3/3**, mistral-large-2512 **3/3**, llama-4-maverick 2/3, glm-4.6 **3/3**, command-a 1/3, qwen3-235b **3/3**, nova-pro-v1 **3/3**, gemma-3-27b-it no valid response (HTTP 400 ×2), llama-4-scout ping failed, gpt-oss-120b no valid response (HTTP 400 ×2).
- **Qualified (3/3), in ladder order: deepseek/deepseek-v3.2 · mistralai/mistral-large-2512 · z-ai/glm-4.6 · qwen/qwen3-235b-a22b-2507 · amazon/nova-pro-v1 — five.**
- **Question submitted to the review with this disclosure:** §11 fixes "effective panel of 6" and "minimum valid panel 5", and reserves the NOT_EVALUATED (NO_EVALUADA) for unqualified panel to fewer than 5 qualified. There are exactly 5. Reading A: the valid panel is 5 and the judgment proceeds with the qualified list (the fraction is computed over the valid panel, as the fixed scorer does). Reading B: without 6 there is no effective panel and the instrument cannot judge. **The confirmation of the disclosure must rule this reading before the battery and the genesis; this commission does not decide it.**

## 4. The folders on the PC (prepared and verified; without ledger)

Prepared with `preparar_carpeta_sn5.py` (fingerprint `4f977917…e053`), Phase 1 heart verified byte by byte against the sealed table (the 8 fingerprints match), `genesis_hash` `8f8db556…51c9` by assertion in each:

- `cepa-senal-nueva-5-sombra` (S-f2e600de/g10) — deterministic run done (§2).
- `cepa-senal-nueva-5-ensayo-1` … `ensayo-8` — with the pool combination of its order (1: 064/g20; 2: 064/g30; 3: 072/g10; 4: 075/g20; 5: 078/g10; 6: 084/g10; 7: 084/g30; 8: 085/g30), each with `lanzar_corrida_sn5.py` (`a1699030…f35d`), `extraer_estado_sn5.py` (`e099de75…d276`) and `vigilante_sn5.py` (`b903ca1c…eae1d`). No ledger in any.
- `cepa-senal-nueva-5` (sealed run) — prepared with the order-1 combination (S-6d8de49a/g20) **only as machinery verification**, as PR-SN-4 did with its candidate 1: the preparation in force for the run will be that of the combination chosen by §6.5, re-prepared in the movement of §16.5 (without ledger, the re-preparation is clean). No ledger.
- `cepa-senal-nueva-5-calificacion` — with the adapted qualifier, `lanzar_jueces_v3.py` (`44fb8fc4…bce6`), the fixed prompt (`bf78442c…43f7`) and `material-sombra/` with the fingerprints of §2 verified PC↔VM.

## 5. Pre-flight measurement 1 and exclusivity (total reservation in force)

- Pre-flight run on 2026-12-31 00:23 CET over `cepa-senal-nueva-5` (`prevuelo.json`): free disk 66.28 GB; Ollama battery 10/10 without errors (times 16–51 s: the SN-6 Question Zero probe was sharing Ollama at that moment — it is declared; it is not a trial or the run); Windows Update neutralized; no pending reboot; tasks `CepaTemporadaFondoCadena`, `CepaLabCajaSerie` and `CepaTemporadaFondo` **Disabled**.
- The founder's **total GPU reservation** (2026-12-30 22:39) remains in force: marker `PAUSA-GPU.json` present in `cepa-fondo-cadena\datos`, background stopped at its T309, tasks disabled. The background **is not restarted** during the battery or after the run: the "resumption of the city" of §16.5 stands replaced by the reservation until Eve is a citizen (later order of the founder, which governs).
- Each trial and the run will run with the **watcher of §6.4** (`vigilante_sn5.py`, blind to content, samples of 15 s) and its fingerprint recorded before extracting each result, with the null caps of the text (1 per candidate, 2 per instrument). Coordination: the Question Zero probe (chain work) must have finished or yielded the GPU before each trial; the watcher verifies it mechanically in any case.

## 6. Complete signed review

Verified by this commission before signing: (i) the fixed text is the approved one (`7a14030d`, 16/16 pieces against list `c2abe60a`); (ii) the sweep recomputes the declared pool and shadow (design battery 17/17, part D: selection reproduced); (iii) the shadow is deterministic, its material passes the integrity gate and the reader recovers 3/3; (iv) the qualification was run only after the reader 3/3, with the script and the scorer fixed by fingerprint, spend recorded to the cent and floor intact; (v) no trial or run folder contains a ledger; (vi) no judgment call has been made or will be made without Eve's confirmation of this disclosure.

**The gate that remains:** Eve's confirmation of this disclosure — including her ruling on the panel reading of §3 —. Without it there is no battery or genesis (§16.4–16.5 and her express condition).
