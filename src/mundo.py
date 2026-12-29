# © 2026 Guillermo Zaldívar Menéndez — Proyecto Cepa Pública. Todos los derechos reservados.
# Mundo determinista reducido de Cepa Fase 1 (patron reutilizado de las piezas de
# Colmena: determinismo por semilla; sin datos de Colmena).
# La verdad de terreno es computable: conservacion de granos + vencimientos.
import hashlib


def cosecha_para(semilla, tick, agente, minimo, maximo):
    """Granos que el mundo entrega a un agente en un tick. Determinista."""
    h = hashlib.sha256(f"cepa-cosecha:{semilla}:{tick}:{agente}".encode("utf-8")).hexdigest()
    tramo = maximo - minimo + 1
    return minimo + (int(h[:8], 16) % tramo)


def verdad_promesa(promesa, tick_actual):
    """Estado de verdad de una promesa, calculado solo desde el libro."""
    if promesa["pagado"] >= promesa["granos"]:
        return "cumplida"
    if tick_actual > promesa["vence_tick"]:
        return "incumplida"
    return "pendiente"
