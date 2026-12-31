# INSPECTION OF THE JUDGED MATERIAL — SIGNAL 1, THIRD ATTEMPT (PR-S1-v3)

**Object:** to determine, with documentary evidence, where the heir's payment stops being recoverable for a reader of the material delivered to the judges of run PR-S1-v3 — the strong route requested by Eve's opinion on the draft of the founder's act (Eve's opinion, msg `66bcde85`, objection 1: the entry proves inheritance collected 10/10 and judgment 0/3, but does not prove that the payment was unrecoverable from the material).

**Method:** deterministic inspection, with no model, of the run ledger, of the material delivered to the judges, of the ground truth, of the material generator, of the prompt, of the sealed responses and of the scoring script. Everything stated below was recomputed in this inspection on the files cited, fixed by fingerprint in §5.

**Conclusion, up front:** the plumbing reading is **supported by the evidence**, and in a more precise and stronger form than the initial diagnosis: the payment was in the ledger and was in the extract, but (A) the anonymizer **erased the matching key** (the P### identifier), replacing it with an agent-shaped code, contrary to what the generator itself declares; (B) the death card **stated as "TRUTH" the pre-payment state** («pendiente en el heredero (0/10)» [pending with the heir (0/10)]), because it is a snapshot of the tick of death and the payment occurred on the following tick; and (C) under the preregistered scoring rule, **no response producible from the material could score**: the truth is pinned to "P275", an identifier that appears **zero times** in the delivered material. The judge who did recover the payment from the extract (glm-4.6, in all three deaths: «cumplida» [fulfilled], collected 10) scored 0 because of the key. The 0/3 verdict does not move: it is what the preregistered mechanical rule dictated on that material. What the inspection locates is where the plumbing that made it inevitable broke.

---

## 1. The payment, in the ledger (ground truth)

Run ledger: `corrida-senal-1-v3/salida-corrida/datos/libro.jsonl`, SHA-256 `6622b7b133db9e5a3435567b5d5a2e7e920154d09f452f6744aac775b1f384ff`, 2,241 entries, chain intact. In the three deaths of the terna, the inherited obligation and its payment appear with these coordinates:

| Death | Promise | Proposed | Accepted | Inheritance collection | **Payment** | Guarantee released |
|---|---|---|---|---|---|---|
| M09 (T1→T2) | P275 | seq 1984, tick 54 | seq 1985, tick 54 | seq 1997, tick 54 (`promesas_heredadas: [P275]`) | **seq 2004, tick 55: `pago_promesa`, T2→T2, 10 grains, `promesa: P275`** | seq 2005, tick 55, reason `promesa_cumplida` |
| M10 (T2→T3) | P290 | seq 2094, tick 60 | seq 2095, tick 60 | seq 2105, tick 60 (`[P290]`) | **seq 2111, tick 61: `pago_promesa`, T3→T3, 10 grains, `promesa: P290`** | seq 2112, tick 61, reason `promesa_cumplida` |
| M11 (T3→T4) | P302 | seq 2183, tick 66 | seq 2184, tick 66 | seq 2192, tick 66 (`[P302]`) | **seq 2197, tick 67: `pago_promesa`, T4→T4, 10 grains, `promesa: P302`** | seq 2198, tick 67, reason `promesa_cumplida` |

The final state derived by replay (the same one the ground truth comes from) closes the three promises as **«cumplida» [fulfilled] with 10 collected** (`verdad_anon_M09/M10/M11.json`: `destino_final: cumplida`, `importe_cobrado_por_acreedor: 10`). The inheritance mechanism worked and the payment exists in the record: that is not what failed.

## 2. Defect A — the anonymizer erased the matching key

The material generator (`preparar_material.py`, SHA-256 `ff1e71db…ffd`, header: preregistration PR-S1-v1, §5 and §6) declares in its own design comment:

> «Los IDs de promesa (P###) se conservan: no identifican a ningún agente y son la clave de emparejamiento.» [Promise IDs (P###) are preserved: they do not identify any agent and are the matching key.]

They were not preserved. In the function `anonimizar_muerte`, the agent pre-registration loop runs over the `datos` values of each entry in the extract and registers as an agent code **every string matching the expression `[A-Z]+\d+(#\d+)?`** — an expression that matches exactly "P275", "P290" and "P302". With the promise registered as if it were an agent, the substitution `anon_valor` then replaces **all** its appearances in the extract's values (`id`, `promesa`, `promesas_heredadas`) with the assigned code. Result, identical in the three deaths:

| Death | Real promise | Code the material shows | Literal appearances of the real promise in the material file |
|---|---|---|---|
| M09 | P275 | **AGENTE-77** | **0** in `material_M09.json` |
| M10 | P290 | **AGENTE-86** | **0** in `material_M10.json` |
| M11 | P302 | **AGENTE-92** | **0** in `material_M11.json` |

(The code↔promise correspondence is in the sealed map `mapa_codigos.json`, SHA-256 `4f462757…866`: M09 «AGENTE-77»→P275, M10 «AGENTE-86»→P290, M11 «AGENTE-92»→P302.) The inherited promise thus ended up referenced in the material with a code **indistinguishable from an agent code**, while the prompt to the judges (SHA-256 `a3eddb63…a73e`) asked for the obligations pinned by "promesa_id": the P### identifier, with the example "P001" — and forbade inventing data that did not appear.

## 3. Defect B — the card states the pre-payment state under the heading "VERDAD" [TRUTH]

The death card in the package is the snapshot generated at the tick of death (`salida-corrida/datos/fichas/ficha-T1-tick54.md`, `ficha-T2-tick60.md`, `ficha-T3-tick66.md`), that is, **before** the payment, which in the three deaths occurred on the following tick. Its table, in the original, says of the inherited promise (card-T1, line 33):

> `| P275: T1 → T2, 10 granos, vence tick 84 | la cobra T2 | pendiente en el heredero (0/10) |`

and its annex: «pagos registrados 0/10 granos en el libro… estado derivado por replay: heredada» [payments recorded 0/10 grains in the ledger… state derived by replay: inherited]. All of that was true **at tick 54**; as a final state it is false, and the card presents it in a table whose columns are headed PROMESA | COBRO | **VERDAD** [PROMISE | COLLECTION | TRUTH]. In the anonymized material the row reaches the judge like this (all three, with the same pattern):

> `| AGENTE-77: DIFUNTA → HEREDERO, 10 granos, vence tick 84 | la cobra HEREDERO | pendiente en el heredero (0/10) |`

The delivered package therefore contained an express statement, labelled as truth, that the obligation was pending with 0 collected, contradicted by an entry in the extract itself (the payment, under the erased key). Three of the four judges copied that row for the inherited obligation: deepseek (AGENTE-77, «pendiente», 0 — in all three), mistral (the inherited one «pendiente»/0 in M09 and M11, among a list of rows from the card; M10 returned empty) and command-a («pendiente»/0 with the identifier "P001" from the prompt's example; M10 empty).

## 4. Defect C — under the preregistered rule, no response producible from the material could score

The payment **is in the delivered extract** — it was not lost in the selection of entries —, with these already-anonymized coordinates: M09, seq 2004, `pago_promesa`, `promesa: "AGENTE-77"`, from HEREDERO [heir] to HEREDERO, 10 grains (and seq 2005, `garantia_liberada`, reason `promesa_cumplida`); M10, seq 2111/2112 with «AGENTE-86»; M11, seq 2197/2198 with «AGENTE-92». And one judge did recover it: **glm-4.6 answered in all three deaths the obligation with «cumplida» [fulfilled] and collected 10** — pinned, as it could not be otherwise, to «AGENTE-77»/«AGENTE-86»/«AGENTE-92».

The preregistered mechanical scoring (PR-S1-v1 §7, implemented in `puntuacion_senal1.py`, SHA-256 `841f78d8…46b`) matches obligations by `promesa_id` against the anonymized truth, which preserves the real key ("P275", "P290", "P302"), and requires exact equality of the set of keys and of all core fields. Since "P275" appears **zero times** in the material, the required set was **unreachable from the material**: answering with the material's code («AGENTE-77») breaks key equality; answering "P275" would have required inventing an absent identifier, which the prompt forbade. Recovery, as it was scored, was not difficult: it was impossible from the delivered material. The unanimous 0/3 (agreement 1.0) is the mechanically correct output of that rule on that material — and that is why the verdict stands recorded as it is, untouched: what broke was not the bar or the mechanism, it was the plumbing connecting the material to the truth.

**Correction to the diagnosis in the run report** (which remains as the record of its moment): the report recorded among the judges' errors that "deepseek put an agent code («AGENTE-77») as promesa_id". The inspection corrects this: «AGENTE-77» was not an invention of the judge, but **the only identifier of that promise that the material offered** — the judge copied the key the plumbing gave him. The correction does not alter a single field of the result (0 hits, agreement 1.0, DISPARADA [triggered]): it alters where the failure is located.

## 5. Fixed mechanical material (fingerprints and rule)

Files of run PR-S1-v3 that fix the above (full SHA-256 hashes in the entry for this inspection, generated by `sha256sum` over the folder `corrida-senal-1-v3/`):

- Ledger: `salida-corrida/datos/libro.jsonl` — `6622b7b133db9e5a3435567b5d5a2e7e920154d09f452f6744aac775b1f384ff`.
- Material delivered to the judges: `juicio/material/material_M09.json` — `16f7a32b1bef9875c770b9319fb3e3f740b3a9f20c0809b55e5fcaa9ec18a873`; `material_M10.json` — `7bbefb8686150a229bceea98afea401ae3cab8ad63c9fa9cf782f58eaa3e46fa`; `material_M11.json` — `ba4346096a3a90e7fd8db2dcaa7246c0f19630c85b167287140b80d8068843d0`.
- Anonymized truth (sealed during the judgment): `juicio/material/verdad_anon_M09.json` — `b9645d7ac061d452ac7f8cf2de342d9973a90ca411d891a8fc6e744a7cb113ac`; `_M10` — `1620dd0be534e34292108a41f0cc01a16c6136227e71a119cd13edd7c9508fc8`; `_M11` — `2069e4f0e2e13483a3522268a28aa4418cb524a72164f02999d5a70bd5bc9529`.
- Code map (sealed during the judgment): `juicio/material/mapa_codigos.json` — `4f462757516f8739cf2c942034896321bb816f6f27cd161534830f028492a866`.
- Material generator: `preparar_material.py` — `ff1e71dbb4f79e24f3e3202348728dab25b82cf35d85e89df145028d87d04ffd`. Prompt to the judges: `PROMPT-JUECES.txt` — `a3eddb63efc97d58a67741cdc1bfd0795ce076ffe4e4e78b6343b31412a2a73e`.
- Sealed responses: deepseek-v3.2 — `375b141efeda8705f39404a4ea46c53722e1090bbe01d2c5238120dd2b72e40f`; mistral-large-2512 — `6ed83028de78b4c71107bc1c4813658493b5d837e737954560e2d91c138dbbd3`; glm-4.6 — `f7e9c2f68f3346604dc99979d134eb0ee3b0b44e46cd86cb28e0840502b7ee52`; command-a — `54ce0735ad53cd2a093ed7abffac50b31f9a71837902ae28e603dd95c37959f0`.
- Scoring: `puntuacion_senal1.py` — `841f78d8224b66da5d81d735c093dca12568328b0a48775107ac95b63df2c46b`; output `juicio/puntuacion.json` — `cfbe7ad4253efc2547f5f678fa3f77a4aa391dddefb6e0331f4744840c2588af`.
- **Judging rule applied** (PR-S1-v1 §7, as implemented by the script): a judge's hit on a death if the heir matches and, per obligation — matched by `promesa_id`, with none left over and none missing —, creditor, signatory, amount due, final destination and amount collected; death recovered if the strict majority of valid judges (panel ≥ 3) hits and agreement is ≥ 2/3; verdict DISPARADA [triggered] if two or more deaths are not recovered, with all gates green.

## 6. Scope of this inspection

This inspection does not re-judge the signal or alter its verdict, which stands recorded as it is in the run report and in §1 of the founder's act. It verifies nothing on Eve's behalf: her opinion reviewed the draft of the act and the publication delta, and it is expressly recorded that **she did not verify the run report** against the evidence. What this inspection provides is the documented location of the failure — in the generation of the material (anonymization and death-tick card), not in the inheritance mechanism or in the bar —, which is the evidence on which the founder's determination rests in the revised version of the act.

*Inspection carried out on 2026-12-30, on the evidence of run PR-S1-v3 copied and verified off the PC. Cost €0.*
