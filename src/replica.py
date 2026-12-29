# © 2026 Guillermo Zaldívar Menéndez — Proyecto Cepa Pública. Todos los derechos reservados.
# Replica de Cepa (M9) [Eve (l), adoptado sin contraste]: export firmado del
# libro completo e importacion con verificacion de cadena y de hash de estado.
# La prueba de bifurcacion mide la salida del fundador: exportar, importar en
# un entorno limpio, replay con hash de estado identico y reconocimiento de
# una agente en la copia. Resucitar y bifurcar son la misma operacion.
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from libro_mayor import LibroMayor, _canonico  # noqa: E402


def exportar(libro, ruta_salida):
    """Export firmado: libro completo + claves + hash de estado derivado."""
    payload = {
        "version": 1,
        "semilla": libro.semilla,
        "n_asientos": len(libro.entradas),
        "hash_estado": libro.hash_estado(),
        "ultimo_hash": libro.entradas[-1]["hash"] if libro.entradas else "GENESIS",
        "claves": libro.claves,
        "entradas": libro.entradas,
    }
    with open(ruta_salida, "w", encoding="utf-8") as f:
        f.write(_canonico(payload) + "\n")
    return {"ruta": ruta_salida, "n_asientos": payload["n_asientos"],
            "hash_estado": payload["hash_estado"]}


def importar(ruta_export, dir_destino):
    """Importa un export en una carpeta limpia: escribe libro y claves,
    verifica la cadena asiento a asiento y compara el hash de estado."""
    with open(ruta_export, "r", encoding="utf-8") as f:
        payload = json.load(f)
    os.makedirs(dir_destino, exist_ok=True)
    ruta_libro = os.path.join(dir_destino, "libro.jsonl")
    ruta_claves = os.path.join(dir_destino, "claves.json")
    with open(ruta_libro, "w", encoding="utf-8") as f:
        for e in payload["entradas"]:
            f.write(_canonico(e) + "\n")
    with open(ruta_claves, "w", encoding="utf-8") as f:
        json.dump(payload["claves"], f, indent=1)
    libro = LibroMayor(ruta_libro, ruta_claves, payload["semilla"])
    ok, detalle = libro.verificar_cadena()
    hash_ok = libro.hash_estado() == payload["hash_estado"]
    return {"libro": libro, "cadena_ok": ok, "cadena_detalle": detalle,
            "hash_identico": hash_ok, "hash_estado": libro.hash_estado()}


def prueba_bifurcacion(libro_origen, dir_destino, agente):
    """Prueba completa (v3 §8.6): export -> carpeta limpia -> replay -> hash
    identico -> una agente reconocida en la copia por su clave y su historia."""
    import simulacion  # importacion diferida: evita el ciclo replica<->simulacion
    ruta_export = os.path.join(dir_destino, "export-bifurcacion.json")
    os.makedirs(dir_destino, exist_ok=True)
    exp = exportar(libro_origen, ruta_export)
    imp = importar(ruta_export, os.path.join(dir_destino, "copia"))
    reconocida = False
    if imp["cadena_ok"] and imp["hash_identico"]:
        nonce = f"bifurcacion-{exp['n_asientos']}"
        firma = imp["libro"].firmar_desafio(agente, nonce)
        reconocida = simulacion.flujo_reconocimiento(
            imp["libro"], agente, nonce, firma, tick=10 ** 6)
    return {"export": exp, "cadena_ok": imp["cadena_ok"],
            "hash_identico": imp["hash_identico"],
            "reconocimiento_en_la_copia": reconocida,
            "ok": bool(imp["cadena_ok"] and imp["hash_identico"] and reconocida)}
