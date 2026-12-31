# © 2026 Guillermo Zaldívar Menéndez — Cepa Pública Project. All rights reserved.
# Reduced deterministic world of Cepa Phase 1 (determinism by seed;
# no data external to the project).
# The ground truth is computable: conservation of grains + maturities.
import hashlib


def cosecha_para(semilla, tick, agente, minimo, maximo):
    """Grains the world delivers to an agent in one tick. Deterministic."""
    h = hashlib.sha256(f"cepa-cosecha:{semilla}:{tick}:{agente}".encode("utf-8")).hexdigest()
    tramo = maximo - minimo + 1
    return minimo + (int(h[:8], 16) % tramo)


def verdad_promesa(promesa, tick_actual):
    """Truth state of a promise, calculated only from the ledger."""
    if promesa["pagado"] >= promesa["granos"]:
        return "cumplida"
    if tick_actual > promesa["vence_tick"]:
        return "incumplida"
    return "pendiente"
