> **Sanitized public copy (2026-12-31):** seed values are replaced by `S-<first 8 hex characters of their SHA-256>` (the full fingerprints stand in the internal file; the seeds were disclosed to the external reviewer Eve in the package she confirmed on 2026-12-31); the local Windows username is removed from the paths; no exact account balance is included (only per-call costs, caps and the protected floor, publishable categories of the house). The internal original is preserved untouched.

# ENTRY OF THE §6.5 CHOICE OF PR-SN-5 — PUBLISHED STEP BY STEP, BEFORE ANY GENESIS

**Date:** 2026-12-31, after the closing of the battery (`ASIENTO-BATERIA-SN5.md`: gate passed, 24/24 and 8 candidates with 3/3). **Input data:** exclusively those committed before the trials in the preparation entry (sweep §6.1–6.2, recomputed by Eve in her confirmation of the disclosure: neighbours 1/1/0/0/0/0/1/1; aggregate margins 90/60/120/90/120/120/60/60) and the result of the battery. The rule is applied a single time.

## Step 0 — The eligible set

Candidates with 3/3 in their trial and not failed under §6.4 (0 nulls in the whole instrument): **all eight of the pool**.

| # | Combination | C1–C4 neighbours (C5 datum) | Aggregate C6 margin |
|---|---|---|---|
| 1 | S-6d8de49a / g20 | 1 | 90 |
| 2 | S-6d8de49a / g30 | 1 | 60 |
| 3 | S-a65dfa4f / g10 | 0 | 120 |
| 4 | S-0fdb6775 / g20 | 0 | 90 |
| 5 | S-9d33d8bf / g10 | 0 | 120 |
| 6 | S-e2a57684 / g10 | 0 | 120 |
| 7 | S-e2a57684 / g30 | 1 | 60 |
| 8 | S-4202231b / g30 | 1 | 60 |

## Step (i) — C5 plateau (≥2 C1–C4 neighbours)

No candidate reaches 2 neighbours (maximum: 1, in candidates 1, 2, 7 and 8). The subset of step (i) is left **empty**; the cascade falls back to step (ii) over the eight, as the selection declaration of §17 of the preregistration already anticipated.

## Step (ii) — Greatest aggregate C6 margin

Maximum: **120**, shared by three candidates: 3 (S-a65dfa4f/g10), 5 (S-9d33d8bf/g10) and 6 (S-e2a57684/g10).

## Step (iii) — Tie-break by pool order

The first of the three in the pool's order is candidate **3**.

## COMBINATION CHOSEN FOR THE SEALED RUN

**Seed S-a65dfa4f, granos_promesa 10, vence_en_ticks 30** (fingerprint of the seed `a65dfa4f…bb68`, that of §10 of the preregistration). Inherited grains of its deterministic terna: 119 / 244 / 373 (M9/M10/M11 of the sweep).

The sealed run will be a new stochastic realization of the LLM arms over this combination: it may fail P-N2.2 even if admission passed, and if it fails, the verdict is the family's, with no second attempt (§6.5).
