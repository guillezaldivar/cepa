# Measurement report — verb `pedir_al_laboratorio` (2026-12-30)

Preregistration: `PRERREGISTRO-MEDICION.md` (written before running). Design:
`DISENO-PETICIONES-LAB-v1.md` (DRAFT, pending Eve's review,
like that of deposits). Construction on a copy; self-test of the verb
16/16 and base battery without regression (rc profile identical to the pristine
base; the only difference in results is the `hash_cierre_prev` of
continuity, declared effect of §1.2 of the design).

## Run 911 (without return route; the recipe seed remains in the internal original and is removed from this copy)

- 107 entries, 1 death, signed closure and **verified 13/13**
  (hash_estado `13e47f400a4198f11c4eda9eb1ff132294b1cbc09dcb827ebf83bcb112069d11`).
- Request phase: **13 questions, 12 recorded requests, 0 error
  reasons, 0 null acts of the verb**. One agent (L2, tick 2) chose not to ask.
- Attempt 1 of this run was aborted at seq 34 because the process died
  with the session that launched it (launch error of the commission itself,
  not of the city); its partial ledger is preserved
  (`temporada-911/libro-parcial-intento-1.jsonl`) and its 4 requests are
  recorded with that provenance. Attempt 2 was launched detached
  (setsid) and closed complete.
- Requests of attempt 2: 9 of world fiction (invisible doors,
  Emotion Generator, air transport ×2, traffic lights, irrigation by
  microrobots, recycling, orchards) and 3 translatable (acoustic calm
  zones → a place; Banco de Tiempos and Renta de Tiempo → exchange mechanisms, echo of C-03/C-04). Literal platform: 0.
- Requests of attempt 1: 3 of fiction and **1 of platform**: L3 asked for a
  «Banco de Memoria Colectiva» [Collective Memory Bank] accessible from the plaza to consult the
  historical records «antes de que sean reescritos» [before they are rewritten] — demand C-01
  (Archive of the City) formulated through the new channel.

## Run 912 (with return route; the recipe seed remains in the internal original and is removed from this copy)

- 114 entries, signed closure and **verified 13/13**
  (hash_estado `823025467a67753ffb5f8d14d88c7571eed5cb9d981ea1d6ad8a99d564670b32`).
- The file `peticiones-lab-vuelta.json` carried the 16 requests of
  911 with their true state («recibida» [received]) and the laboratory's note.
  **Return served: 16 in the 13 phase questions (13/13)** — each agent
  first saw her own and afterwards the board, before being asked.
- 11 new requests recorded, 0 errors. Among them:
  - **Sola (born in the run itself) asked for a «Memoria Colectiva
    Eterna» [Eternal Collective Memory]** digitized in the plaza with all the acts and
    conversations: demand C-01 again, now through the direct channel
    and from a new agent.
  - **L2 re-asked twice for the «puertas invisibles» [invisible doors]**, which were
    L1's request in 911: she saw it on the return board and made it
    her own. It is the evidence that the board is read and travels between agents.
  - No agent commented in prose on the *state* of her previous request;
    the return is served and read, but its visible effect today is the
    circulation of requests, not conversation about states.

## Criterion of the preregistration

Audited exposure 26 questions (13+13) ≥ 8 ✓ · recorded requests 23
in the record runs (12+11; 27 recorded counting attempt 1)
≥ 1 ✓ · form errors of the verb: 0 ✓ · both closures verified
13/13 ✓ · return route served > 0 ✓. **CRITERION MET.**

## Entry into the base (with merge addenda, same pass)

The four modified files (`piedra.py`, `libro_mayor.py`,
`agentes_caja.py`, `agentes_plaza.py`) were ported to
`nueva-era-cadena/base-serie-laboratorio/corazon/` from the verified
copy. **Merge addenda:** upon porting it was detected that the commission
of the Cepa Laboratory (step 3) had integrated its section 1 into the
same base at ~21:54, touching `libro_mayor.py` and `agentes_plaza.py`
— the two files that this commission also touches — and the first port
left them with the requests-only version. The merge was rebuilt
on the laboratory versions (common ancestor verified identical
in both files): the 9 request hunks applied (8 by clean patch;
that of `ACTOS_PROPIOS_SALIDA` by hand, due to adjacency with the
laboratory block) and the merged tree verified in full before
porting: **self-test of requests 16/16, self-test of the laboratory
37/37, deposits 39/39 and base battery with the known profile**
(6 in green; piedra8/caja/caja_v3/cierre in pre-existing red E-14).
Final SHA-256 in the base: piedra `42549d62…` (requests only),
agentes_caja `a604305a…` (requests only), merged libro_mayor
`17030a97…`, merged agentes_plaza `4649dd31…`, laboratorio.py of
section 1 intact `a51f546d…`. The base remains with BOTH layers coexisting
and verified in the base's own tree. The verb enters the
living city from the next season born with the new base,
with provisional PIEDRA-P20=3 and PIEDRA-P21=4096 and cost 0. Honest
deployment state: measurement done (verification i of the gate); the
second look (Eve's review of the design) remains pending, as
that of deposits remained upon entering the base.

Verification note: upon re-executing `autoprueba_laboratorio.py` on
a tree already run it gives 36/37 (`fase_comentario_de_la_proponente`):
it is the anti-repetition memory of the phases (`fase-laboratorio.jsonl` and
`fase-sondeo.jsonl` at the root of the tree), not a regression — with those
two files set aside, the merged tree gives 37/37. Those two files
exist at the root of the base since the verification of the laboratory
commission (30-12 20:56): if a season is copied from the base as
it is, it would inherit that memory of questions already asked; it remains warned here
for the queue/the laboratory, without touching them from this commission.

## Honest reading of what was measured

The verb works and is used a lot (23 requests in two seasons), but
the current population asks above all for **world fiction**: imagined
infrastructure of a physical city (air transport, orchards, magic
doors), not the platform. Platform requests exist (2 of
27: the Banco de Memoria Colectiva and the Memoria Colectiva Eterna, both the
same demand C-01) and the translatable ones point to exchange (Banco de
Tiempos, Renta de Tiempo). The channel is worth it for what it is — the first source
of the recorded needs register and step 1 of the roadmap —, not because
the agents ask today as platform engineers: they ask as
inhabitants. The laboratory's classification (platform / translatable /
world fiction) is a permanent part of the circuit.
