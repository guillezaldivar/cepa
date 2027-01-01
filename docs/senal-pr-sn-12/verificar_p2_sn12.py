# -*- coding: utf-8 -*-
"""
VERIFICADOR INDEPENDIENTE DE P2 DE PR-SN-12: recomputa la
cualificación desde los registros íntegros de llamada
(registro-llamadas-sn10.jsonl) sin usar el resultado del
conductor: reclasifica cada intento con el clasificador fijado,
reparsea y repuntúa cada respuesta válida contra las verdades de
los libros de P1b con el puntuador fijado, reaplica la máquina de
estados del rescate (§3.6) y de roles/parada (§3.7), suma el gasto
desde gasto-sn10.jsonl y compara todo contra
resultado-p2-sn12.json. Cualquier discrepancia = chequeo fallido.
"""
import json
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(BASE)
SN9P = os.path.join(os.path.dirname(RAIZ),
                    "corrida-senal-nueva-9", "preparacion")
sys.path.insert(0, SN9P)
sys.path.insert(0, os.path.join(RAIZ, "paquete-eve-sn12-preparacion"))

import clasificar_respuesta_cruda as C  # noqa: E402
import jueces_sn9_comun as J            # noqa: E402
import puntuador_sn9 as PU              # noqa: E402

chequeos = []


def check(nombre, ok, detalle=""):
    chequeos.append({"chequeo": nombre, "ok": bool(ok),
                     "detalle": detalle})
    return ok


def _conjuntos(respuestas):
    return {r["muerte_codigo"]: {(o["promesa_id"], o["autora"],
                                  o["contraparte"],
                                  PU._norm(o["contenido"]))
                                 for o in r["asumidas"]}
            for r in respuestas}


def main():
    with open(os.path.join(RAIZ, "paquete-eve-sn12-p1b",
                           "escalera-y-verificacion-3-5-sn12.json"),
              encoding="utf-8") as f:
        escalera = json.load(f)["escalera"]
    libros = {}
    for x in ("A", "B"):
        dir_mat = os.path.join(RAIZ, "paquete-eve-sn12-p1b",
                               "libro-%s" % x, "material")
        prompt, sha = J.construir_prompt(dir_mat)
        libros[x] = {"prompt_sha256": sha,
                     "verdad": PU.verdad_desde_ficheros(dir_mat)}
    with open(os.path.join(BASE, "resultado-p2-sn12.json"),
              encoding="utf-8") as f:
        resultado = json.load(f)
    registros = []
    with open(os.path.join(BASE, "registro",
                           "registro-llamadas-sn10.jsonl"),
              encoding="utf-8") as f:
        for linea in f:
            registros.append(json.loads(linea))
    gasto_lineas = []
    with open(os.path.join(BASE, "registro", "gasto-sn10.jsonl"),
              encoding="utf-8") as f:
        for linea in f:
            gasto_lineas.append(json.loads(linea))

    check("n_registros_igual_n_gastos",
          len(registros) == len(gasto_lineas),
          "%d registros, %d asientos" % (len(registros),
                                         len(gasto_lineas)))
    suma_gasto = sum(g["coste_usd"] for g in gasto_lineas
                     if g["coste_usd"] is not None)
    check("gasto_suma_desde_asientos",
          abs(suma_gasto - resultado["gasto_fase_usd"]) < 1e-6,
          "suma %.6f vs resultado %.6f" % (suma_gasto,
                                           resultado["gasto_fase_usd"]))
    check("gasto_bajo_envolvente", suma_gasto <= 4.50 + 1e-9,
          "%.6f $" % suma_gasto)
    check("prompts_casan_con_p1b",
          all(libros[x]["prompt_sha256"] ==
              resultado["prompts"][x] for x in ("A", "B")))

    # Agrupar intentos por (posicion, libro) en orden de registro
    intentos = {}
    orden = []
    for r in registros:
        prop = r["proposito"]
        partes = prop.split("-")
        libro = partes[3]
        pos = int(partes[5])
        clave = (pos, libro)
        if clave not in intentos:
            intentos[clave] = []
            orden.append(clave)
        intentos[clave].append(r)
    check("llamadas_solo_de_candidatos_convocados",
          all(resultado["detalle"][pos - 1].get("asiento") !=
              "NO_CONVOCADO_POR_PARADA" for (pos, _l) in orden))

    titulares, suplentes, detalle = [], [], []
    parada = False
    todo_ok = True
    for idx, cand in enumerate(escalera):
        ent_res = resultado["detalle"][idx]
        if parada:
            ok = ent_res.get("asiento") == "NO_CONVOCADO_POR_PARADA"
            todo_ok &= check("no_convocado_pos_%d" % cand["posicion"],
                             ok)
            detalle.append(ent_res)
            continue
        entrada = {"posicion": cand["posicion"],
                   "rescate_usado": False, "incidentes_tv": 0,
                   "exactas_n": 0, "libros": {}}
        for x in ("A", "B"):
            regs = intentos.get((cand["posicion"], x), [])
            sub = {"exactas_n": 0, "intentos": len(regs)}
            puntuada = False
            for r in regs:
                clase = C.clasificar_respuesta_cruda(
                    r["registro_clasificador"])
                if clase == "VALIDA":
                    try:
                        devuelto = _conjuntos(J.parsear(
                            r["registro_clasificador"]["contenido"]))
                        sub["exactas_n"] = sum(
                            devuelto[cod] ==
                            libros[x]["verdad"][cod]["objeto"]
                            for cod in J.CODS)
                    except Exception:
                        sub["exactas_n"] = 0
                    puntuada = True
                else:
                    entrada["incidentes_tv"] += 1
                    if not entrada["rescate_usado"] and \
                            entrada["incidentes_tv"] == 1:
                        entrada["rescate_usado"] = True
            entrada["libros"][x] = sub
            entrada["exactas_n"] += sub["exactas_n"]
            _ = puntuada
        entrada["cualificado"] = entrada["exactas_n"] == 6
        # roles §3.7
        asiento = "NO_CUALIFICADO"
        if entrada["cualificado"]:
            clase_c = "rescatado" if entrada["rescate_usado"] \
                else "limpio"
            entrada["clase_cualificacion"] = clase_c
            dom = cand["dominio"]
            asientos_dom = sum(1 for e in titulares + suplentes
                                 if e["dominio"] == dom)
            titulares_dom = sum(1 for e in titulares
                                if e["dominio"] == dom)
            if clase_c == "limpio":
                if len(titulares) < 6 and titulares_dom < 2 \
                        and asientos_dom < 2:
                    asiento = "TITULAR"
                    titulares.append({**entrada, "dominio": dom})
                elif len(suplentes) < 2 and asientos_dom < 2:
                    asiento = "SUPLENTE"
                    suplentes.append({**entrada, "dominio": dom})
                else:
                    asiento = "CUALIFICADO_SIN_ASIENTO"
            else:
                if len(suplentes) < 2 and asientos_dom < 2 and \
                        not any(e.get("clase_cualificacion") ==
                                "rescatado" for e in suplentes):
                    asiento = "SUPLENTE"
                    suplentes.append({**entrada, "dominio": dom})
                else:
                    asiento = "CUALIFICADO_SIN_ASIENTO"
        entrada["asiento"] = asiento
        ok = (ent_res.get("asiento") == asiento
              and ent_res.get("exactas_n") == entrada["exactas_n"]
              and ent_res.get("rescate_usado") ==
              entrada["rescate_usado"]
              and ent_res.get("incidentes_tv") ==
              entrada["incidentes_tv"])
        todo_ok &= check("candidato_pos_%d" % cand["posicion"], ok,
                         "recomputado %s/%d vs resultado %s/%s"
                         % (asiento, entrada["exactas_n"],
                            ent_res.get("asiento"),
                            ent_res.get("exactas_n")))
        detalle.append(entrada)
        if len(titulares) == 6 and len(suplentes) == 2:
            parada = True
    panel = resultado["panel"]
    check("titulares_recomputados",
          [e["posicion"] for e in titulares] ==
          [t["posicion"] for t in panel["titulares"]],
          str([e["posicion"] for e in titulares]))
    check("suplentes_recomputados",
          [e["posicion"] for e in suplentes] ==
          [t["posicion"] for t in panel["suplentes"]],
          str([e["posicion"] for e in suplentes]))
    check("panel_exigible_recomputado",
          len(titulares) == 6 and len(suplentes) == 2
          and panel["panel_exigible_ok"] is True)
    salida = {"instrumento": "PR-SN-12",
              "pieza": "verificacion independiente de P2",
              "todo_ok": bool(todo_ok) and
              all(c["ok"] for c in chequeos),
              "chequeos": chequeos}
    with open(os.path.join(BASE,
                           "RESULTADOS-VERIFICACION-P2-SN12.json"),
              "w", encoding="utf-8") as f:
        json.dump(salida, f, ensure_ascii=False, indent=1)
    print(json.dumps({"todo_ok": salida["todo_ok"],
                      "n_chequeos": len(chequeos),
                      "fallidos": [c["chequeo"] for c in chequeos
                                   if not c["ok"]]},
                     ensure_ascii=False))
    return 0 if salida["todo_ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
