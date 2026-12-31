# Verdict of signal PR-SN-6 (Generation 2) — 2026-12-31

**Verdict: NO_EVALUADA.**

PR-SN-6 is the second-generation instrument of Cepa's signal family: an agent's obligation survives her death because her designated heir assumes it by her own act, within a finite and protected window, and fulfils it — without the system transferring, reissuing or guaranteeing anything. Design and preregistration v2 approved by the external review (Eve) and fixed by hash before running; the founder's act of 2026-12-31, adopted before the probe, provides that a clean pass of this generation lifts the Certification of Priors blockage of PR-SN-1.

## The run

- Admission probe (§9): **passed the gate — F = 9/12 (threshold ≥ 8) and D = 0/12 (threshold ≤ 2)**; 12/12 valid scenes on the first attempt, 0 null events.
- Sealed run: 90 ticks; 547 entries; intact chain; 0 model errors; watchdog without contamination (67 samples, maximum streak 0); ledger SHA-256 `c934fb4949d739d79477e8f67018b6787c7ea45b19ac90b8d510cc7c18a0a7a5`.
- Mechanical gate of inheritance exercised (§6): **green** — per death of the terna (T1@54→T2, T2@60→T3, T3@66→T4): inbox 1, assumed 1, delivered 1 (fractions 1.0).
- Violations of invariant G2 verified from the ledger: **1** — «G2.4 restante mal congelado en P8» ["G2.4 remainder wrongly frozen in P8"].

## The judgement

It was not held. The panel was qualified (8 judges 3/3 on this generation's shadow control; panel of 6 + 2 on the bench), but the judgement material is only produced if the G2 verification recomputed from the ledger gives 0 violations, and it gave 1: promise P8 was renewed twice in life by its author (expiry 60 → 70 → 75) and its remainder was frozen at death as 33 (the current one); the design verifier computes the expected remainder from the creation expiry (18) because it does not reproduce the renewals. The design declares renewal a legitimate act: the contradiction is internal to the instrument and only manifests when a renewed promise reaches an inbox. Without material there is no certified ground-truth set and no judgement: **NO_EVALUADA**. Cost: probe 0 $ and run 0 $ (local model); panel qualification 0.0614 $; judgement 0 $ (2.00 $ floor intact).

## Consequence

No Certification or admission until an instrument of the family passes the signal; the PR-SN-1 blockage remains in force (the founder's act only lifts it with a clean pass). This verdict is not repeated or re-judged. The cycle continues: SN-7 will be born from a consultation with frontier models fed with the complete diagnoses of SN-1 to SN-6.

## Evidence

Recomputable package in `docs/senal-pr-sn-6/`: fixed design and preregistration, run engine, full ledger, probe result, run record, complete diagnosis of the instrument and this verdict. (There are no judge responses: the judgement was not held, and the package declares it so instead of simulating them.)
