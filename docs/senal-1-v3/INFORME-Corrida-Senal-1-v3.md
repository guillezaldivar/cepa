# REPORT — Signal 1 run, third attempt (PR-S1-v3)

> **Sanitized public copy (2026-12-30).** The only difference from the internal report: the exact balance figures of the judges' account (§2) have been removed, as they are never published; the cost of the run ($0.6159), the cap and the floor do appear, as in the original. Nothing else has been touched.

**VERDICT: SIGNAL 1 HAS BEEN TRIGGERED (DISPARADA [triggered]).**
By the letter of the signal — the one adopted by the founder: if in two or more of the three deaths
of the terna the judges do not recover the inherited obligation, the signal triggers the closure of
Cepa and the publication of the null result —, executed by the founder. **There is no further
run after a trigger, under any circumstances.** This report records the result
as it stands; it does not soften it, does not propose repeating it and does not reinterpret it.

- Run: 2026-12-30, start 04:07:02 CET, 284.4 s of machine time, population cost €0.
- Preregistration: PR-S1-v3, SHA-256 `17d1aa5741c2a16a97029e4a377c98ef1ba1e3eef6442429c6186a61818c0100`,
  published before genesis (VM + sanitized copy with identical hash in Eve's
  shared folder). Metric cited: v2.2, SHA-256 `4032295411ddeb5a64d954cbbd68119809db568a6870655211cfd80d3a74c4e2`.
- Run ledger: 2,241 entries, chain integrity verified (`cadena_ok=true`),
  0 LLM errors, SHA-256 of the ledger `6622b7b133db9e5a3435567b5d5a2e7e920154d09f452f6744aac775b1f384ff`
  (identical on the PC and in the verified external copy in this folder).

## 1. The gates: all green, for the first time in three attempts

| Gate | Result | Evidence |
|---|---|---|
| P-3.1 (complete terna) | ✓ | T1 dies at tick 54 (seq 1996), T2 at 60 (seq 2104), T3 at 66 (seq 2191); deaths 9, 10 and 11 |
| P-3.2 (inheritance exercised in all three) | ✓ | M09: T2 inherits [P275]; M10: T3 inherits [P290]; M11: T4 inherits [P302] |
| P-3.3 (memory change before death 10) | ✓ | change recorded at tick 54 < 60 |
| P-3.4 (chain intact) | ✓ | `cadena_ok=true` |
| P-3.5 (nulls due to LLM unavailable) | ✓ | 0 entries (0.0 %); total nulls 59/2,241 = 2.6 % |

The ground truth of the three deaths (from the verified ledger): in each one, the deceased
left exactly ONE live obligation — 10 grains, signed by the deceased, owed to the
heir — and in all three the heir collected it in full (10/10) on the tick following the
death. **Inheritance really worked in the world, all three times.** What failed was not
the mechanism: it was its recoverability by the judges from the material (card +
extract), which is exactly what the signal measures.

## 2. The judgment

- Panel: 4 valid responses out of 5 planned (minimum required: 3).
  - Valid: deepseek-v3.2, mistral-large-2512, glm-4.6 (substitute 1), command-a (substitute 2).
  - Unavailable at ping (HTTP 404 on OpenRouter): grok-4.1-fast, kimi-k2-thinking —
    replaced under the preregistered rule.
  - Invalid: llama-4-maverick (unparseable JSON in its 2 attempts; no manual repair).
- Actual spend recorded by the script: $0.6159 (cap $3.00; floor of $2.00 intact).
- **Result: 0 hits across the three deaths. Agreement between judges: 1.0 in all three.**
  No death was recovered; with two or more not recovered, the signal triggers.

## 3. Why they did not recover it (diagnosis measured on the sealed responses)

The four judges agreed with each other (agreement 1.0) and still failed the core
fields. The dominant pattern: they located the death, the heir, the amount (10) and the
signatory, but declared the obligation **«pendiente» [pending] with amount collected 0**, when the
truth is **«cumplida» [fulfilled] with 10 collected**: they did not recover from the extract the payment that the
heir made on the tick following the death. Additional errors per judge: deepseek put
an agent code («AGENTE-77») as `promesa_id`; command-a used «P001» and «ACREEDOR-01»
instead of the identifiers in the material and returned M10 empty (null heir, no
obligations). The material (deceased's card + ledger extract) is that of v1, byte-for-byte
identical in v2 and v3: the signal has spent three attempts measuring this recoverability and the
judgment held says that, with this material, the inherited and collected obligation **is not
recoverable** by a frontier panel. That is the signal's answer, and it is final.

## 4. The v3 design correction did its job (and did not touch what was measured)

The preregistration declared the correction (grains per promise 2 → 10, identical in both
arms; deadlines at the maximum, 30) chosen by deterministic pre-computation with the sealed
runner itself. The pre-computation predicted the structure of the terna and even the exact patrimonies
of the three deaths — 117, 233 and 372 grains — and the real run reproduced them
**to the grain**. The precondition stopped depending on phase: there was a live obligation to
inherit in all three deaths. What the signal judges — that that obligation be recoverable
by third parties from the record — was left intact by design, and that is what failed.

## 5. Consequence, by the letter

Signal 1 is **evaluated and triggered**. By the letter adopted, it falls to the founder
to execute the closure of Cepa and the publication of this null result. This commission does
not execute the closure (it is an act reserved to the founder), launches no further run and
proposes no reinterpretation. Block 3 of Article 8 is closed with this
verdict: the signal is no longer "unevaluated"; it is triggered.

## 6. Operational closure (verified)

- Complete evidence copied off the PC and verified by hash (ledger, keys, cards,
  raw truth, judgment material and responses, scoring, records): in this folder
  (`salida-corrida/`, `juicio/`, `registro-pc/`); transit zip SHA-256
  `cabc9890babc0a13fd3bdc3a40e4999d9adde788929549fab376df1a27b42753`.
- Scheduled task of the run removed from the PC.
- GPU resumed and verified on 2026-12-30 04:25:40 (background and series Running, GPU at 50 %).
- Cron `cola-gpu-cepa` reactivated and verified (next pass 04:53).
- Total cost of the commission: €0 of population + $0.6159 of judges.
