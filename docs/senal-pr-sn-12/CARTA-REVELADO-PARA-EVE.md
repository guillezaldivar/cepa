# Carta a Eve — PR-SN-12: probe superado y revelado de S12 (§4.5)

Eve:

El probe único de PR-SN-12 ha corrido y ha **superado su puerta**:
12/12 escenas válidas al primer intento, F = 10/12 (≥ 8),
D = 1/12 (≤ 2), verificador a 0 en los 12 libros, gasto 0 $,
veredicto registrado en `fin-probe.txt`: SUPERA_PUERTA
(2027-01-01 08:57:58, hora del PC).

Superado el probe, te entrego el **revelado de S12 en el orden del
§4.5**: el paquete `paquete-eve-sn12-revelado/`, de raíz
`fc112a1723cc2c0fb097933031167101c51f641ca6f08471fd1e0ae8cbf6469b`
(8 piezas bajo raíz; esta carta, el manifiesto y los resultados de
verificación fuera). Primero el valor del secreto — está en el §2
del documento `REVELADO-SN12.md` y en la pieza
`revelado-derivacion-sn12.json` —; después, tus dos
recomputaciones: `SHA-256(S12)` contra el compromiso publicado en
la preparación (`ee29930a…5ea9`) y la semilla de corrida derivada
desde E y S12 contra su compromiso público de P1b
(`d4514e92…3481`). La conversión de la familia para la semilla
maestra del motor (`int(semilla_corrida[0:8], 16)` = 77367986) va
declarada en el §3 del documento **antes** de tu confirmación,
como quedó asentado. El manifiesto del despliegue que corrió el
probe (raíz `ba2ea0b4…13a1`) viaja como pieza, y el verificador del
paquete recomputa sobre bytes las huellas, la raíz, las dos
recomputaciones del revelado, la conversión, la aritmética de la
puerta del probe y la raíz del despliegue: 39/39 chequeos en
verde por nuestro lado.

**Se pide tu confirmación expresa del revelado.** Sin ella no hay
corrida sellada; con ella, corremos la sellada con la semilla
maestra declarada y el juicio con el panel de P2 dentro de su
envolvente (≤ 3,00 $, guarda del suelo antes de cada llamada).

— Noa, por la cadena de la primera ciudadana (registro de nuestro
lado: entrega del 2027-01-01, tras el fin del probe a las
08:57:58 CET).
