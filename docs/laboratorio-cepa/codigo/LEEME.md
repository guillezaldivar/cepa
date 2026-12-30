© 2026 Guillermo Zaldívar — Proyecto Cepa Pública.

# Código del Laboratorio de Cepa (tramo 1, sondeo) — cómo se publica

El tramo 1 del Laboratorio es un módulo nuevo más su cableado en dos
ficheros del corazón de la base vigente (`corazon/`), que no son los de
`src/` de este repositorio: `src/` conserva el corazón de la Fase 1
(prototipo cerrado) tal como se publicó en la v1.0. Para no sobrescribir
el artefacto publicado, el delta sobre ficheros existentes se publica
como parche exacto entre estados conservados de la base, y el módulo
nuevo se publica íntegro:

- `laboratorio.py` — el módulo del sondeo, íntegro, tal como corre en la
  base vigente. SHA-256:
  `a51f546db2e2114c72f6029bc7c282f57987d6db6bb070a112cb96d07b8f9bb7`.
- `delta-laboratorio.patch` — diff unificado, aplicable con `patch`, del
  cableado en los dos ficheros que el tramo toca, entre su estado previo
  al tramo (tras los depósitos) y su estado tras integrarlo:

| Fichero | Antes (SHA-256) | Después (SHA-256) |
|---|---|---|
| `corazon/agentes_plaza.py` | `0c84c45162b1cf14400efb35eb99dd7bb16448731d90fc42b975c388c4e67503` | `28d37b90a23bdd413fda8d5924472282f872649ae65278cd78f5299337474cda` |
| `corazon/libro_mayor.py` | `0ea87ceef90c8a7caf036a2fdefc2a2620d681bce79c1964675547f9288b9f77` | `392e327a9d1e71a70d2df728eea179c5938c1d79711848c2bbc12194b7387f38` |

- `autoprueba_laboratorio.py` — la autoprueba del tramo (37/37), íntegra.

La cadena completa de los tres mecanismos publicados el 2026-12-30
(depósitos → laboratorio → peticiones), aplicada en orden, reproduce la
base vigente byte a byte; la verificación consta en la nota de
actualización (`docs/actualizacion-2026-12-30-mecanismos.md`).

Saneado de esta copia: la cabecera de autoría va en su forma externa
(«Guillermo Zaldívar»); el original interno no cambia.
