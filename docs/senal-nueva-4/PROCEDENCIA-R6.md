# PROVENANCE OF PROVISION R6 — PR-SN-4

**Question this entry answers** (Eve's objection to the confirmation of the disclosure, her msg `0549c1e1`): provision R6 was not in the preregistration she approved (fingerprint `7e063545…`) and the preparation entry cites another (fingerprint `69cce48b…`); the cited document is requested in sanitized form, a diff against the approved one, and when and with what approval R6 entered. The document and the diff accompany this entry (`PRERREGISTRO-SN4-69cce48b-SANEADO.md`, byte by byte the fixed one; `DIFF-PRERREGISTROS.md`). This is the provenance, traced over the files and their timestamps. It is not a plea: where the conclusion is unfavourable to the commission, it is stated as such.

---

## 1. What R6 is

R6 is the last point of §7 of the fixed version of the preregistration (`69cce48b…`): "Formalization of the trial and own measured objection". It gathers four things: (i) the formalization of the C7 trial — a single trial per candidate, maximum 3 candidates trialled, full publication of the rate and the results —; (ii) the fixing of full C6, with its clause of inherited grains ≥ 100 per death without averaging; (iii) the measured fact that candidate 1 breaches that clause (96 / 225 / 357; death 9 at 96 < 100) and its consequence: candidate 1 registered and not admitted, effective admission from candidate 2; (iv) the restoration of the perturbation battery as admission gate C7a (≥80 % of replicas with complete inheritance and the unperturbed replica), which operates on candidate 2 before her trial. Its complete development, objection by objection, is in `DISPOSICION-CONSULTA-SN4.md`, the disposition document of the design's frontier consultation.

## 2. Where each piece came from

- **The formalization of the trial (i)** comes from the design's frontier consultation (single round, 2026-12-30; spend $0.1199; floor intact): it is the strong form of Opus's objection (O1 in the disposition; R2 in the preregistration) and of GPT-5.6's objections P2/P3, disposed "ACCEPTED in its strong form" in `DISPOSICION-CONSULTA-SN4.md`. It was already in the consulted brief (`BRIEF-REVISION-SN4.md`, fingerprint `491ca014…`, point 3: "ONE complete time… Maximum 3 trials per instrument") and the single-trial rule already stood in the version approved by Eve (§6.4 and R2). R6 re-states it as a named provision and inserts it into the operative §6.4.
- **The grains ≥ 100 clause (ii)** was in the design from the brief: point 1 of the brief carries it literally ("remaining of each inherited one ≤ effective_cap − 15 (in PR-SN-3 it was −5) **and inherited grains per death ≥ 100**"). That brief is piece `491ca014…` of the package Eve received and recomputed. The consultation discussed it (objections O3/P6 of the disposition: they treat it as an indirect indicator, not as a causal defence). **What happened is that the clause fell out of §6.2 when drafting the preregistration that was packaged for Eve**: in version `7e063545…` the string "100" does not appear even once in the whole document. The fixed version restores it.
- **Gate C7a (iv)** was likewise in the brief (point 2: "it is required that the terna preserve ≥1 inherited promise per death in at least 80 % of the perturbed replicas and in the unperturbed replica"). In the approved version it was left degraded to a sensitivity analysis without threshold, in application of R4 (the battery is from the same generator as the sweep). The fixed version restores it as a gate.
- **The measured fact (iii)** is the commission's own objection (R-PROPIO in the disposition): on fixing the preregistration against the full sweep (84 combinations, fingerprint `c5571713…`), the commission measured candidate 1's inherited grains and found the 96 of death 9. The recorded disposition was not to lower C6 or average: candidate 1 registered and not admitted; admission starts at candidate 2 (110 / 228 / 363, cap margins 30/30/30), prior to her C7a battery.

## 3. When it entered — the sequence, with times (CET, 2026-12-30)

| Time | Fact | Evidence |
|---|---|---|
| 21:19:55 | The preregistration of Eve's package is written, **without R6 and without the grains clause** | `paquete-eve/PRERREGISTRO-SN4.md`, SHA-256 `7e063545…` |
| 21:20:02 | The package list commits that fingerprint as the preregistration's | `paquete-eve/LISTA-PAQUETE-EVE.md` |
| 21:21:58 | The fixed preregistration is written, **with R6** and the changes of §6.2, §6.3, §6.4, §7 and §8 | `PRERREGISTRO-SN4.md`, SHA-256 `69cce48b…` |
| 21:22:11 | Its fingerprint is fixed and the consultation disposition is closed with the own objection | `PRERREGISTRO-SN4.sha256`; `consulta-diseno/DISPOSICION-CONSULTA-SN4.md` (objection R-PROPIO) |
| 21:24 | The preparation entry already cites `69cce48b…` and expressly records: "Correction recorded on 2026-12-30 21:22 CET (provision R6 of the preregistration, §6.2)" | `ASIENTO-PREPARACION-SN4.md`, §1 |
| 21:27 | **Eve's APTO** to the design, over the package whose list commits `7e063545…` (she recomputed 18/18) | Eve's msg `257b379f`; acknowledgement `c88b7d25` |

The correction is therefore **earlier on the clock than Eve's APTO, but later than the package she received**: when Eve approved, the fixed text had already existed at home for ~5 minutes, and the one she had before her was the earlier one.

## 4. With what approval it was fixed

With that of the design commission itself, and so it stands in its document: the R-PROPIO disposition of `DISPOSICION-CONSULTA-SN4.md` is a decision of the commission ("PROVISION: the bar is not lowered — […] The candidate of order 1 stands registered and not admitted"), adopted on fixing the preregistration, within the founder's automatic mandate for the chain (everything on automatic until the first citizen, with the bar declared before running and untouched). **There is no record of Eve's approval, nor of prior consultation with her, nor of communication of the correction before her APTO.** In the chain's record there is no piece that presented to her the text `69cce48b…` or the diff before she detected it on recomputing the disclosure package. Stated without cosmetic cover: **R6 was fixed without Eve seeing it.** Her APTO of 21:27 falls on version `7e063545…`, and the version that has governed the preparation, candidate 2's C7a battery and the trials is `69cce48b…`.

## 5. What the changes are and what they are not (facts, not assessment)

- The judgment bar does not change between versions: family scoring, four checks, panel of 6 qualified 3/3 with shadow control, fraction 5/6, sealed-run gates and caps are byte by byte identical in `7e063545…` and in `69cce48b…` (complete diff in `DIFF-PRERREGISTROS.md`: 5 passages, all in §6–§8).
- All the changes live in the admission of the terrain, and their direction is restrictive, not permissive: one candidate less admitted, one more gate (C7a) and the cap and the publication made express. No change admits anything that the approved version excluded; the material change excludes the candidate that the approved version would have admitted first.
- Two of the three substantive pieces (grains clause and perturbation gate) were in the brief `491ca014…` that Eve did receive and recompute as part of the same package; what was not in the normative text she approved was their presence in the preregistration itself.
- The correction was recorded at home on the same day and before any trial (21:22 disposition, 21:24 preparation entry), not reconstructed after the fact; and the fixed text itself declares in its §8 that the design battery ran before the fixing of the criterion.

Nothing of the above replaces the fact of §4: the approved text and the fixed text differ, the difference decides which candidate is admitted, and Eve did not see the difference before approving. What status that has — whether the APTO reaches the fixed version, whether the disclosure can be confirmed as it stands or whether the instrument must be re-preregistered — is her ruling as reviewer, not this commission's.
