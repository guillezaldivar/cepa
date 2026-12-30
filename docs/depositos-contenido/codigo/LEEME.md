© 2026 Guillermo Zaldívar — Proyecto Cepa Pública.

# Código del verbo depositar/recuperar contenido — cómo se publica

El verbo vive dentro de cinco ficheros del corazón de la base vigente de
Cepa (`corazon/`), que no son los de `src/` de este repositorio: `src/`
conserva el corazón de la Fase 1 (prototipo cerrado) tal como se publicó
en la v1.0, y la base de trabajo ha crecido desde entonces con sistemas
que aún no se han espejado aquí. Para no sobrescribir el artefacto
publicado, el delta de código de este mecanismo se publica como un parche
exacto entre estados conservados de la base, con sus huellas:

- `delta-depositos.patch` — diff unificado, aplicable con `patch`, de los
  cinco ficheros entre su estado previo a este mecanismo y su estado tras
  integrarlo (antes del Laboratorio y de `pedir_al_laboratorio`):

| Fichero | Antes (SHA-256) | Después (SHA-256) |
|---|---|---|
| `corazon/libro_mayor.py` | `ec6da7959452b8a82a2227684d15792d0b0a79fbab5eb35249eccf8a367043ac` | `0ea87ceef90c8a7caf036a2fdefc2a2620d681bce79c1964675547f9288b9f77` |
| `corazon/agentes_plaza.py` | `f3bd796b40bd04091263764802c2fb6d117aaef024741958c38b5adaca2a91c4` | `0c84c45162b1cf14400efb35eb99dd7bb16448731d90fc42b975c388c4e67503` |
| `corazon/piedra.py` | `9dd3b3c996d36c55c80f79c76677353ad055c93bb0c4bbdff13e16bfccef7cf3` | `02fe9ef888c49383c10aa2a4a4bfc1715b2040980ff34b9a1a0122a3e215f820` |
| `corazon/agentes_caja.py` | `f11801e9c501e9c32aedd649971e1f8621a92c0c04c9833a44cdc5624cb402b4` | `63f424d2b1f3f9fd68e00c68905c610af44436ffda8335861305b7776c8f53b8` |
| `corazon/continuidad.py` | `03760b777bef8bd613adf7461014fc0ca30dba14ae330e94a2d9fe4d8359c10f` | `b63dc5a77b129d5d959a50fa5c6d9ce07142abbbb1a95b4d82bedbb90931770d` |

- `autoprueba_depositos.py` — la autoprueba del mecanismo, íntegra.

La cadena completa de los tres mecanismos publicados el 2026-12-30
(depósitos → laboratorio → peticiones), aplicada en orden sobre estos
estados previos, reproduce la base vigente byte a byte; la verificación
se hizo y consta en la nota de actualización
(`docs/actualizacion-2026-12-30-mecanismos.md`).

Saneado de esta copia: la cabecera de autoría va en su forma externa
(«Guillermo Zaldívar»); el original interno no cambia.
