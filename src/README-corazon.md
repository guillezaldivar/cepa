© 2026 Guillermo Zaldívar Menéndez — Proyecto Cepa Pública. Todos los derechos reservados.

# Cepa — Fase 1 (prototipo cerrado)

Corazón mínimo del diseño v2 (§10): libro mayor ejecutable de obligaciones sobre un
mundo determinista reducido, 12 agentes LLM en 2 linajes (Ollama local, qwen3.5:9b),
brazo de control por plantilla desde el primer día, muerte diaria por calendario y
ficha de muerte a pantalla partida (promesa / cobro / verdad).

## Piezas

- `libro_mayor.py` — libro append-only (JSONL) con cadena de hashes SHA-256 y firma
  HMAC por agente. Cada asiento lleva marca de procedencia: *testimonio* (declaración
  de un agente), *registro firmado* (hecho verificado por el runtime) o
  *reconstrucción incierta*. El estado (saldos, promesas, testamentos) se deriva por
  replay determinista del libro: mismos actos ⇒ mismo estado.
- `mundo.py` — verdad de terreno: cosecha de granos determinista por semilla y
  vencimientos de promesas. Nada de esto lo decide un modelo.
- `agentes.py` — turno LLM (propone un acto en JSON; el runtime valida) y turno de
  plantilla (reglas fijas: baseline obligatorio del diseño v2 §1).
- `simulacion.py` — orquestador: cosecha, turnos, aceptación con firma de la
  contraparte (nadie obliga a otro sin su firma), vencimientos, muerte y cobro
  automático al heredero según el testamento.
- `ficha.py` — genera `datos/fichas/ficha-<agente>-tick<N>.md` en cada muerte.
- `config.json` — **todos** los parámetros de gobierno (consenso, plazas,
  reputación, umbrales) y de marcha viven aquí, comentados. El código no graba
  ningún valor de gobierno: la ronda afilada puede cambiarlos sin tocar el runtime.
- `autoprueba.py` — mini-simulación completa en `datos_autoprueba/` (libro aparte):
  4 ticks, los 16 agentes, muerte forzada de A1 y T1, verificación de cadena y de
  fichas. Resultado en `autoprueba_resultado.json`, log en `autoprueba.log`.

## Uso

- Autoprueba: `pythonw autoprueba.py`
- Corrida oficial (continúa el libro en `datos/`):
  `pythonw simulacion.py --ticks 6` (un día: 6 ticks y la muerte diaria por calendario)
- Todo local: coste OpenRouter 0 €. Sin consolas visibles: lanzar siempre con
  `pythonw.exe` o mediante tarea programada de Windows.
