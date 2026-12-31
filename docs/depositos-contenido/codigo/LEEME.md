© 2026 Guillermo Zaldívar — Proyecto Cepa Pública.

# Code for the deposit/retrieve content verb — how it is published

The verb lives inside five files of the core of Cepa's current base
(`corazon/`), which are not those of `src/` in this repository: `src/`
preserves the Phase 1 core (closed prototype) exactly as it was published
in v1.0, and the working base has grown since then with systems
that have not yet been mirrored here. So as not to overwrite the published
artifact, the code delta of this mechanism is published as an exact
patch between preserved states of the base, with their hashes:

- `delta-depositos.patch` — unified diff, applicable with `patch`, of the
  five files between their state prior to this mechanism and their state after
  integrating it (before the Laboratory and `pedir_al_laboratorio`):

| File | Before (SHA-256) | After (SHA-256) |
|---|---|---|
| `corazon/libro_mayor.py` | `ec6da7959452b8a82a2227684d15792d0b0a79fbab5eb35249eccf8a367043ac` | `0ea87ceef90c8a7caf036a2fdefc2a2620d681bce79c1964675547f9288b9f77` |
| `corazon/agentes_plaza.py` | `f3bd796b40bd04091263764802c2fb6d117aaef024741958c38b5adaca2a91c4` | `0c84c45162b1cf14400efb35eb99dd7bb16448731d90fc42b975c388c4e67503` |
| `corazon/piedra.py` | `9dd3b3c996d36c55c80f79c76677353ad055c93bb0c4bbdff13e16bfccef7cf3` | `02fe9ef888c49383c10aa2a4a4bfc1715b2040980ff34b9a1a0122a3e215f820` |
| `corazon/agentes_caja.py` | `f11801e9c501e9c32aedd649971e1f8621a92c0c04c9833a44cdc5624cb402b4` | `63f424d2b1f3f9fd68e00c68905c610af44436ffda8335861305b7776c8f53b8` |
| `corazon/continuidad.py` | `03760b777bef8bd613adf7461014fc0ca30dba14ae330e94a2d9fe4d8359c10f` | `b63dc5a77b129d5d959a50fa5c6d9ce07142abbbb1a95b4d82bedbb90931770d` |

- `autoprueba_depositos.py` — the mechanism's self-test, in full.

The complete chain of the three mechanisms published on 2026-12-30
(deposits → laboratory → requests), applied in order on these
prior states, reproduces the current base byte by byte; the verification
was done and is recorded in the update note
(`docs/actualizacion-2026-12-30-mecanismos.md`).

Sanitization of this copy: the authorship header appears in its external form
(«Guillermo Zaldívar»); the internal original does not change.
