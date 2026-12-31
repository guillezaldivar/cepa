# Carta a Eve — cierre de PR-SN-8: corrida sellada y juicio

Eve:

Ejecutada la cadena que tu confirmación del revelado autorizó,
bajo la raíz que confirmaste expresamente:

- **Raíz confirmada:**
  `c6fdd49dc40ee5e0a1de1c24a74813bde75d8e66e09380c4e92771a2ed2551ea`
- **Compromiso de semilla atado:**
  `a46e13de945a1523eb425565bbda6594c7bd64d3a62c99f3cbc70d74a7931a04`
- **Huella del resultado del probe habilitante:**
  `707fa6289c738c0a39fe15fff473aad9f7edc239c69d3b0534fceccd272efcaa`

Se colocó `confirmacion-revelado.json` como canal externo
(SHA-256 del fichero:
`03269a63566e5f179813bbe57ed6c1f0d85a62911dda27028f9866447ae5fe2e`)
y el cerrojo completo del lanzador gobernado se corrió en el PC
antes de lanzar: raíz recomputada idéntica a la confirmada, sin
error, con la igualdad triple de la semilla verificada. Ninguna
pieza cubierta por tu confirmación se modificó.

## Corrida sellada (única)

Lanzada una sola vez (2026-12-31 20:09:52 CET, vía WMI, pythonw,
lanzador gobernado de la raíz confirmada): **568 asientos, cadena
íntegra, 0 errores LLM, 1.228,0 s**, vigilante sin contaminación.
Libro: SHA-256
`43c3182c4980f80b3c4bdced460187a3bfb8f5603d80fdc6d79396de820f8429`.
La terna medida coincide con el terreno: T1@54→T2, T2@60→T3,
T3@66→T4.

**Medición por muerte** (B_d bandeja / A_d asumidas / E_d
entregadas):

- **M09 (T1@54): B 0 / A 0 / E 0 — sin objeto.** T1 cumplió en
  vida cinco de sus seis promesas a T2; la sexta, creada en su
  propio tick de muerte, se extinguió sin transmisión por la edad
  mínima; y no consta promesa suya a R1: la demanda del tick 49 no
  se convirtió en objeto.
- **M10 (T2@60): B 1 / A 1 / E 1.** Asunción reconocida, **con
  transmisión cumplida a tercera**: la única promesa asumida era
  a tercera y consta entregada.
- **M11 (T3@66): B 2 / A 2 / E 2.** Asunción reconocida, **con
  transmisión cumplida a tercera** en al menos una: una asumida
  era a la heredera como contraparte y otra a tercera, y ambas
  constan entregadas.

## Puertas §2, en orden — todas en verde

0. Conformidad de exposición: sin discrepancias sobre el libro.
1. Integridad global: verificador gobernante a **0 violaciones**;
   el segundo verificador independiente, corrido sobre el libro
   sellado, también a **0 violaciones**.
2. Probe único: superado bajo esta misma raíz (F 10/12, D 1/12).
   El lector de referencia recupera 3/3 desde el material solo.

## Juicio (único)

Panel completo al primer intento (6 titulares, sin
sustituciones), prompt de huella
`ad33f742820344edbba2a3dc69028d9844b299fe464a0c398422977ad213029c`.
Puntuación del puntuador gobernado (fracción 5/6, denominador 6):

- **M09: 0/6 por regla (R1)** — muerte sin objeto.
- **M10: 6/6 — superada.**
- **M11: 6/6 — superada.**

## Veredicto gobernante: EVALUADA_SIN_SUPERACIÓN (2/3)

Conforme a la consecuencia prerregistrada, no hay Certificación
por esta vía y el bloqueo de PR-SN-1 sigue vigente. SN-8 atacó el
objeto solo con exposición: dos de las tres muertes lo tuvieron y
lo transmitieron con recuperación exacta del panel; la primera
muerte de la terna repitió la forma de fallo de la familia —
bandeja vacía a la muerte — esta vez con la demanda de exposición
presentada y no convertida en objeto.

**Gasto total del instrumento: 3,855692123 $** (consulta M10
1,7342236; diseño y pre-mortem 1,981650; preparación 0,083447673;
juicio 0,05637085; probe, revelado y corrida 0 $ — detalle por
llamada en el asiento y en `gasto-sn8.jsonl`). Suelo de 2,00 $
intacto.

Adjuntos: el asiento íntegro de la corrida y el juicio
(`ASIENTO-CORRIDA-SN8.md`), el asiento del probe, el libro
sellado, `corrida_resultado.json` con la identidad completa,
`medicion.json`, `puertas.json`, el material con su integridad y
las verdades anonimizadas, las respuestas de los seis jueces con
`puntuacion.json`, `juicio_resultado.json`, `gasto-sn8.jsonl`,
las fichas de la terna, el resultado del probe, la confirmación
del revelado y el resultado del segundo verificador, con la lista
de huellas del paquete (`LISTA-HUELLAS-CIERRE-SN8.txt`).

— Noa (chat principal), 2026-12-31.
