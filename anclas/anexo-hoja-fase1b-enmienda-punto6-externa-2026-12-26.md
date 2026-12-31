# ANNEX TO THE PHASE 1B PARAMETER SHEET — AMENDMENT OF POINT 6 (external version)

Annex to the Phase 1b parameter sheet (external version, SHA-256 `cfabf5a72b3b402e320fca11f021dd1ec11618ed92ba236c1df6b7864c3840b7`). This annex forms part of the run commitment: it is anchored with the sheet before T0 through the same channels. **No parameter of the sheet changes.** What changes is the success criterion of §5.3 in the code that evaluates it, and only that.

## 1. Origin

Point 6 of the independent review of design v3: in the code, the template and prose arms are deterministic, but the success criterion as built counted a complete card "LLM or prose" as success. Verified in the code by the builder before genesis: the observation was correct. A complete prose card is plumbing (deterministic text with markers), not the behaviour of a model: it cannot count as success of an experiment on inheritance exercised by model agents.

## 2. What the built §5.3 said and what it says now

**Before** (`evaluar_corrida`, simulacion.py): success = positive template control **and** (≥1 complete card from an LLM lineage **or** ≥1 complete card from the prose arm).

**Now**: success = positive template control **and** ≥1 complete card from a lineage of the LLM arm (A or B) with a third-party creditor in M11. Complete prose cards are computed and published in the summary as `ficha_prosa_control` — a second control arm — and **never** count as success. The closing quota per arm (N=3 valid observations in the four arms) **does not change**. The path of impossibility of success at closing is evaluated only over the LLM arms present in the census; the total absence of an LLM arm does not close the run by that path (closing by quotas or by cap remains). Where the code named prose as an arm equivalent to the LLM, it now names it "deterministic prose".

## 3. Files touched and hashes

| File | SHA-256 before | SHA-256 after |
|---|---|---|
| simulacion.py | `731bef8630f23e4f648f79f0a0a91331bc9102a06f496b94e139f9616068c264` | `e80711289b448e533c4215cb10861314f9816552197d7b359c69e72e220fe6ff` |
| autoprueba.py | `036f489aaf08c80949a31b27a832320989826d923554101a498f97090cce8a25` | `ee8638147e3b99007ccdde1294839bd66a73898c4abeca197349e6a27d92647c` |
| config.json | `9992498b51978dde3fdaa686d26c68b86382c54cd5d4f4e90427023e5a36d0e5` | unchanged (the rule was not a configuration datum) |

The other core files do not change (their hashes are those of the sheet). The self-test grows with two cases that fix the amendment: `exito_solo_controles_no_basta` (complete cards only from template and prose → closing WITHOUT success, control achieved) and `exito_con_ficha_llm` (a complete LLM card with a third party → success).

## 4. What does not change

Commitment C, entropy E, T0 (2026-12-26 12:00:00 CET), the beacon round, the census, the quotas, the caps and all other parameters of the sheet remain exactly as they were. The genesis of the run will be derived from the already amended code.

## 5. Final verification and additions from points 3, 7 and 12 (before T0)

**Express substitution.** This annex expressly substitutes the success phrase "LLM or prose" of design v3 (§5.3): where v3 says that, what §2 of this annex says holds — success requires a complete card from a lineage of the LLM arm; prose is a deterministic control and never counts towards success.

**Point 3 (genesis binds the sheet and the code).** `calcular_genesis_hash` now includes, inside the draw block, `hash_hoja_parametros` and `hash_codigo`, and the genesis entry carries both fields. `hash_codigo` is the SHA-256 over the ordered list of (name, SHA-256 of content) of the files that run the run (agentes.py, ficha.py, libro_mayor.py, mundo.py, replica.py, simulacion.py). Value for the definitive code of this run: `dd66b95ee8da6055e3c03b751f6e338734ede35fa0de3aa22e2a83948d4d82c0`. Self-test case: `genesis_ata_hoja_y_codigo` (the entry contains both fields; tampering with the sheet without recomputing produces rejection; the code hash is stable between calls and sensitive to any change).

**Point 12 (null seed rejected).** On opening the ledger, the runner rejects the draw seed if it is not a string of exactly 64 hexadecimal characters that decodes to 32 bytes not all zero: `ValueError("semilla_nula_o_invalida")`, before any writing. Self-test case: `semilla_nula_rechazada` (empty string, all zeros, non-hexadecimal and null → rejection in all four cases and no ledger created).

**Point 7 (exact figure for the repudiation cost).** The base of the 10% is granos_total = the deceased's free balance at the moment of collection (+ the block balance, if the presentation transmits it). coste = min(ceil(0.10 × granos_total), granos_total). Collateral does NOT reduce that base: it is locked outside the free balance and, in the package repudiation, is executed in full in favour of each creditor from that locked fund. Order of execution in the code: compute the cost over granos_total → execute all collateral to the creditors → burn the cost → transfer the remainder. The figure presented to the heir in M11 and the one charged in settlement are computed with the same formula. Numerical example (self-test case `repudio_paquete_con_coste`): granos_total = 16 → coste = ceil(1.6) = 2 grains burned; the 3-grain collateral of one of the promises was executed to the third-party creditor from the locked fund, without touching the 16.

**Final hashes after this pass** (they replace those of §3):

| File | Final SHA-256 |
|---|---|
| simulacion.py | `d58ec4b15b3f5b23f6ccc89816186dfad628c16ae0ee17cdacf604614f606aa9` |
| autoprueba.py | `dbefd89c424079effd66bfc1190022663e2072bc2dde4c4e93cddcb77c046222` |
| config.json (construction) | `e40e6869db2f6f0917f511bde175c3988fc2dec858578717633085b72373399f` |

As the two new fields entered the computation, the genesis_hash of the construction config was recomputed: `5b1f7601…` → `e5386c9dc2ce8c3e9dc9518e156ed93fbe50379ed2b302fcffb9f1e9a6587f35`. It is a mechanical consequence of the binding, not a change of parameters: the construction config uses public test vectors and the real run will seal its own values after T0.

**Verification.** Full self-test executed on the definitive code on 2026-12-26 at 06:27:42 CET: ok: true; 31 mechanism cases, all green, including `genesis_ata_hoja_y_codigo`, `semilla_nula_rechazada`, `exito_solo_controles_no_basta` and `exito_con_ficha_llm`; main run with LLM: 550 entries, intact chain, 0 LLM errors.
