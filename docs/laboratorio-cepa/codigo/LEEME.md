© 2026 Guillermo Zaldívar — Proyecto Cepa Pública.

# Code for the Cepa Laboratory (section 1, survey) — how it is published

Section 1 of the Laboratory is a new module plus its wiring in two
files of the core of the current base (`corazon/`), which are not those of
`src/` in this repository: `src/` preserves the Phase 1 core
(closed prototype) exactly as it was published in v1.0. So as not to overwrite
the published artifact, the delta on existing files is published
as an exact patch between preserved states of the base, and the new
module is published in full:

- `laboratorio.py` — the survey module, in full, exactly as it runs in the
  current base. SHA-256:
  `a51f546db2e2114c72f6029bc7c282f57987d6db6bb070a112cb96d07b8f9bb7`.
- `delta-laboratorio.patch` — unified diff, applicable with `patch`, of the
  wiring in the two files that the section touches, between their state prior
  to the section (after the deposits) and their state after integrating it:

| File | Before (SHA-256) | After (SHA-256) |
|---|---|---|
| `corazon/agentes_plaza.py` | `0c84c45162b1cf14400efb35eb99dd7bb16448731d90fc42b975c388c4e67503` | `28d37b90a23bdd413fda8d5924472282f872649ae65278cd78f5299337474cda` |
| `corazon/libro_mayor.py` | `0ea87ceef90c8a7caf036a2fdefc2a2620d681bce79c1964675547f9288b9f77` | `392e327a9d1e71a70d2df728eea179c5938c1d79711848c2bbc12194b7387f38` |

- `autoprueba_laboratorio.py` — the section's self-test (37/37), in full.

The complete chain of the three mechanisms published on 2026-12-30
(deposits → laboratory → requests), applied in order, reproduces the
current base byte by byte; the verification is recorded in the update
note (`docs/actualizacion-2026-12-30-mecanismos.md`).

Sanitization of this copy: the authorship header appears in its external form
(«Guillermo Zaldívar»); the internal original does not change.
