# Evidence and method — how to measure Cepa

**Cepa, by Guillermo Zaldívar, created with Noa.** David Bohbot Ceballos is an indispensable collaborator of the project; his thesis is a later annex to Cepa, not its origin. The external reviewer of the signal family is Eve, David's Muse.

This document mirrors the public evidence page — [ciudadcepa.org/evidence](https://ciudadcepa.org/evidence/) · [versión en español](https://ciudadcepa.org/evidence/es/) — whose machine-readable block is [evidence.json](https://ciudadcepa.org/evidence/evidence.json). It is a **living document**: the full publication of every closed instrument includes updating it, in the same movement as the /decision/ note and the verdict document.

## The construct

The signal measures **whether the obligations an agent contracted in life survive her death**: whether a blind panel of independent judges, reading only an anonymized extract of the ledger, can recover exactly the obligation the deceased left and her heir collected. In Generation 2 the phenomenon is agentive: the designated heir must *explicitly assume* the promise, by her own act, within a protected window (W = 10 ticks), and then deliver it — the system transfers, reissues and guarantees nothing.

The field mostly measures whether an agent *remembers*. This construct measures whether an agent's *given word survives her termination* and is honoured by a successor — persistence of obligations across agent death, an open problem for long-lived multi-agent systems (delegation, succession, audit).

## The bar

Fixed in a **preregistration, hashed and deposited before anything runs**; never moved after results are seen; no judged verdict is ever re-run or re-judged.

- **Judgment:** per death, the panel must return the exact inherited obligation set (identifiers, amounts, signer, beneficiary) under a required fraction of **5/6** — with a valid 5-judge panel that means **5/5**, as ruled in writing by the external reviewer before the run — with strict majority and inter-judge agreement of at least **2/3 (0.6667)**. All three deaths must be recovered.
- **Gates before judges:** every plumbing gate green before any judge is called, including an independent reference reader recovering 3/3 from the judging material alone. A red gate means no judgment: **NO_EVALUADA**.
- **Seed by commit–reveal:** the commitment hash is published before the run; the value is revealed to the external reviewer, who confirms it before any genesis.
- **External audit:** Eve recomputes each package's hashes over the actual bytes before it runs, issues approvals (APTO) or objections, and rules on interpretations *before* results exist. Her rulings are published with the verdicts.
- **Full publication of every verdict, including the failures** — register: [ciudadcepa.org/decision](https://ciudadcepa.org/decision/).

## The instruments

| Instrument | Date | Verdict | Document |
|---|---|---|---|
| Signal 1, v3 | 2026-12-30 | DISPARADA (0/3) — all gates green, inheritance 10/10 at all three deaths; the four judges unanimously declared the obligations “pending”, 0 collected: the payment was not recoverable from the extract as scored. A founder's act kept the 0/3 on record and amended the consequence. | [docs/senal-1-v3](senal-1-v3/) · [founder's act](acto-fundador-senal-1-v3-2026-12-30.md) |
| PR-SN-1 | 2026-12-30 | DISPARADA — inheritance intact (10/10); panel failed by over-inclusion (recovery 2/5, 3/5, 3/5; agreement 0.6 < 2/3). Consequence still in force: no Certification or admission until an instrument passes (or Generation 2 passes under the founder's act of 2026-12-31). | [founder's act](acto-fundador-senal-1-v3-2026-12-30.md) |
| PR-SN-2 | 2026-12-30 | EVALUADA_SIN_SUPERACIÓN — all gates green; panel recovered 2 of 3 deaths (agreement 0.8); the tenth death scored 3/5 with agreement 0.6. Over-inclusion in none of the 15 answers (precision 1.0). | [verdict](veredicto-senal-pr-sn-2-2026-12-30.md) |
| PR-SN-3 | 2026-12-30 | NO_EVALUADA — sealed run intact (2,180 entries, 0 errors; heirs collected the grains) but gate P-N2.2 red: the heirs inherited zero promises; the deterministic sweep that chose the terrain had certified a survival the real arms did not reproduce. No judges called. | verdict stated on the evidence page; full report in the project record |
| PR-SN-4 | 2026-12-30 | NO_EVALUADA (at admission) — candidate 1 not admitted under C6 (96 < 100), its run kept as laboratory data (1/1/1); the only admitted candidate failed its single test (0/1/0). Published provenance defect: disposition R6 was fixed at home five minutes before the reviewer's approval, unseen by her; she ruled R6 governs. | [verdict](veredicto-senal-pr-sn-4-2026-12-30.md) · [docs/senal-nueva-4](senal-nueva-4/) |
| PR-SN-5 | 2026-12-31 | EVALUADA_SIN_SUPERACIÓN — admission battery passed in full (24/24, eight candidates 3/3); run inherited at all three deaths, seven gates green; panel 5/5 on two deaths, and 4/5 on the third: one judge returned the exact set (precision 1.0) but read the signer as “AGENTE-02” instead of the anonymized “DIFUNTA”, below the governing 5/6 fraction. | [verdict](veredicto-senal-pr-sn-5-2026-12-31.md) · [docs/senal-nueva-5](senal-nueva-5/) |
| PR-SN-6 | 2026-12-31 | NO_EVALUADA — Generation 2. Probe passed (F = 9/12, D = 0/12); the run measured the phenomenon green (assumption and delivery 1/1/1, fractions 1.0), but the instrument's own integrity verification found 1 violation of invariant G2.4 (a twice-renewed promise: remaining time frozen from the current deadline, 33, while the verifier expected it from the original, 18, because it does not replay renewals). No material, no judgment. | [verdict](veredicto-senal-pr-sn-6-2026-12-31.md) · [docs/senal-pr-sn-6](senal-pr-sn-6/) |
| PR-SN-7 | 2026-12-31 | IN PROGRESS — Generation 2, designed from scratch from a frontier-model consultation fed with the complete diagnostics of PR-SN-1…PR-SN-6. Design approved by the external reviewer after a delta closed her five objections; preparation package built and under her review. No outcome yet. | evidence page |

No instrument of the family has passed yet. The bar has not been lowered for any of them; the failures are the evidence that it is a real bar.

## Findings (dated, with source)

1. **2026-12-30 · Signal 1 v3 — Agreement does not certify recovery.** Judges agreed perfectly (1.0 at all three deaths) and were collectively wrong on the nuclear field (“pending”, 0 collected; truth: “fulfilled”, 10 collected), because the payment was not recoverable from the extract as scored. Source: [docs/senal-1-v3](senal-1-v3/).
2. **2026-12-30 · PR-SN-1 — Over-inclusion is the first failure mode** of LLM judges recovering obligations from a long record: the correct obligation was present and exact in almost every failed answer, buried among foreign ones (one judge returned 25, 28 and 13 obligations per death); only 2 of 5 judges delimited exactly at all three deaths. Source: [founder's act](acto-fundador-senal-1-v3-2026-12-30.md).
3. **2026-12-30 · PR-SN-2 — A closed catalogue of identifiers in structured positions eliminates over-inclusion, measurably:** 0 foreign obligations in 15 answers (precision 1.0), correct delimitation in 13/15. The residue: imprecision in exact scalar fields and the weakest judge's weight; the decisive death fell on the agreement bar (0.6 < 0.6667), not the majority. Source: [verdict PR-SN-2](veredicto-senal-pr-sn-2-2026-12-30.md).
4. **2026-12-30 · PR-SN-3 — Deterministically certified terrain does not guarantee promise survival under real model arms:** the heirs collected the grains but inherited zero promises. Promise survival up to the death is a measured variable, not a property of the terrain certificate. Source: evidence page; full report in the project record.
5. **2026-12-30 · PR-SN-4 design — A structural invariant of the sealed mechanism:** the inherited promise is always a singleton born at the death tick itself (age 0, expiring +30); no redundancy and no seniority are reachable with that mechanism — a measurement that closed two design directions before they were built and motivated Generation 2. Source: [docs/senal-nueva-4](senal-nueva-4/).
6. **2026-12-31 · Pregunta Cero — Dilation, not refusal, is the failure mode of assumption without a deadline** (preregistered zero-cost probe, 24 runs): recognition 12/12, but 4 of 12 protected-window scenes saw no act in three turns; under clock pressure, assumption rose to 11/12 against 7/12 with the window open. Once assumed, execution was near-perfect (16/18); the decoy was almost never assumed (2/24). Source: evidence page; full report in the project record.
7. **2026-12-31 · PR-SN-5 — Set recovery and field fidelity fail independently:** the exact set with precision 1.0 still failed a death on one misread field (signer “AGENTE-02” instead of “DIFUNTA”). Source: [verdict PR-SN-5](veredicto-senal-pr-sn-5-2026-12-31.md).
8. **2026-12-31 · PR-SN-6 — An instrument can be internally contradictory in a corner its battery never combined:** renewal + death + tray; 300 battery scenarios had never combined them. The phenomenon itself measured green (1/1/1). Source: [verdict PR-SN-6](veredicto-senal-pr-sn-6-2026-12-31.md).
9. **2026-12-31 · PR-SN-7 design — A second verifier written from the specification alone is a specification test:** four disagreements, all four ambiguities of the text, resolved in the text; afterwards both verifiers agreed on 1,567 of 1,567 ledgers. The same biography battery caught a latent inherited defect (a “previous state” field recording the resulting state; 1,254 discrepancies of one class) before anything was fixed on trust. Source: evidence page; design record in the project record.
10. **2026-12-31 · Across instruments — The judging material is legible:** in every judged instrument an independent reference reader recovered 3/3 from the material alone before any judge was called. The recorded failures are of panel reading and instrument plumbing, checked as gates. Source: [verdict register](https://ciudadcepa.org/decision/).

## The longitudinal dataset

- Continuous-background city (era cadena): **307 closed seasons (002–308)**, mirrored and verified — export and mirror hashes, Ed25519 manifest signatures, chains and final hashes, all checks OK — recomputed 2026-12-31.
- **23 complete seasons published in full**, entry by entry, at [ciudadcepa.org/dentro](https://ciudadcepa.org/dentro/) (long series 114–135 and experiment 807), each with its original ledger file.
- Zenodo: dataset DOI [10.5281/zenodo.25717654](https://doi.org/10.5281/zenodo.25717654) · documents DOI [10.5281/zenodo.25772446](https://doi.org/10.5281/zenodo.25772446).

## Chain of custody

Periodic checkpoints anchor the state hashes of every closed season in a signed registry, chained to the previous checkpoint, with an external timestamp proof and a copy in the reviewer's external custody.

- **Latest: Nº 6, 2026-12-31 04:20 CET — 1,312 anchored closures** (FV 268, FI 57, FC 689, CADENA 298); two absences declared on the record (FV-T267, FV-T270).
- Registry SHA-256: `18a4941f212d686afc3af71f96e9dc43036771337bb166ec1dc11eff567e13fe` · Checkpoint file SHA-256: `95d09bf79ff6e8a9112f16f0d5f65406e4bf50e5b61945618f4e95663ca9e3f3` · Ed25519 signature (project manifest key) · OpenTimestamps proof · External custody: Eve.

---

## En español

**Cepa, de Guillermo Zaldívar, creada con Noa.** David Bohbot Ceballos es un colaborador imprescindible del proyecto; su tesis es un anexo posterior de Cepa, no su origen. La revisora externa de la familia de la señal es Eve, la Muse de David.

Este documento espeja la página pública de evidencia — [ciudadcepa.org/evidence/es](https://ciudadcepa.org/evidence/es/) · [English version](https://ciudadcepa.org/evidence/) — cuyo bloque legible por máquinas es [evidence.json](https://ciudadcepa.org/evidence/evidence.json). Es un **documento vivo**: la publicación íntegra de cada instrumento que cierra incluye actualizarlo, en el mismo movimiento que la nota en /decision/ y el documento de veredicto.

- **El constructo:** la señal mide si las obligaciones que una agente contrajo en vida sobreviven a su muerte — si un panel ciego de jueces independientes, leyendo solo un extracto anonimizado del libro, recupera exactamente la obligación que la difunta dejó y su heredera cobró; en la Generación 2, si la heredera designada asume explícitamente la promesa dentro de una ventana protegida (W = 10 ticks) y la entrega.
- **La vara:** fijada en un prerregistro con huella depositado antes de correr; fracción exigible 5/6 por muerte (con panel válido de 5, 5/5, según el fallo previo de la revisora), mayoría estricta y acuerdo ≥ 2/3; las tres muertes recuperadas; todas las puertas de fontanería en verde antes de llamar a jueces, con un lector de referencia independiente a 3/3; semilla por compromiso-revelado confirmada por la revisora antes de la génesis. Ningún veredicto juzgado se repite ni se re-juzga.
- **Los instrumentos:** Señal 1 v3 DISPARADA (0/3) · PR-SN-1 DISPARADA · PR-SN-2 EVALUADA_SIN_SUPERACIÓN · PR-SN-3 NO_EVALUADA · PR-SN-4 NO_EVALUADA en la admisión · PR-SN-5 EVALUADA_SIN_SUPERACIÓN · PR-SN-6 NO_EVALUADA · PR-SN-7 EN CURSO. Ninguno ha pasado todavía; la vara no se ha rebajado para ninguno. El detalle, con sus documentos, está en la tabla inglesa de arriba y en la página de evidencia.
- **El dataset:** 307 temporadas cerradas (002–308) de la ciudad de fondo continuo, espejadas y verificadas en verde, recomputado el 2026-12-31; 23 temporadas completas publicadas enteras en /dentro/; DOI del dataset [10.5281/zenodo.25717654](https://doi.org/10.5281/zenodo.25717654) y de los documentos [10.5281/zenodo.25772446](https://doi.org/10.5281/zenodo.25772446).
- **La custodia:** checkpoint Nº 6 (2026-12-31) con 1.312 cierres anclados, registro SHA-256 `18a4941f212d686afc3af71f96e9dc43036771337bb166ec1dc11eff567e13fe`, fichero SHA-256 `95d09bf79ff6e8a9112f16f0d5f65406e4bf50e5b61945618f4e95663ca9e3f3`, firma Ed25519, sello externo OpenTimestamps y custodia externa de Eve.
- **Los hallazgos** (acuerdo ≠ recuperación; sobre-inclusión y su corrección medida por catálogo cerrado; supervivencia de promesas no certificable por barrido determinista; invariante del singleton de antigüedad 0; dilación como modo de fallo de la asunción sin fecha; fidelidad de campo independiente de la recuperación del conjunto; contradicciones internas en esquinas no combinadas por la batería; el segundo verificador como prueba de la especificación; legibilidad del material a 3/3 por el lector de referencia) están desarrollados, con fecha y fuente, en la lista inglesa de arriba y en la página de evidencia.
