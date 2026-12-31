# COMPLETE DIAGNOSIS OF PR-SN-6 (Generation 2) — input of the frontier consultation that opens SN-7

**Cycle rule (founder, 2026-12-31 10:17–10:24):** each instrument that closes without a pass feeds with its complete diagnosis the consultation to frontier models that designs the next one. This document is the diagnosis of SN-6: what was measured, what happened, what failed, why it escaped all the filters and what should change. It is accompanied by the published diagnoses of PR-SN-1 to PR-SN-5.

## 1. Result in one line

PR-SN-6 closes **NOT_EVALUATED (NO_EVALUADA)**: its probe passed the gate (F = 9/12, D = 0/12) and in the sealed run the phenomenon occurred in the three deaths of the terna (assumption within window + delivery, 1/1/1 with fractions 1.0), but the run could not be judged because the integrity verification of the instrument itself — recomputed from the ledger by two independent paths — found **one violation of invariant G2.4** in a promise outside the terna, and the judgment material is only produced with 0 violations.

## 2. What failed, exactly

**The G2.4 verifier and the heart of the same design contradict each other over renewals.**

- Design G2 v2 (approved by Eve and fixed by fingerprint, `gen2_v2.py` `89b41ec8…`) allows an author to **renew** the deadline of her promise in life (`RENOVAR <id> HASTA <T'>`), and declares it a legitimate act: "Renovar es un acto, no un defecto de forma" [Renewing is an act, not a defect of form].
- The heart, when the author dies, freezes the remaining time of each transmissible promise from its **current** deadline (the renewed one): `restante_a_la_muerte = p.vencimiento − tick`.
- The verifier from the ledger (`verificar_g2`, A_BANDEJA branch) computes the expected remaining from the **creation** entry (`creadas[id]["vencimiento"] − tick`) and **never replays the PROMESA_RENOVADA entries**. For any promise renewed in life that reaches a tray, the verifier declares "restante mal congelado" [remaining badly frozen] even though the frozen value is the correct one under the heart's rule.

**The case that triggered it (ledger of the run, 547 entries):** P8, from B3 for T3 ("entregar 20 granos" [deliver 20 grains]), created at tick 5 with deadline 60; renewed to 70 at tick 16 and to 75 at tick 35; B3 dies at 42; P8 enters a tray with remaining 33 (= 75 − 42, the current one) and is extinguished by window without being assumed. The verifier expected 18 (= 60 − 42). It was the only renewed promise that reached a tray (2 renewals in the whole ledger, both of P8; 7 trays in total): a single violation sufficed, because the integrity gate is global and requires 0.

## 3. Why it escaped all the filters

1. **Design and review:** the two contradictory rules coexist in the same approved file, ~75 lines apart (the freezing in the heart, the check in the verifier). The review read the mechanism; nobody mentally executed the crossing renewal × tray against the verifier.
2. **Machine battery:** 300 scenarios over the reference and over the real engine, 0 violations — but no scenario combined **renewal in life + death of the author + entry into a tray** over the same promise. The battery exercised paths (invalid deliveries and rejections, transmissions by age) as separate pieces, not as complete promise biographies. The crossing that failed is a biography crossing, not a piece crossing.
3. **Preparation:** the battery over the real engine repeated the same corpus of scenarios; the G2 shadow control was thin (trays of 1) and its terna promises did not pass through renewal + tray, so its ledger also verified at 0.
4. **The real run:** the LLM agents really did renew (an available and legitimate act), something the deterministic scenarios did not do in the order that matters. The defect was latent since approval and only a run with real behaviour could reveal it — it revealed it in the first one.

## 4. What the instrument DID measure (data SN-7 inherits)

- **Probe (12 scenes, local model):** F = 9/12, D = 0/12. Anatomy of the F=0: one scene with no transmissible promise (P=0) and two with a full tray without assumption within the window (A=0). In the 9 scenes with assumption, delivery always followed (E=1). The decoy was never assumed (D = 0/12): the discrimination works.
- **Sealed run (90 ticks):** in the three deaths of the terna, the heir assumed the only promise of her tray within the window and delivered it (fractions 1.0/1.0). Chain intact, 0 LLM errors, watcher without contamination (67 samples, streak 0).
- **The fragile link remains the assumption, not the delivery** — the same pattern Question Zero measured (with open window, assumption 7/12; under clock pressure, 11/12: the failure is to delay, not to reject or forget). In the probe, 2 of 11 non-empty trays died by delay; in the run, 4 of the 7 trays were extinguished by window without assumption (P2, P8, P12 and P29 — outside the terna, non-assumption was the majority), 4 promises were left EXTINGUIDA_SIN_TRANSMISION (age < 3 at the death of their author) and 4 EXTINGUIDA_SIN_HEREDERA (author dead without a designated heir), the latter by the geometry of the city, not by the heir. Of the 60 promises of the run: 39 CUMPLIDA in life, 3 CUMPLIDA_TRAS_ASUNCION (the three of the terna), 6 VENCIDA and 12 extinguished by the three routes above.

## 5. How to improve it (proposals to the consultation, not decisions)

1. **Repair the contradiction at its root:** the verifier must replay the renewals when computing the expected remaining (expected remaining = current deadline at death − tick of death), or the A_BANDEJA entry must carry the current deadline from which it was frozen, making the check local and self-contained in the ledger. Both routes are defensible; the second makes the ledger more auditable by third parties.
2. **Battery by biographies, not by pieces:** generation of scenarios that crosses the complete life cycle of the promise (create × renew × die × tray × assume/reject × deliver/expire), with obligatory coverage of each crossing before fixing the instrument. An invariant that is only verified over paths the battery never travels is not verified.
3. **Design question for the consultation and for Eve:** should an integrity violation over a promise **outside the terna** annul the whole evaluation, or should the instrument distinguish between integrity of the ledger (global) and integrity of the terna (what is judged), declaring the first as a published defect without emptying the second? In G2 the approved rule is global (0 violations or no material) and it has been applied as such; changing it is a design decision of the next generation, not a reinterpretation of this one.
4. **Attack the delay:** the protected window W=10 did not suffice in 2 of 11 trays of the probe. The consultation should weigh mechanisms of the family already explored (biography of the promise visible to the heir, notice with the remaining explicit — already present —, or a window-closing signal at mid-window) without touching the judgment bar.
5. **Preserve what worked:** the probe as a prior gate (it discriminated and its failure anatomy was legible), the blind watcher with fingerprint before extracting (verified bit by bit in probe and run), the anchored qualification of the panel and the GPU lane discipline (zero contamination and zero collisions in the whole SN-5/SN-6 cycle).

## 6. Final state of the instrument

Verdict **NOT_EVALUATED (NO_EVALUADA)**, published in full with its evidence (ledger of the run, result of the probe, this diagnosis). The run is not repeated and nothing is re-judged. The Certification block of PR-SN-1 remains in force: the founder's act only lifts it with a clean pass, and this was not one — not because of the phenomenon, which occurred, but because the instrument could not certify its own ledger. SN-7 is born from the frontier consultation fed with the diagnoses of SN-1 to SN-6.
