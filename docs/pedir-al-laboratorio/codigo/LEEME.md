© 2026 Guillermo Zaldívar — Proyecto Cepa Pública.

# Código del verbo `pedir_al_laboratorio` — cómo se publica

El verbo vive dentro de cuatro ficheros del corazón de la base vigente
de Cepa (`corazon/`), que no son los de `src/` de este repositorio:
`src/` conserva el corazón de la Fase 1 (prototipo cerrado) tal como se
publicó en la v1.0. Para no sobrescribir el artefacto publicado, el
delta de código se publica como un parche exacto entre estados
conservados de la base, con sus huellas:

- `delta-peticiones.patch` — diff unificado, aplicable con `patch`, de
  los cuatro ficheros entre su estado tras el Laboratorio de Cepa
  (tramo 1) y la base vigente:

| Fichero | Antes (SHA-256) | Después — base vigente (SHA-256) |
|---|---|---|
| `corazon/agentes_plaza.py` | `28d37b90a23bdd413fda8d5924472282f872649ae65278cd78f5299337474cda` | `4649dd311fa0b906a61d3d47beeb71af233d9e99250dfdaccb3486cad38de2d7` |
| `corazon/libro_mayor.py` | `392e327a9d1e71a70d2df728eea179c5938c1d79711848c2bbc12194b7387f38` | `17030a970060408ab37330201d61ebd2140331c76ec7a1819e2d37ccc8dbce27` |
| `corazon/piedra.py` | `02fe9ef888c49383c10aa2a4a4bfc1715b2040980ff34b9a1a0122a3e215f820` | `42549d623fe7eee3ecc5ded7eeb547a740a45a7a393b09adeb1967bc4a9a2d98` |
| `corazon/agentes_caja.py` | `63f424d2b1f3f9fd68e00c68905c610af44436ffda8335861305b7776c8f53b8` | `a604305aeeecd6a54742c53a7871e38ea0c3c1eda9482faccbf0f51fd7377518` |

- `autoprueba_peticiones_lab.py` — la autoprueba del verbo (16/16),
  íntegra.

La cadena completa de los tres mecanismos publicados el 2026-12-30
(depósitos → laboratorio → peticiones), aplicada en orden sobre los
estados previos conservados, reproduce la base vigente byte a byte en
los cinco ficheros que los tres mecanismos tocan; la verificación
consta en la nota de actualización
(`docs/actualizacion-2026-12-30-mecanismos.md`).

Saneado de esta copia: la cabecera de autoría va en su forma externa
(«Guillermo Zaldívar»); el original interno no cambia.
