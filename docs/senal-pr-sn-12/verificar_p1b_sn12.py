# -*- coding: utf-8 -*-
"""
VERIFICACION DEL PAQUETE P1b DE PR-SN-12: recomputa, desde las
copias que viajan en el paquete, todo lo que el documento P1B
asienta:

- las huellas del manifiesto y la raiz del paquete;
- la ronda gobernante desde T_APTO con la pieza gobernante de
  entropia, y E contra la firma de la ronda asentada;
- las derivaciones publicas desde E;
- la escalera reconstruida desde el registro congelado (huella
  verificada) y comparada con la pieza de la escalera: orden,
  costes, suma, cota B recomputada y condiciones §3.5.1/§3.5.2;
- los libros: huellas contra la pieza de libros, semillas de
  instancia recomputadas desde semilla_libros, y la medida
  completa (rangos congelados y patrones exactos de clases) con
  las definiciones de computar_metricas_sn9.py;
- la derivacion del PC: consistencia de sus campos publicos
  (E, ronda, compromiso de S12 igual al publicado en la
  preparacion). La semilla de corrida no se recomputa aqui: S12
  no sale del PC por diseno, y su comprobacion es la del
  revelado (§4.5), con el compromiso publico asentado en P1b.

Uso: verificar_p1b_sn12.py [registro_congelado] [prep_sn12]
     [prep_sn9]  (rutas con valores por defecto del expediente)
"""
import hashlib
import json
import os
import sys

PAQ = os.path.dirname(os.path.abspath(__file__))
EXPEDIENTE = os.path.dirname(PAQ)
REGISTRO = (sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    EXPEDIENTE, "paquete-eve-sn12-preparacion",
    "elegibilidad-delta2-resultado.json"))
PREP_SN12 = (sys.argv[2] if len(sys.argv) > 2 else os.path.join(
    EXPEDIENTE, "paquete-eve-sn12-preparacion"))
sys.path.insert(0, PAQ)
sys.path.insert(0, PREP_SN12)

import entropia_sn12 as EN  # noqa: E402
import generar_libros_sn12 as GL  # noqa: E402

chequeos = []


def chk(nombre, ok, detalle=""):
    chequeos.append({"chequeo": nombre, "ok": bool(ok),
                     "detalle": detalle})
    print(("OK  " if ok else "FALLO ") + nombre +
          ((" — " + detalle) if detalle else ""))


def sha256_fichero(ruta):
    with open(ruta, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def main():
    # --- manifiesto y raiz
    with open(os.path.join(PAQ, "MANIFIESTO-SN12-P1B.json"),
              encoding="utf-8") as f:
        man = json.load(f)
    mal = []
    for nombre, huella in man["piezas"].items():
        ruta = os.path.join(PAQ, nombre)
        if not os.path.exists(ruta) or sha256_fichero(ruta) != huella:
            mal.append(nombre)
    chk("huellas_del_manifiesto", not mal, "fallan: %s" % mal)
    lineas = "".join("%s:%s\n" % (n, man["piezas"][n])
                     for n in sorted(man["piezas"]))
    raiz = hashlib.sha256(lineas.encode("utf-8")).hexdigest()
    chk("raiz_del_paquete", raiz == man["raiz"], raiz)

    # --- entropia y derivaciones
    with open(os.path.join(PAQ, "ronda-6778385-drand.json"),
              encoding="utf-8") as f:
        ronda = json.load(f)
    with open(os.path.join(PAQ, "escalera-y-verificacion-3-5-sn12.json"),
              encoding="utf-8") as f:
        esc = json.load(f)
    t_apto = esc["t_apto_unix"]
    chk("ronda_gobernante_desde_T_APTO",
        EN.primera_ronda_desde(t_apto) == ronda["round"] == 6778385,
        "primera_ronda_desde(%d) = %d"
        % (t_apto, EN.primera_ronda_desde(t_apto)))
    chk("instante_de_la_ronda",
        EN.instante_ronda(ronda["round"]) == esc["instante_ronda_unix"])
    E = ronda["randomness"]
    chk("E_contra_firma",
        hashlib.sha256(bytes.fromhex(ronda["signature"])).hexdigest()
        == E, E)
    chk("E_en_la_pieza_de_escalera", esc["E"] == E)
    deriv = EN.derivaciones(E, "0" * 64)
    chk("semilla_orden_recomputada",
        deriv["semilla_orden"] == esc["semilla_orden"])
    chk("semilla_libros_recomputada",
        deriv["semilla_libros"] == esc["semilla_libros"])

    # --- derivacion del PC (campos publicos)
    with open(os.path.join(PAQ, "derivacion-pc-sn12.json"),
              encoding="utf-8") as f:
        dpc = json.load(f)
    chk("derivacion_pc_consistente",
        dpc["E"] == E and dpc["ronda_gobernante"] == 6778385
        and dpc["coincide_compromiso_s12"]
        and dpc["compromiso_s12_recomputado"] == esc["compromiso_s12"]
        and dpc["compromiso_semilla_corrida"]
        == esc["compromiso_semilla_corrida"],
        "compromiso_semilla_corrida = %s"
        % dpc["compromiso_semilla_corrida"])

    # --- escalera reconstruida y §3.5
    chk("huella_registro_congelado",
        sha256_fichero(REGISTRO)
        == "4fd7adfc8922c1f0a67c6e3543bf192183b92067d569f6946bd81175"
           "e42709a3")
    with open(REGISTRO, encoding="utf-8") as f:
        reg = json.load(f)
    sys.path.insert(0, PAQ)
    import construir_escalera_sn12 as CE
    reconstruida = CE.construir_escalera(esc["semilla_orden"],
                                         reg["elegibles"])
    campos = ("posicion", "ronda_de_dominio", "dominio", "id",
              "canonical_slug", "proveedor", "endpoint_tag",
              "coste_max_llamada_completo_usd",
              "coste_max_candidato_completo_usd")
    igual = (len(reconstruida) == len(esc["escalera"]) and all(
        all(a[c] == b[c] for c in campos)
        for a, b in zip(reconstruida, esc["escalera"])))
    chk("escalera_reconstruida_identica", igual)
    suma = sum(x["coste_max_candidato_completo_usd"]
               for x in reconstruida)
    B = CE.cota_B(reg["elegibles"])
    chk("suma_y_cota_B",
        abs(suma - esc["suma_peor_caso_escalera_usd"]) < 1e-9
        and abs(B - esc["cota_B_recomputada_usd"]) < 1e-9
        and abs(B - 4.37852004) < 1e-9,
        "suma = %.10f; B = %.8f" % (suma, B))
    chk("condiciones_3_5_1_y_3_5_2",
        esc["cumple_3_5_1"] and esc["cumple_3_5_2"]
        and esc["n_distintos"] >= 18 and suma <= 4.50,
        "n_distintos = %d; suma <= 4,50" % esc["n_distintos"])
    chk("universo_del_diseno",
        esc["registro_congelado"]["universo_es_el_del_diseno"]
        and len(reg["elegibles"]) == 157
        and reg["n_dominios_final"] == 88)

    # --- libros
    with open(os.path.join(PAQ, "libros-p1b-sn12.json"),
              encoding="utf-8") as f:
        libros = json.load(f)
    for tipo, carpeta_libro, clave_res in (
            ("A", "libro-A", "semilla_sombra"),
            ("B", "libro-B", "semilla_canario")):
        elegido = libros["libros"][tipo]["elegido"]
        carpeta = os.path.join(PAQ, carpeta_libro)
        semilla = EN.semilla_instancia(esc["semilla_libros"], tipo,
                                       elegido["k"])
        chk("libro_%s_semilla_de_instancia" % tipo,
            semilla == elegido["semilla_maestra"],
            "(%s, k=%d) -> %d" % (tipo, elegido["k"], semilla))
        nombre_res = ("sombra_resultado.json" if tipo == "A"
                      else "canario_resultado.json")
        with open(os.path.join(carpeta, nombre_res),
                  encoding="utf-8") as f:
            res = json.load(f)
        chk("libro_%s_generador_ok_y_semilla_asentada" % tipo,
            bool(res.get("ok")) and res.get(clave_res) == semilla)
        med = GL.medir(carpeta)
        fallos = GL.comprobar(med, tipo)
        chk("libro_%s_predicados_3_4" % tipo, not fallos,
            "; ".join(fallos[:3]))
        chk("libro_%s_huellas" % tipo,
            med["huella_libro_jsonl"]
            == elegido["medicion"]["huella_libro_jsonl"]
            and med["prompt_sha256"]
            == elegido["medicion"]["prompt_sha256"]
            and med["huellas_material"]
            == elegido["medicion"]["huellas_material"])

    fallos = [c for c in chequeos if not c["ok"]]
    print("TOTAL: %d/%d chequeos en verde"
          % (len(chequeos) - len(fallos), len(chequeos)))
    resultado = {"pieza": "verificar_p1b_sn12.py",
                 "chequeos": chequeos,
                 "total": len(chequeos), "fallos": len(fallos),
                 "resumen": "%d/%d chequeos en verde"
                 % (len(chequeos) - len(fallos), len(chequeos))}
    with open(os.path.join(PAQ, "RESULTADOS-VERIFICACION-P1B-SN12.json"),
              "w", encoding="utf-8") as f:
        json.dump(resultado, f, ensure_ascii=False, indent=1)
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
