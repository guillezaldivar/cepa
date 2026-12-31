© 2026 Guillermo Zaldívar — Proyecto Cepa Pública.

# Code for the `pedir_al_laboratorio` verb — how it is published

The verb lives inside four files of the core of Cepa's current base
(`corazon/`), which are not those of `src/` in this repository:
`src/` preserves the Phase 1 core (closed prototype) exactly as it was
published in v1.0. So as not to overwrite the published artifact, the
code delta is published as an exact patch between preserved
states of the base, with their hashes:

- `delta-peticiones.patch` — unified diff, applicable with `patch`, of
  the four files between their state after the Cepa Laboratory
  (section 1) and the current base:

| File | Before (SHA-256) | After — current base (SHA-256) |
|---|---|---|
| `corazon/agentes_plaza.py` | `28d37b90a23bdd413fda8d5924472282f872649ae65278cd78f5299337474cda` | `4649dd311fa0b906a61d3d47beeb71af233d9e99250dfdaccb3486cad38de2d7` |
| `corazon/libro_mayor.py` | `392e327a9d1e71a70d2df728eea179c5938c1d79711848c2bbc12194b7387f38` | `17030a970060408ab37330201d61ebd2140331c76ec7a1819e2d37ccc8dbce27` |
| `corazon/piedra.py` | `02fe9ef888c49383c10aa2a4a4bfc1715b2040980ff34b9a1a0122a3e215f820` | `42549d623fe7eee3ecc5ded7eeb547a740a45a7a393b09adeb1967bc4a9a2d98` |
| `corazon/agentes_caja.py` | `63f424d2b1f3f9fd68e00c68905c610af44436ffda8335861305b7776c8f53b8` | `a604305aeeecd6a54742c53a7871e38ea0c3c1eda9482faccbf0f51fd7377518` |

- `autoprueba_peticiones_lab.py` — the verb's self-test (16/16),
  in full.

The complete chain of the three mechanisms published on 2026-12-30
(deposits → laboratory → requests), applied in order on the
preserved prior states, reproduces the current base byte by byte in
the five files that the three mechanisms touch; the verification
is recorded in the update note
(`docs/actualizacion-2026-12-30-mecanismos.md`).

Sanitization of this copy: the authorship header appears in its external form
(«Guillermo Zaldívar»); the internal original does not change.
