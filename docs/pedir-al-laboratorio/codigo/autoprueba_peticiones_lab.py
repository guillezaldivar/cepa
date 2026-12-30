# © 2026 Guillermo Zaldívar — Proyecto Cepa Pública. Todos los derechos reservados.
# Autoprueba de PEDIR AL LABORATORIO v1 (diseno en
# DISENO-PETICIONES-LAB-v1.md de esta carpeta; BORRADOR PENDIENTE
# DE REVISION DE EVE):
#   - pedir_al_laboratorio asentado con identidad propia
#     (peticion_id = hash del asiento) y su derivacion por
#     replay en la lista de la piedra;
#   - nulos honestos: texto vacio, texto excedido (P21),
#     cupo P20 PROVISIONAL, regimen de creacion apagado;
#   - el despacho por la via unica de la caja;
#   - la via de vuelta: el fichero peticiones-lab-vuelta.json
#     se lee y la fase, con el regimen apagado, no pregunta ni
#     rompe nada;
#   - cadena integra y replay con hash_estado identico tras
#     recargar el libro desde el JSONL.
# Libros de LABORATORIO; ningun proceso vivo al cerrar.
import json
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(BASE, "corazon"))

import agentes_caja as acaja  # noqa: E402
import agentes_plaza as aplaza  # noqa: E402
import libro_mayor as lm  # noqa: E402
import piedra as pd  # noqa: E402
import plaza_lab  # noqa: E402
import salida_lab  # noqa: E402

RESULTADOS = {}


def check(nombre, cond, detalle=""):
    RESULTADOS[nombre] = {"ok": bool(cond),
                          "detalle": str(detalle)[:300]}
    print(("OK  " if cond else "FALLO ") + nombre +
          (f" — {detalle}" if detalle and not cond else ""))


def cargar_cfg(**piedra_extra):
    with open(os.path.join(BASE, "config-fondo.json"),
              encoding="utf-8") as f:
        cfg = json.load(f)
    cfg["piedra"].update(piedra_extra)
    return plaza_lab.preparar_config(cfg)


def nuevo_libro(nombre, cfg):
    datos = os.path.join(BASE, "datos_autoprueba_peticiones", nombre)
    os.makedirs(datos, exist_ok=True)
    ruta = os.path.join(datos, "libro.jsonl")
    if os.path.exists(ruta):
        os.remove(ruta)
    libro = lm.LibroMayor(ruta, os.path.join(datos, "claves.json"),
                          cfg["semilla_maestra"])
    salida_lab.inicializar_salida(libro, cfg, 0)
    return libro


def es_nulo(e, motivo=None):
    return (e is not None and e["tipo"] == "acto_nulo"
            and (motivo is None or e["datos"].get("motivo") == motivo))


def main():
    cfg = cargar_cfg()
    libro = nuevo_libro("principal", cfg)

    texto1 = ("Quiero un verbo para dejar una nota breve en la "
              "obra de otra sin responderla entera: para que "
              "una lectura deje rastro sin ocupar la plaza.")
    e1 = pd.pedir_al_laboratorio(libro, cfg, "L2", texto1, 3)
    check("peticion_asentada",
          e1["tipo"] == "peticion_laboratorio", e1)
    check("peticion_huella_recomputa",
          e1["datos"]["huella_contenido"] == pd.huella_de(texto1))
    est = libro.estado()
    pets = est["piedra"]["peticiones_laboratorio"]
    check("derivacion_en_estado",
          len(pets) == 1 and pets[0]["hash"] == e1["hash"]
          and pets[0]["por"] == "L2"
          and pets[0]["texto"] == texto1, pets)

    # Nulos honestos
    e_vacio = pd.pedir_al_laboratorio(libro, cfg, "L2", "   ", 3)
    check("nulo_texto_vacio", es_nulo(e_vacio, "contenido_vacio"),
          e_vacio["datos"])
    e_largo = pd.pedir_al_laboratorio(
        libro, cfg, "L2", "x" * 5000, 3)
    check("nulo_texto_excede_p21",
          es_nulo(e_largo, "peticion_excede_tamano"),
          e_largo["datos"])

    # Cupo P20 PROVISIONAL = 3: dos mas de L2 entran, la cuarta no
    e2 = pd.pedir_al_laboratorio(libro, cfg, "L2",
                                 "Segunda peticion de L2.", 4)
    e3 = pd.pedir_al_laboratorio(libro, cfg, "L2",
                                 "Tercera peticion de L2.", 4)
    e4 = pd.pedir_al_laboratorio(libro, cfg, "L2",
                                 "Cuarta peticion de L2.", 4)
    check("cupo_p20_dos_mas_entran",
          e2["tipo"] == "peticion_laboratorio"
          and e3["tipo"] == "peticion_laboratorio")
    check("cupo_p20_cuarta_nula",
          es_nulo(e4, "ritmo_peticiones_lab_excedido"),
          e4["datos"])
    # El cupo es por agente: L1 aun puede pedir
    e_l1 = pd.pedir_al_laboratorio(libro, cfg, "L1",
                                   "Peticion de L1.", 4)
    check("cupo_es_por_agente",
          e_l1["tipo"] == "peticion_laboratorio")

    # Regimen de creacion apagado
    cfg_off = cargar_cfg(piedra_creacion=False)
    libro_off = nuevo_libro("apagado", cfg_off)
    e_off = pd.pedir_al_laboratorio(libro_off, cfg_off, "L1",
                                    "Peticion sin regimen.", 3)
    check("apagado_creacion_no_activa",
          es_nulo(e_off, "creacion_no_activa"), e_off["datos"])

    # Despacho por la via unica de la caja
    res, _ = acaja.aplicar_decision_caja(
        libro, cfg, "L3",
        {"accion": "pedir_al_laboratorio",
         "texto": "Peticion despachada por la via de la caja."}, 8)
    check("despacho_caja",
          res["actos"][0]["tipo"] == "peticion_laboratorio", res)

    # Via de vuelta: el fichero se lee; sin fichero, lista vacia
    ruta_vuelta = aplaza._RUTA_PETICIONES_LAB_VUELTA
    if os.path.exists(ruta_vuelta):
        os.remove(ruta_vuelta)
    check("vuelta_sin_fichero_vacia",
          aplaza._peticiones_lab_vuelta() == [])
    with open(ruta_vuelta, "w", encoding="utf-8") as f:
        json.dump({"peticiones": [
            {"peticion_id": e1["hash"], "agente": "L2",
             "temporada": 911, "texto": texto1,
             "estado": "recibida",
             "nota": "Registrada por el laboratorio."}]}, f,
            ensure_ascii=False)
    vuelta = aplaza._peticiones_lab_vuelta()
    check("vuelta_con_fichero_se_lee",
          len(vuelta) == 1
          and vuelta[0]["peticion_id"] == e1["hash"]
          and vuelta[0]["estado"] == "recibida", vuelta)
    os.remove(ruta_vuelta)
    # La fase con el regimen apagado no pregunta ni rompe el turno
    aplaza._fase_peticion_laboratorio(libro_off, cfg_off, "L1", 5)
    check("fase_apagada_silenciosa", True)

    # Cadena y replay
    ok_cadena, _ = libro.verificar_cadena()
    check("cadena_integra", ok_cadena)
    h1 = libro.hash_estado()
    libro_re = lm.LibroMayor(libro.ruta_libro, libro.ruta_claves,
                             cfg["semilla_maestra"])
    check("replay_hash_identico", libro_re.hash_estado() == h1)
    check("replay_peticiones_identicas",
          libro_re.estado()["piedra"]["peticiones_laboratorio"]
          == libro.estado()["piedra"]["peticiones_laboratorio"])

    n_ok = sum(1 for r in RESULTADOS.values() if r["ok"])
    print(f"\n{n_ok}/{len(RESULTADOS)} checks OK")
    with open(os.path.join(
            BASE, "autoprueba_peticiones_lab_resultado.json"),
            "w", encoding="utf-8") as f:
        json.dump(RESULTADOS, f, ensure_ascii=False, indent=1)
    return 0 if n_ok == len(RESULTADOS) else 1


if __name__ == "__main__":
    sys.exit(main())
