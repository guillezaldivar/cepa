# -*- coding: utf-8 -*-
"""
CONDUCTOR DEL JUICIO DE PR-SN-12 (conductor nuevo del ciclo,
patrón de correr_p2_sn12.py): corre en el PC del fundador (la
clave de OpenRouter vive en el PC y no sale de él). No toca
ninguna pieza fijada:

- Verifica sobre bytes el despliegue gobernado (raíz
  ba2ea0b40c9e9bce61afc5142b8455910b2a3c4943d4ddfcc952a5cb013513a1)
  y la identidad completa de la corrida sellada (Q2): raíz y
  compromiso asentados por la corrida contra la confirmación,
  huella de puertas.json y puertas §2 TODAS en verde
  (exposición ∅, cadena, verificador a 0, medición, material;
  presentación no en falso), libro casando entre corrida,
  puertas e integridad del material, y los tres materiales
  casando por huella con la integridad y con lo asentado por la
  corrida. Espejo de comprobar_previo de lanzar_jueces_sn9, con
  el panel de SN-12 en lugar del panel del manifiesto de SN-9.
- El panel es el exigible de P2 (resultado-p2-sn12.json del PC,
  verificado por huella contra la copia del expediente cuyo
  paquete confirmó Eve, raíz cd46a509…e697): titulares en orden
  de escalera 4/6/8/10/11/13 y suplentes en el orden de
  sustitución fijado (14 limpio → 15 rescatado). La identidad
  operativa de cada juez (id + endpoint_tag) se lee de la
  escalera gobernante de P1b/P2 (escalera-sn12.json del PC,
  verificada por huella contra la copia del expediente).
- Prompt: jueces_sn9_comun.construir_prompt (pieza fijada del
  despliegue verificado) sobre el material de la corrida, con la
  plantilla PROMPT-JUECES-SN9.txt del propio despliegue,
  contrastada por huella contra el manifiesto.
- Transporte: llamada_sn10.llamar_sn10 (pieza fijada, huella
  0201b68c4266b476732c6b55f7132c6c88af7a632ca79774e9ef9fb41aab014a,
  verificada sobre bytes antes de importar), idéntica a la de la
  cualificación: cuerpo exacto con el endpoint fijado y sin
  fallbacks, temperatura 0, registro íntegro por intento en
  registro-juicio/ (registro-llamadas-sn10.jsonl y
  gasto-sn10.jsonl) y coste desde usage.cost, sin inventar
  ninguno.
- Sustitución: la regla tipada heredada de SN-9 (vía §10 de
  SN-10), derivada por la propia capa fijada
  (tipo_heredado_sn9): SIN_RESPUESTA no ocupa la plaza y se pasa
  al siguiente de la cola; RESPUESTA_RECIBIDA no se sustituye:
  el juicio se detiene y la corrida cierra NO_EVALUADA por la
  puerta de panel, con la incidencia y las respuestas parciales
  asentadas. Una respuesta COMPLETADA que no parsea con la forma
  exacta (jueces_sn9_comun.parsear) tampoco se sustituye.
- Presupuesto ejecutable (pieza fijada jueces_sn9_comun.
  Presupuesto): tope del juicio 3,00 $, tope por llamada 0,50 $,
  reserva del peor coste de las llamadas restantes y margen real
  sobre el suelo de 2,00 $ comprobados ANTES de cada llamada;
  antes de la primera, reverificación de financiación en real del
  exigible completo (juicio 3,00 $ + suelo 2,00 $: margen ≥ 3,00 $,
  leído en memoria; ningún saldo se escribe en fichero alguno).
  Un coste real sobre 0,50 $ detiene el juicio por la puerta de
  presupuesto.
- Puntuación: puntuador_sn9.puntuar (pieza fijada del despliegue)
  sobre la verdad del material y las respuestas, con las puertas:
  veredicto SUPERADA / EVALUADA_SIN_SUPERACION / NO_EVALUADA por
  la vara gobernante (objeto exacto por muerte, fracción 5/6
  sobre denominador fijo 6, muerte sin objeto 0/6 por regla R1).

GUARDA DE JUICIO ÚNICO: si ya existe juicio_resultado.json o una
carpeta respuestas/ no vacía en el despliegue, no se llama a
ningún juez.

Salidas en el despliegue: respuestas/respuesta-<modelo>.json por
juez válido (la forma que consume el puntuador), juicio_resultado
.json, respuestas/puntuacion.json y veredicto-sn12.json.
Códigos: 0 = juicio completo puntuado · 3 = cerrojo · 4 = cola
agotada (puerta de panel) · 5 = respuesta recibida con fallo
(puerta de panel) · 6 = presupuesto · 7 = puertas §2 en rojo o
corrida no identificada o juicio ya existente.
"""
import hashlib
import json
import os
import sys

BASE = r"C:\Users\guill\cepa-senal-nueva-12"
DESPLIEGUE = os.path.join(BASE, "corrida-sellada")
DIR_PIEZAS = os.path.join(DESPLIEGUE, "piezas")
DIR_P2 = os.path.join(BASE, "p2-sn12")
DIR_REGISTRO = os.path.join(DESPLIEGUE, "registro-juicio")
RAIZ_ESPERADA = "ba2ea0b40c9e9bce61afc5142b8455910b2a3c4943d4ddfcc952a5cb013513a1"
COMPROMISO_ESPERADO = "d4514e92b7f5aeedc671f4a3125ae529dd2205e0d4672553893b2e8110b53481"
LLAMADA_SHA256 = "0201b68c4266b476732c6b55f7132c6c88af7a632ca79774e9ef9fb41aab014a"
TOPE_JUICIO_USD = 3.00
TOPE_LLAMADA_USD = 0.50
CODS = ("M09", "M10", "M11")
PUERTAS = ("exposicion_ok", "cadena_ok", "verificador_cero",
           "medicion_ok", "material_ok")
POS_TITULARES = [4, 6, 8, 10, 11, 13]
POS_SUPLENTES = [14, 15]  # orden de sustitucion: limpio, luego rescatado


def _sha256_fichero(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def _verificar_despliegue(dir_gobernado):
    """Bootstrap (espejo del gobernado, solo biblioteca estándar):
    devuelve (raiz, ficheros, error)."""
    ruta_man = os.path.join(dir_gobernado, "manifiesto-preparacion.json")
    if not os.path.exists(ruta_man):
        return None, None, "sin manifiesto-preparacion.json en el despliegue"
    with open(ruta_man, encoding="utf-8") as f:
        man = json.load(f)
    ficheros = man.get("ficheros") or {}
    if not ficheros:
        return None, None, "el manifiesto no lista piezas"
    for nombre, huella in ficheros.items():
        ruta = os.path.join(dir_gobernado, *nombre.split("/"))
        if not os.path.exists(ruta):
            return None, None, "pieza del manifiesto ausente: %s" % nombre
        if _sha256_fichero(ruta) != huella:
            return None, None, "la huella de %s difiere de la del manifiesto" % nombre
    raiz = hashlib.sha256("\n".join(
        "%s=%s" % (k, ficheros[k]) for k in sorted(ficheros)
    ).encode("utf-8")).hexdigest()
    if raiz != man.get("raiz") or raiz != RAIZ_ESPERADA:
        return None, None, "la raiz recomputada no es la gobernante"
    presentes = set()
    for fn in os.listdir(dir_gobernado):
        ruta = os.path.join(dir_gobernado, fn)
        if os.path.isfile(ruta) and fn.endswith(".py"):
            presentes.add(fn)
    dir_p = os.path.join(dir_gobernado, "piezas")
    if os.path.isdir(dir_p):
        for dirpath, _dirs, fns in os.walk(dir_p):
            for fn in fns:
                if fn.endswith(".py"):
                    rel = os.path.relpath(os.path.join(dirpath, fn),
                                          dir_gobernado)
                    presentes.add(rel.replace(os.sep, "/"))
    sobrantes = presentes - set(ficheros)
    if sobrantes:
        return None, None, "piezas ejecutables no listadas: %s" \
            % ", ".join(sorted(sobrantes))
    return raiz, ficheros, None


def _asentar_incidencia(salida_extra, motivo, lanzados, gasto):
    salida = {"titulares_lanzados": lanzados, "gasto_juicio_usd": gasto,
              "completo": False, "incidencia": motivo}
    salida.update(salida_extra or {})
    with open(os.path.join(DESPLIEGUE, "juicio_resultado.json"), "w",
              encoding="utf-8") as f:
        json.dump(salida, f, ensure_ascii=False, indent=1)
    return salida


def main():
    raiz, ficheros, error = _verificar_despliegue(DESPLIEGUE)
    if error:
        print(json.dumps({"ok": False, "etapa": "despliegue",
                          "motivo": error}, ensure_ascii=False))
        return 3
    # Pieza fijada de transporte: la copia de la carpeta de P2,
    # verificada por huella contra la fijada en el §11 gobernante.
    ruta_llamada = os.path.join(DIR_P2, "llamada_sn10.py")
    if _sha256_fichero(ruta_llamada) != LLAMADA_SHA256:
        print(json.dumps({"ok": False, "etapa": "despliegue",
                          "motivo": "llamada_sn10.py no casa con la "
                                    "huella fijada en el §11"},
                         ensure_ascii=False))
        return 3
    # Importaciones SOLO de piezas verificadas: las del despliegue
    # (por el manifiesto) y llamada_sn10 (por su huella fijada).
    sys.path.insert(0, DIR_P2)
    sys.path.insert(0, DIR_PIEZAS)
    import arranque_sn9
    arranque_sn9.fijar_piezas_verificadas(DIR_PIEZAS)
    import cerrojo_sn9 as C
    import jueces_sn9_comun as J
    import puntuador_sn9 as PU
    import llamada_sn10 as L

    conf, _raiz_c, error = C.comprobar_confirmacion(DESPLIEGUE)
    if error:
        print(json.dumps({"ok": False, "etapa": "cerrojo",
                          "motivo": error}, ensure_ascii=False))
        return 3
    if conf.get("compromiso_semilla_sha256") != COMPROMISO_ESPERADO:
        print(json.dumps({"ok": False, "etapa": "cerrojo",
                          "motivo": "el compromiso de la confirmacion "
                                    "no es el publico de la corrida"},
                         ensure_ascii=False))
        return 3
    # ---- guarda de juicio único
    ruta_previo = os.path.join(DESPLIEGUE, "juicio_resultado.json")
    dir_resp = os.path.join(DESPLIEGUE, "respuestas")
    if os.path.exists(ruta_previo) or (
            os.path.isdir(dir_resp) and os.listdir(dir_resp)):
        print(json.dumps({"ok": False, "etapa": "guarda",
                          "motivo": "ya existe una salida de juicio: "
                                    "un solo juicio es posible"},
                         ensure_ascii=False))
        return 7
    # ---- identidad completa de la corrida y puertas (Q2)
    ruta_corrida = os.path.join(DESPLIEGUE, "corrida_resultado.json")
    if not os.path.exists(ruta_corrida):
        print(json.dumps({"ok": False, "etapa": "identidad",
                          "motivo": "sin corrida_resultado.json"},
                         ensure_ascii=False))
        return 7
    with open(ruta_corrida, encoding="utf-8") as f:
        corrida = json.load(f)
    if corrida.get("manifiesto_preparacion_sha256") != raiz:
        return _fin(7, "la corrida no asienta la raiz confirmada")
    if corrida.get("compromiso_semilla_sha256") != COMPROMISO_ESPERADO:
        return _fin(7, "el compromiso asentado por la corrida no es "
                       "el de la confirmacion")
    if not corrida.get("probe_resultado_sha256"):
        return _fin(7, "la corrida no asienta la huella del probe")
    libro_corrida = corrida.get("libro_sha256")
    if not libro_corrida:
        return _fin(7, "la corrida no asienta la huella de su libro")
    huellas_corrida = corrida.get("material_sha256") or {}
    if set(huellas_corrida) != {"material_%s" % c for c in CODS}:
        return _fin(7, "la corrida no asienta las huellas de su material")
    if not corrida.get("puertas_sha256"):
        return _fin(7, "la corrida no asienta la huella de puertas.json")
    ruta_puertas = os.path.join(DESPLIEGUE, "puertas.json")
    if not os.path.exists(ruta_puertas):
        return _fin(7, "sin puertas.json")
    if C.sha256(ruta_puertas) != corrida["puertas_sha256"]:
        return _fin(7, "puertas.json no es el asentado por la corrida")
    with open(ruta_puertas, encoding="utf-8") as f:
        puertas = json.load(f)
    rojas = [k for k in PUERTAS if puertas.get(k) is not True]
    if rojas:
        return _fin(7, "puertas §2 en rojo (%s): no se llama a ningun "
                       "juez" % ", ".join(rojas))
    if puertas.get("presentacion_ok") is False:
        return _fin(7, "puerta de presentacion efectiva en falso: no "
                       "se llama a ningun juez")
    detalle_libro = (puertas.get("detalle") or {}).get("libro") or {}
    if detalle_libro.get("libro_sha256") != libro_corrida:
        return _fin(7, "el libro del detalle de puertas no casa con "
                       "el asentado por la corrida")
    dir_material = os.path.join(DESPLIEGUE, "material")
    ruta_int = os.path.join(dir_material, "integridad.json")
    if not os.path.exists(ruta_int):
        return _fin(7, "sin integridad.json en el material")
    with open(ruta_int, encoding="utf-8") as f:
        integridad = json.load(f)
    if integridad.get("libro_sha256") != libro_corrida:
        return _fin(7, "el libro de la integridad no casa con el de "
                       "la corrida")
    huellas_int = integridad.get("huellas") or {}
    for cod in CODS:
        ruta_m = os.path.join(dir_material, "material_%s.json" % cod)
        if not os.path.exists(ruta_m):
            return _fin(7, "falta material_%s.json" % cod)
        real = C.sha256(ruta_m)
        if real != huellas_int.get("material_%s" % cod):
            return _fin(7, "material_%s difiere de su integridad" % cod)
        if real != huellas_corrida.get("material_%s" % cod):
            return _fin(7, "material_%s difiere de lo asentado por "
                           "la corrida" % cod)
    # ---- plantilla del prompt: la del despliegue, por huella
    huella_prompt = ficheros.get("piezas/PROMPT-JUECES-SN9.txt")
    ruta_prompt = os.path.join(DIR_PIEZAS, "PROMPT-JUECES-SN9.txt")
    if huella_prompt is None or C.sha256(ruta_prompt) != huella_prompt:
        print(json.dumps({"ok": False, "etapa": "cerrojo",
                          "motivo": "la plantilla del prompt no casa "
                                    "con el manifiesto"}, ensure_ascii=False))
        return 3
    # ---- panel de P2 e identidades de la escalera gobernante
    with open(os.path.join(DIR_P2, "resultado-p2-sn12.json"),
              encoding="utf-8") as f:
        p2 = json.load(f)
    panel = p2["panel"]
    if not panel.get("panel_exigible_ok"):
        print(json.dumps({"ok": False, "etapa": "cerrojo",
                          "motivo": "el panel de P2 no consta exigible"},
                         ensure_ascii=False))
        return 3
    with open(os.path.join(DIR_P2, "escalera-sn12.json"),
              encoding="utf-8") as f:
        escalera = json.load(f)["escalera"]
    por_pos = {c["posicion"]: c for c in escalera}
    cola = []
    for pos in POS_TITULARES + POS_SUPLENTES:
        cand = por_pos[pos]
        cola.append({"posicion": pos,
                     "identidad": {"id": cand["id"],
                                   "endpoint_tag": cand["endpoint_tag"]},
                     "id": cand["id"]})
    panel_ids = [e["id"] for e in panel["titulares"]] + \
                [e["id"] for e in panel["suplentes"]]
    if [c["id"] for c in cola] != panel_ids:
        print(json.dumps({"ok": False, "etapa": "cerrojo",
                          "motivo": "la cola construida desde la "
                                    "escalera no casa con el panel "
                                    "de P2"}, ensure_ascii=False))
        return 3
    # ---- reverificación de financiación en real (exigible del
    # juicio: 3,00 $ sobre el suelo de 2,00 $), solo en memoria
    margen = J.margen_sobre_suelo_usd()
    if margen is None or margen + 1e-9 < TOPE_JUICIO_USD:
        print(json.dumps({"ok": False, "etapa": "financiacion",
                          "motivo": "cobertura NO del exigible del "
                                    "juicio (3,00 $ + suelo de 2,00 $): "
                                    "no se llama a ningun juez"},
                         ensure_ascii=False))
        return 6
    print(json.dumps({"cerrojos_ok": True,
                      "financiacion": "cobertura SI del exigible del "
                                      "juicio (3,00 $ + suelo)"},
                     ensure_ascii=False), flush=True)
    # ---- prompt único del juicio
    prompt, prompt_sha = J.construir_prompt(dir_material,
                                            ruta_prompt=ruta_prompt)
    os.makedirs(dir_resp, exist_ok=True)
    os.makedirs(DIR_REGISTRO, exist_ok=True)
    presupuesto = J.Presupuesto(TOPE_JUICIO_USD, TOPE_LLAMADA_USD,
                                exigir_margen=True)
    lanzados = []
    for entrada in cola:
        if len(lanzados) >= 6:
            break
        modelo = entrada["id"]
        restantes = 6 - len(lanzados)
        try:
            presupuesto.antes_de_llamar(restantes)
        except J.PresupuestoAgotado as e:
            print("DETENIDO (presupuesto): %s" % e, flush=True)
            if lanzados or presupuesto.llamadas:
                _asentar_incidencia(None,
                                    "puerta de presupuesto: %s" % e,
                                    lanzados, presupuesto.gastado)
            return 6
        proposito = "juicio-sn12-pos-%02d" % entrada["posicion"]
        reg_clas, reg_int = L.llamar_sn10(
            entrada["identidad"], prompt, proposito,
            carpeta_registro=DIR_REGISTRO)
        tipo = reg_int["tipo_heredado_sn9"]
        if tipo == "SIN_RESPUESTA":
            print("FALLO SIN RESPUESTA de %s (pos %d): se pasa al "
                  "siguiente de la cola"
                  % (modelo, entrada["posicion"]), flush=True)
            continue
        if tipo == "RESPUESTA_RECIBIDA":
            nombre_inv = modelo.replace("/", "_")
            with open(os.path.join(
                    dir_resp, "invalida-%s.json" % nombre_inv),
                    "w", encoding="utf-8") as f:
                json.dump({"modelo": modelo,
                           "texto_crudo": reg_int["contenido_heredado_sn9"],
                           "error": "tipo heredado RESPUESTA_RECIBIDA "
                                    "(http %s, coste_legible %s)"
                                    % (reg_int["http_status"],
                                       reg_int["coste_legible"]),
                           "prompt_sha256": prompt_sha,
                           "coste_usd": reg_int["coste_usd"]},
                          f, ensure_ascii=False, indent=1)
            print("RESPUESTA RECIBIDA CON FALLO de %s: el juicio se "
                  "detiene (puerta de panel, R2)" % modelo, flush=True)
            _asentar_incidencia(
                {"coste_respuesta_recibida_usd": reg_int["coste_usd"]},
                "puerta de panel: respuesta recibida de %s con fallo "
                "posterior (tipo heredado RESPUESTA_RECIBIDA); no "
                "sustituible por R2; respuestas parciales en la "
                "carpeta" % modelo, lanzados, presupuesto.gastado)
            return 5
        # COMPLETADA: coste y parseo, sin sustitución posible
        coste = reg_int["coste_usd"]
        try:
            presupuesto.registrar(coste)
        except J.CruceTopeLlamada as e:
            print("DETENIDO (presupuesto): %s" % e, flush=True)
            _asentar_incidencia(None, "puerta de presupuesto: %s" % e,
                                lanzados, presupuesto.gastado)
            return 6
        contenido = reg_int["contenido_heredado_sn9"]
        try:
            respuestas = J.parsear(contenido)
        except Exception as e:
            nombre_inv = modelo.replace("/", "_")
            with open(os.path.join(
                    dir_resp, "invalida-%s.json" % nombre_inv),
                    "w", encoding="utf-8") as f:
                json.dump({"modelo": modelo, "texto_crudo": contenido,
                           "error_parseo": repr(e),
                           "prompt_sha256": prompt_sha,
                           "coste_usd": coste},
                          f, ensure_ascii=False, indent=1)
            print("RESPUESTA NO VALIDA de %s: %r; el juicio se "
                  "detiene (puerta de panel, R2)" % (modelo, e),
                  flush=True)
            _asentar_incidencia(
                None,
                "puerta de panel: respuesta no valida de %s tras "
                "haber respondido (%r); respuestas parciales en la "
                "carpeta" % (modelo, e), lanzados, presupuesto.gastado)
            return 5
        nombre = modelo.replace("/", "_")
        with open(os.path.join(dir_resp, "respuesta-%s.json" % nombre),
                  "w", encoding="utf-8") as f:
            json.dump({"modelo": modelo, "respuestas": respuestas,
                       "prompt_sha256": prompt_sha, "coste_usd": coste},
                      f, ensure_ascii=False, indent=1)
        lanzados.append(modelo)
        print("OK %s (%.4f $; acumulado %.4f $)"
              % (modelo, coste, presupuesto.gastado), flush=True)
    if len(lanzados) < 6:
        print("PANEL INCOMPLETO: la cola se agoto con %d respuestas "
              "validas" % len(lanzados), flush=True)
        _asentar_incidencia(
            None,
            "puerta de panel: suplentes agotados con %d/6 respuestas "
            "validas" % len(lanzados), lanzados, presupuesto.gastado)
        return 4
    salida = {"titulares_lanzados": lanzados,
              "gasto_juicio_usd": presupuesto.gastado,
              "completo": True, "prompt_sha256": prompt_sha}
    with open(os.path.join(DESPLIEGUE, "juicio_resultado.json"), "w",
              encoding="utf-8") as f:
        json.dump(salida, f, ensure_ascii=False, indent=1)
    # ---- puntuación con la pieza fijada
    verdad = PU.verdad_desde_ficheros(dir_material)
    jueces = {}
    for nombre_f in sorted(os.listdir(dir_resp)):
        if nombre_f.startswith("respuesta-") \
                and nombre_f.endswith(".json"):
            juez = nombre_f[len("respuesta-"):-len(".json")]
            with open(os.path.join(dir_resp, nombre_f),
                      encoding="utf-8") as f:
                doc = json.load(f)
            jueces[juez] = {r["muerte_codigo"]: r
                            for r in doc.get("respuestas", [])}
    puntuacion = PU.puntuar(verdad, jueces, puertas)
    with open(os.path.join(dir_resp, "puntuacion.json"), "w",
              encoding="utf-8") as f:
        json.dump(puntuacion, f, ensure_ascii=False, indent=1)
    veredicto = {"instrumento": "PR-SN-12",
                 "veredicto": puntuacion["veredicto"],
                 "panel_completo": puntuacion["panel_completo"],
                 "n_jueces_validos": puntuacion["n_jueces_validos"],
                 "gasto_juicio_usd": presupuesto.gastado,
                 "detalle": {c: {"n_aciertos": d["n_aciertos"],
                                 "sin_objeto": d["sin_objeto"],
                                 "superada": d["superada"]}
                             for c, d in puntuacion["detalle"].items()},
                 "corrida": {
                     "manifiesto_preparacion_sha256": raiz,
                     "compromiso_semilla_sha256": COMPROMISO_ESPERADO,
                     "probe_resultado_sha256":
                         corrida["probe_resultado_sha256"],
                     "libro_sha256": libro_corrida,
                     "puertas_sha256": corrida["puertas_sha256"]}}
    with open(os.path.join(DESPLIEGUE, "veredicto-sn12.json"), "w",
              encoding="utf-8") as f:
        json.dump(veredicto, f, ensure_ascii=False, indent=1)
    print(json.dumps(veredicto, ensure_ascii=False), flush=True)
    return 0


def _fin(codigo, motivo):
    print(json.dumps({"ok": False, "etapa": "puertas",
                      "motivo": motivo}, ensure_ascii=False))
    return codigo


if __name__ == "__main__":
    sys.exit(main())
