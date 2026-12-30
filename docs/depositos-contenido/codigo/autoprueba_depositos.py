# © 2026 Guillermo Zaldívar — Proyecto Cepa Pública. Todos los derechos reservados.
# Autoprueba de DEPOSITOS EN LUGARES v1 (diseno en
# DISENO-DEPOSITOS-v1.md de esta carpeta; BORRADOR PENDIENTE DE
# REVISION DE EVE):
#   - depositar_contenido en sus tres formas (texto entero,
#     referencia a obra, referencia a mensaje de plaza) y su
#     derivacion por replay sobre el lugar;
#   - recuperar_contenido como COPIA asentada: el deposito
#     permanece, cada recuperacion es un asiento y su historia
#     se deriva; el contenido servido es el depositado;
#   - nulos honestos: clase no depositable, lugar/deposito
#     inexistentes, forma invalida, texto vacio o excedido,
#     referencia que no recomputa, cupos PIEDRA-P18/P19
#     PROVISIONALES, regimen de creacion apagado;
#   - el indice de contenidos del lugar (M-DEP-1) dentro de
#     texto_obra y la cita de deposito desde una obra (M-DEP-2)
#     asentada, derivada y servida;
#   - el despacho por la via unica de la caja con el servicio
#     de recuperacion en el resultado (M-DEP-3);
#   - la herencia: los depositos viajan en la seccion de caja
#     y se re-derivan en el libro nuevo;
#   - cadena integra y replay con hash_estado identico tras
#     recargar el libro desde el JSONL.
# Libros de LABORATORIO; ningun proceso vivo al cerrar.
import json
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(BASE, "corazon"))

import agentes_caja as acaja  # noqa: E402
import continuidad as cont  # noqa: E402
import conversacion as conv  # noqa: E402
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
    datos = os.path.join(BASE, "datos_autoprueba_depositos", nombre)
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
    # Un sitio y una obra de texto, de autoras distintas
    e_sitio = pd.inscribir_obra(
        libro, cfg, "L1", "La Estación de las Maletas",
        "Para guardar los ecos del exterior.", 2, clase="espacio")
    sitio = e_sitio["hash"]
    check("sitio_inscrito", e_sitio["tipo"] == "inscribir_obra")
    e_obra = pd.inscribir_obra(
        libro, cfg, "L2", "Crónica del quebrantahuesos",
        "Los pollos del quebrantahuesos de Picos de Europa.", 2)
    obra = e_obra["hash"]
    check("obra_inscrita", e_obra["tipo"] == "inscribir_obra")
    e_msg = conv.mensaje_plaza(
        libro, cfg, "L3",
        "He escuchado la lluvia torrencial de la DANA Adam.", 3)
    check("mensaje_plaza", e_msg["tipo"] == "mensaje_plaza")

    # --- depositar: las tres formas ---
    texto_eco = ("Eco servido por la ventana: lluvias de la DANA "
                 "Adam sobre el distrito, 29-12-2026.")
    e_d1 = pd.depositar_contenido(libro, cfg, "L3", sitio, 4,
                                  texto=texto_eco)
    check("depositar_texto", e_d1["tipo"] == "depositar_contenido",
          e_d1["datos"])
    dep1 = e_d1["hash"]
    e_d2 = pd.depositar_contenido(
        libro, cfg, "L1", sitio, 4,
        referencia={"tipo": "obra", "obra": obra})
    check("depositar_ref_obra", e_d2["tipo"] == "depositar_contenido",
          e_d2["datos"])
    dep2 = e_d2["hash"]
    e_d3 = pd.depositar_contenido(
        libro, cfg, "L2", sitio, 4,
        referencia={"tipo": "mensaje", "seq": e_msg["seq"]})
    check("depositar_ref_mensaje",
          e_d3["tipo"] == "depositar_contenido", e_d3["datos"])
    dep3 = e_d3["hash"]
    est = libro.estado()
    deps = est["piedra"]["obras"][sitio]["depositos"]
    check("derivacion_tres_depositos", len(deps) == 3
          and [d["forma"] for d in deps] == ["texto", "obra", "mensaje"]
          and deps[0]["texto"] == texto_eco
          and deps[0]["por"] == "L3"
          and deps[2]["referencia"]["huella_contenido"]
          == pd.huella_de(e_msg["datos"]["contenido"]))
    check("deposito_no_toca_huella_obra",
          est["piedra"]["obras"][sitio]["n_tramos"] == 1)

    # --- nulos honestos del deposito ---
    check("nulo_en_obra_de_texto", es_nulo(
        pd.depositar_contenido(libro, cfg, "L1", obra, 5, texto="x"),
        "clase_no_depositable"))
    check("nulo_lugar_inexistente", es_nulo(
        pd.depositar_contenido(libro, cfg, "L1", "no-existe", 5,
                               texto="x"), "obra_inexistente"))
    check("nulo_forma_invalida", es_nulo(
        pd.depositar_contenido(libro, cfg, "L1", sitio, 5),
        "forma_deposito_invalida"))
    check("nulo_ambas_formas", es_nulo(
        pd.depositar_contenido(
            libro, cfg, "L1", sitio, 5, texto="x",
            referencia={"tipo": "obra", "obra": obra}),
        "forma_deposito_invalida"))
    check("nulo_texto_vacio", es_nulo(
        pd.depositar_contenido(libro, cfg, "L1", sitio, 5, texto="  "),
        "contenido_vacio"))
    check("nulo_texto_excede", es_nulo(
        pd.depositar_contenido(libro, cfg, "L1", sitio, 5,
                               texto="a" * 8193), "tramo_excede_tamano"))
    check("nulo_ref_mensaje_fantasma", es_nulo(
        pd.depositar_contenido(
            libro, cfg, "L1", sitio, 5,
            referencia={"tipo": "mensaje", "seq": 9999}),
        "referencia_invalida"))
    check("nulo_ref_tipo_fuera", es_nulo(
        pd.depositar_contenido(
            libro, cfg, "L1", sitio, 5,
            referencia={"tipo": "objeto", "objeto": "x"}),
        "referencia_invalida"))

    # --- recuperar: copia asentada, por otra y por la propia ---
    e_r1, txt_r1 = pd.recuperar_contenido(libro, cfg, "L2", sitio,
                                          dep1, 6)
    check("recuperar_otra", e_r1["tipo"] == "recuperar_contenido"
          and txt_r1 == texto_eco, (e_r1["datos"], txt_r1))
    e_r2, txt_r2 = pd.recuperar_contenido(libro, cfg, "L3", sitio,
                                          dep1, 6)
    check("recuperar_la_propia", e_r2["tipo"] == "recuperar_contenido"
          and txt_r2 == texto_eco)
    est = libro.estado()
    dep1_est = est["piedra"]["obras"][sitio]["depositos"][0]
    check("copia_no_traslado", len(dep1_est["recuperaciones"]) == 2
          and [r["por"] for r in dep1_est["recuperaciones"]]
          == ["L2", "L3"]
          and dep1_est["texto"] == texto_eco)
    e_r3, txt_r3 = pd.recuperar_contenido(libro, cfg, "L1", sitio,
                                          dep2, 6)
    check("recuperar_ref_obra_sirve_la_obra",
          e_r3["tipo"] == "recuperar_contenido"
          and "Crónica del quebrantahuesos" in txt_r3
          and "quebrantahuesos de Picos" in txt_r3, txt_r3[:120])
    e_r4, txt_r4 = pd.recuperar_contenido(libro, cfg, "L1", sitio,
                                          dep3, 6)
    check("recuperar_ref_mensaje_sirve_el_mensaje",
          e_r4["tipo"] == "recuperar_contenido"
          and txt_r4 == e_msg["datos"]["contenido"], txt_r4)
    e_rx, txt_rx = pd.recuperar_contenido(libro, cfg, "L1", sitio,
                                          "no-existe", 6)
    check("nulo_deposito_inexistente",
          es_nulo(e_rx, "deposito_inexistente") and txt_rx is None)

    # --- el indice del lugar (M-DEP-1) ---
    vista = pd.texto_obra(libro.estado(), sitio, cfg["piedra"])
    check("indice_en_texto_obra",
          "Contenidos depositados en este lugar" in vista["texto"]
          and dep1 in vista["texto"]
          and "recuperado 2 vez/veces" in vista["texto"])

    # --- la cita desde una obra (M-DEP-2) ---
    e_cita = pd.inscribir_obra(
        libro, cfg, "L2", "Lo que la Estación guardaba",
        "Escribo desde lo guardado.", 7,
        cita_deposito={"lugar": sitio, "deposito": dep1})
    check("inscribir_con_cita", e_cita["tipo"] == "inscribir_obra",
          e_cita["datos"])
    obra_cita = e_cita["hash"]
    est = libro.estado()
    citas = est["piedra"]["obras"][obra_cita]["citas"]
    check("cita_derivada", len(citas) == 1
          and citas[0]["deposito"] == dep1
          and citas[0]["por"] == "L2")
    vista_cita = pd.texto_obra(libro.estado(), obra_cita,
                               cfg["piedra"])
    check("cita_servida", "Citas a depositos guardados"
          in vista_cita["texto"]
          and "La Estación de las Maletas" in vista_cita["texto"])
    check("nulo_cita_fantasma", es_nulo(
        pd.inscribir_obra(
            libro, cfg, "L3", "Otra obra cualquiera",
            "Sin cita valida.", 7,
            cita_deposito={"lugar": sitio, "deposito": "no-existe"}),
        "cita_deposito_invalida"))
    check("sin_cita_asiento_de_siempre",
          "cita_deposito" not in e_obra["datos"])

    # --- cupos provisionales P18/P19 ---
    libro2 = nuevo_libro("cupos", cfg)
    s2 = pd.inscribir_obra(libro2, cfg, "L1", "Sitio de cupos",
                           "Sitio.", 2, clase="lugar")["hash"]
    ult = None
    for i in range(4):
        ult = pd.depositar_contenido(libro2, cfg, "L2", s2, 3,
                                     texto=f"contenido {i}")
    check("cupo_p18_cuatro_ok", ult["tipo"] == "depositar_contenido")
    check("cupo_p18_quinto_nulo", es_nulo(
        pd.depositar_contenido(libro2, cfg, "L2", s2, 3,
                               texto="contenido 5"),
        "ritmo_depositos_excedido"))
    dep_cupo = ult["hash"]
    for i in range(6):
        e_r, _ = pd.recuperar_contenido(libro2, cfg, "L3", s2,
                                        dep_cupo, 4)
    check("cupo_p19_seis_ok", e_r["tipo"] == "recuperar_contenido")
    e_r7, _ = pd.recuperar_contenido(libro2, cfg, "L3", s2,
                                     dep_cupo, 4)
    check("cupo_p19_septima_nula",
          es_nulo(e_r7, "ritmo_recuperaciones_excedido"))

    # --- regimen apagado ---
    cfg_off = cargar_cfg(piedra_creacion=False)
    libro3 = nuevo_libro("apagado", cfg_off)
    s3 = pd.inscribir_obra(libro3, cfg_off, "L1", "Sitio apagado",
                           "Sitio.", 2, clase="lugar")
    e_off = pd.depositar_contenido(libro3, cfg_off, "L1",
                                   s3["hash"], 3, texto="x")
    check("apagado_creacion_no_activa",
          es_nulo(e_off, "creacion_no_activa"), e_off["datos"])

    # --- despacho por la via unica (M-DEP-3) ---
    res_d, _ = acaja.aplicar_decision_caja(
        libro, cfg, "L1",
        {"accion": "depositar_contenido", "lugar": sitio,
         "texto": "Guardado por la via del despacho."}, 8)
    check("despacho_depositar",
          res_d["actos"][0]["tipo"] == "depositar_contenido", res_d)
    est = libro.estado()
    dep_d = [d for d in est["piedra"]["obras"][sitio]["depositos"]
             if d.get("texto")
             == "Guardado por la via del despacho."][0]
    res_r, _ = acaja.aplicar_decision_caja(
        libro, cfg, "L3",
        {"accion": "recuperar_contenido", "lugar": sitio,
         "deposito": dep_d["hash"]}, 8)
    check("despacho_recuperar_con_servicio",
          res_r["actos"][0]["tipo"] == "recuperar_contenido"
          and res_r["recuperacion_piedra"]["texto"]
          == "Guardado por la via del despacho.", res_r)

    # --- herencia: los depositos viajan y se re-derivan ---
    ids = [a for a in libro.estado()["agentes"]]
    seccion = cont.seccion_caja(libro, ids, "libro-depositos")
    fila = [f for f in seccion["piedra_serializada"]["obras"]
            if f["obra_id"] == sitio][0]
    check("herencia_fila_con_depositos",
          len(fila.get("depositos", [])) == 4
          and fila["depositos"][0]["hash"] == dep1)
    libro4 = nuevo_libro("heredado", cfg)
    cont.asentar_caja_heredada(libro4, {"caja": seccion,
                                        "libro_anterior": "origen"},
                               tick=1, ids_continuadoras=ids)
    est4 = libro4.estado()
    deps4 = est4["piedra"]["obras"][sitio]["depositos"]
    check("herencia_rederivada", len(deps4) == 4
          and deps4[0]["texto"] == texto_eco
          and len(deps4[0]["recuperaciones"]) == 2, deps4[:1])

    # --- cadena y replay ---
    ok_cadena, _ = libro.verificar_cadena()
    check("cadena_integra", ok_cadena)
    h1 = libro.hash_estado()
    ruta = libro.ruta_libro
    libro_re = lm.LibroMayor(ruta, libro.ruta_claves,
                             cfg["semilla_maestra"])
    check("replay_hash_identico", libro_re.hash_estado() == h1)

    n_ok = sum(1 for r in RESULTADOS.values() if r["ok"])
    print(f"\n{n_ok}/{len(RESULTADOS)} checks OK")
    with open(os.path.join(BASE,
                           "autoprueba_depositos_resultado.json"),
              "w", encoding="utf-8") as f:
        json.dump({"ok": n_ok == len(RESULTADOS),
                   "resultados": RESULTADOS}, f, ensure_ascii=False,
                  indent=1)
    return 0 if n_ok == len(RESULTADOS) else 1


if __name__ == "__main__":
    sys.exit(main())
