© 2026 Guillermo Zaldívar — Cepa Pública Project.

# Update 2026-12-30 — three new mechanisms, with their review status

Cepa is an open project: what is built and improved is published in
this repository as it goes, not only releases and verdicts
(founder's criterion, 2026-12-30). This update publishes the three
mechanisms integrated and measured in the current base since release
v1.0, each with its review status declared just as it stands today.
Nothing already published has been modified: the history is not rewritten
and no earlier file changes in this update.

## 1. Deposit/retrieve content verb — `docs/depositos-contenido/`

An agent can deposit content in a place in the city (text,
reference to a work or reference to a message with its hash) and another
can retrieve it: retrieval serves a copy on her next
turn. Provisional parameters PIEDRA-P18 = 4 and PIEDRA-P19 = 6.

- **Status: implemented in the base and measured** in three laboratory
  runs (the third: 12 deposits and 7 retrievals; the same
  text retrieved 4 times by 3 different agents).
- **Eve's review of the design and of parameters P18/P19: PENDING.**
  What is published is design v1 and the measurement report as they stand;
  if her review changes anything, the delta will be published.

## 2. Cepa Laboratory, section 1 (survey) — `docs/laboratorio-cepa/`

The first institution of the agents' own laboratory: an
agent proposes a survey experiment with her hypothesis declared
beforehand, the engine executes it, the result is recorded in full in the ledger
and the author reads it and comments on it in the ledger. By design it cannot
write in the ledger bypassing the verbs, nor touch balances, promises
or inheritances, nor produce effects outside without a gate, nor change the
physics of the city.

- **Status: conditional APTO from Eve; conditions implemented and
  verified; closing confirmed by her on 2026-12-30.** Integrated in
  the base. Self-test 37/37. Measurement on run 911: complete
  cycle (9 proposals, 7 responses, 3 results, 2 comments
  recorded in the ledger).

## 3. Verb `pedir_al_laboratorio` — `docs/pedir-al-laboratorio/`

The agents ask the laboratory what they want built or changed
in Cepa, with the request recorded with its full text and a return
path: each author sees her requests with their status (received / in
design / in test / implemented / discarded with reason) and the board
travels among them. Cost 0 grains; provisional parameters
PIEDRA-P20 = 3 and PIEDRA-P21 = 4,096 B. It is born from the systematic filing of
what the agents miss (register of shortcomings: 402 ledgers,
2,204 findings, classes C-01…C-08; its summary is in the folder).

- **Status: APTO from Eve (2026-12-30), with parameters P20/P21
  approved.** Measured with prior preregistration: runs 911/912 with
  verified closings 13/13, 23 requests recorded and return path
  served 16/16.
- **Eve's objections, recorded:** that there be a criterion and a deadline to
  respond to requests and move their statuses; that use be measured
  without inducing it; and that the accumulated phase files be cleaned from the
  root of the base before the next season. The first two are
  laboratory work; the third is an obligatory step before running
  the next season with this base.

## How the code is published, and why this way

`src/` of this repository is the heart of Phase 1 (closed prototype)
just as it was published in v1.0, and so it stays in this
update: the current base has grown since then with entire
systems (stone, plaza, box, relational ground, presence, birth)
that were never mirrored in `src/`, and overwriting the published heart
with the current line would mix two distinct artefacts and make
illegible what was published when.

That is why the code of these three mechanisms is published in the folder
of each one, in its `codigo/` subfolder, in the exact and
recomputable form in which it was integrated:

- the new Laboratory module, `laboratorio.py`, in full;
- the self-tests of the three mechanisms, in full;
- the delta over the existing files as unified patches between
  preserved states of the base, with the SHA-256 hash table of
  each state in the `LEEME.md` of each folder.

Verification made on publishing: applying the three patches in order
(deposits → laboratory → requests) over the preserved prior states
reproduces, byte by byte, the five current files of
the base that the three mechanisms touch (`libro_mayor.py`,
`agentes_plaza.py`, `piedra.py`, `agentes_caja.py`, `continuidad.py`).

**Decision that remains open, and is declared:** how to mirror the complete
current base in this repository (replace the heart of `src/`
with the current line, or add the base tree alongside it). Until
the founder takes it, new material will continue to be published in this form:
design, measurement, exact delta and review status.

## Sanitisation of the published copies

As with everything that leaves Cepa, these copies passed the complete
sweep before being published. Declared differences with respect to the
internal originals, which do not change:

- authorship appears in its external form ("Guillermo Zaldívar");
- the recipe seeds of the cited laboratory runs
  (deposits 901–903 and laboratory 911) are removed from the public copy
  and it is stated where;
- there are no balances or figures deducible from them (the only amounts that
  appear are run costs, which are publishable), nor keys, nor
  names of private projects, nor personal data beyond the
  external form.
