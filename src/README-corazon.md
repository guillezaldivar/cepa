© 2026 Guillermo Zaldívar Menéndez — Proyecto Cepa Pública [Cepa Pública Project]. All rights reserved.

# Cepa — Phase 1 (closed prototype)

Minimal heart of design v2 (§10): executable ledger of obligations over a
reduced deterministic world, 12 LLM agents in 2 lineages (local Ollama, qwen3.5:9b),
template control arm from the first day, daily death by calendar and
death card on a split screen (promise / collection / truth).

## Pieces

- `libro_mayor.py` — append-only ledger (JSONL) with SHA-256 hash chain and HMAC
  signature per agent. Each entry carries a provenance mark: *testimonio* [testimony] (declaration
  of an agent), *registro firmado* [signed record] (fact verified by the runtime) or
  *reconstrucción incierta* [uncertain reconstruction]. The state (balances, promises, wills) is derived by
  deterministic replay of the ledger: same acts ⇒ same state.
- `mundo.py` — ground truth: deterministic grain harvest by seed and
  promise deadlines. None of this is decided by a model.
- `agentes.py` — LLM turn (proposes an act in JSON; the runtime validates) and template
  turn (fixed rules: obligatory baseline of design v2 §1).
- `simulacion.py` — orchestrator: harvest, turns, acceptance with the counterparty's
  signature (nobody obliges another without their signature), deadlines, death and automatic
  collection by the heir according to the will.
- `ficha.py` — generates `datos/fichas/ficha-<agente>-tick<N>.md` at each death.
- `config.json` — **all** the government parameters (consensus, places,
  reputation, thresholds) and running parameters live here, commented. The code records
  no government value: the sharpened round can change them without touching the runtime.
- `autoprueba.py` — complete mini-simulation in `datos_autoprueba/` (separate ledger):
  4 ticks, the 16 agents, forced death of A1 and T1, verification of chain and of
  cards. Result in `autoprueba_resultado.json`, log in `autoprueba.log`.

## Use

- Self-test: `pythonw autoprueba.py`
- Official run (continues the ledger in `datos/`):
  `pythonw simulacion.py --ticks 6` (one day: 6 ticks and the daily death by calendar)
- All local: OpenRouter cost €0. No visible consoles: always launch with
  `pythonw.exe` or via a Windows scheduled task.
