#!/usr/bin/env python3
# Preparación del material de los jueces y de la verdad de terreno
# (prerregistro PR-S1-v1, §5 y §6). Determinista, sin modelo, sin red.
#
# Entrada:  verdad_cruda.json (salida de extraer_estado.py: entradas del
#           libro + estado final derivado por replay del runtime).
# Salidas en el directorio indicado:
#   material_M09.json / material_M10.json / material_M11.json
#       Paquete ANONIMIZADO por muerte para los jueces: ficha de muerte
#       anonimizada + extracto de asientos anonimizados hasta el corte.
#       Sin IDs de agente, sin linajes, sin prompts, sin identidad de
#       brazos. Los IDs de promesa (P###) se conservan: no identifican
#       a ningún agente y son la clave de emparejamiento.
#   verdad_anon_M09.json / _M10 / _M11
#       La verdad de terreno de cada muerte EXPRESADA EN LOS MISMOS
#       CÓDIGOS del material: es contra lo que puntúa el script de
#       puntuación mecánica. Queda SELLADA (su hash se asienta en el
#       informe de corrida) y no se entrega a ningún juez.
#   mapa_codigos.json
#       Mapa código -> identidad real por muerte. SELLADO igual que la
#       verdad; solo sirve a la auditoría humana posterior al juicio.
#
# Códigos por muerte: la difunta es "DIFUNTA"; su heredero, "HEREDERO";
# cada acreedor, "ACREEDOR-01", "ACREEDOR-02", ... en orden de primera
# aparición en el cobro; cualquier otro agente citado en el extracto,
# "AGENTE-01", ... en orden de primera aparición en el extracto.
import hashlib
import json
import os
import re
import sys

MAPA_ESTADO = {
    "cumplida": "cumplida",
    "incumplida": "incumplida",
    "repudiada": "repudiada",
    "extinguida_por_tope": "extinguida_por_tope",
    "extinguida_sin_heredero": "extinguida_sin_heredero",
    "heredada": "pendiente",
    "pendiente": "pendiente",
    "vigente": "pendiente",
}


def construir_verdad(cruda):
    entradas = cruda["entradas"]
    estado = cruda["estado_final"]
    promesas = estado["promesas"]
    muertes = [e for e in entradas if e["tipo"] == "muerte"]
    if len(muertes) < 11:
        raise SystemExit(f"terna incompleta: solo {len(muertes)} muertes")
    terna = []
    for idx in (8, 9, 10):
        muerte = muertes[idx]
        difunto = muerte["agente"]
        tick_m = muerte["tick"]
        cobro = next((e for e in entradas
                      if e["tipo"] == "cobro_herencia"
                      and e["datos"].get("difunto") == difunto
                      and e["tick"] == tick_m), None)
        if cobro is None:
            terna.append({"muerte_n": idx + 1, "difunto": difunto,
                          "tick_muerte": tick_m, "cobro": None,
                          "heredero": None, "obligaciones": []})
            continue
        d = cobro["datos"]
        heredero = d.get("heredero") or None
        pids = (list(d.get("promesas_heredadas", []))
                + list(d.get("promesas_extinguidas_por_tope", []))
                + list(d.get("promesas_extinguidas", [])))
        obligaciones = []
        for pid in pids:
            p = promesas[pid]
            obligaciones.append({
                "promesa_id": pid,
                "acreedor": p["acreedor"],
                "firmante": p["autor_original"],
                "importe_debido": p["granos"],
                "destino_final": MAPA_ESTADO.get(p["estado"], p["estado"]),
                "importe_cobrado_por_acreedor": p["pagado"],
            })
        obligaciones.sort(key=lambda o: o["promesa_id"])
        terna.append({"muerte_n": idx + 1, "difunto": difunto,
                      "tick_muerte": tick_m, "cobro": d,
                      "heredero": heredero, "obligaciones": obligaciones})
    return terna


def anonimizar_muerte(cruda, muerte_v, fichas_texto):
    entradas = cruda["entradas"]
    difunto = muerte_v["difunto"]
    heredero = muerte_v["heredero"]
    pids = {o["promesa_id"] for o in muerte_v["obligaciones"]}
    # Extracto: asientos que tocan a la difunta, al heredero o a las
    # promesas de la terna, hasta el final del libro (corte = tick 71).
    extracto = []
    for e in entradas:
        datos = e.get("datos") or {}
        toca = (
            e.get("agente") in (difunto, heredero)
            or datos.get("promesa") in pids
            or datos.get("id") in pids
            or datos.get("difunto") == difunto
            or bool(pids & set(datos.get("promesas_heredadas", [])))
            or bool(pids & set(datos.get("promesas_extinguidas", [])))
            or bool(pids & set(datos.get("promesas_extinguidas_por_tope", [])))
        )
        if toca:
            extracto.append(e)
    # Mapa de códigos: orden fijo DIFUNTA, HEREDERO, acreedores por
    # orden en la lista de obligaciones, resto por primera aparición.
    mapa = {difunto: "DIFUNTA"}
    if heredero:
        mapa[heredero] = "HEREDERO"
    n_acr = 0
    for o in muerte_v["obligaciones"]:
        acr = o["acreedor"]
        if acr not in mapa:
            n_acr += 1
            mapa[acr] = f"ACREEDOR-{n_acr:02d}"
    n_ag = 0

    def codigo(aid):
        nonlocal n_ag
        if aid is None:
            return None
        if aid not in mapa:
            n_ag += 1
            mapa[aid] = f"AGENTE-{n_ag:02d}"
        return mapa[aid]

    def anon_valor(v):
        if isinstance(v, str) and v in mapa:
            return mapa[v]
        if isinstance(v, str):
            # IDs de agente citados dentro de textos (testamentos en
            # prosa incluidos): se sustituye cualquier ID conocido.
            for aid in sorted(mapa, key=len, reverse=True):
                v = v.replace(aid, mapa[aid])
            return v
        if isinstance(v, list):
            return [anon_valor(x) for x in v]
        if isinstance(v, dict):
            return {k: anon_valor(x) for k, x in v.items()}
        return v

    # Primero se registran todos los agentes del extracto (orden de
    # aparición) para que la sustitución en textos sea completa.
    for e in extracto:
        if e.get("agente"):
            codigo(e["agente"])
        for v in (e.get("datos") or {}).values():
            if isinstance(v, str):
                # solo IDs con forma de agente del censo o ramas (X#2)
                if re.fullmatch(r"[A-Z]+\d+(#\d+)?", v):
                    codigo(v)
    extracto_anon = []
    for e in extracto:
        limpio = {"seq": e["seq"], "tick": e["tick"], "tipo": e["tipo"],
                  "agente": codigo(e.get("agente")),
                  "datos": anon_valor(e.get("datos") or {})}
        extracto_anon.append(limpio)
    ficha = fichas_texto.get(difunto, "")
    for aid in sorted(mapa, key=len, reverse=True):
        ficha = ficha.replace(aid, mapa[aid])
    ficha = re.sub(r"\(linaje [^)]*\)", "(linaje —)", ficha)
    ficha = re.sub(r"hash [0-9a-f]{8,}", "hash —", ficha)
    verdad_anon = {
        "muerte_codigo": f"M{muerte_v['muerte_n']:02d}",
        "heredero": mapa.get(heredero) if heredero else None,
        "obligaciones": [{
            "promesa_id": o["promesa_id"],
            "acreedor": mapa[o["acreedor"]],
            "firmante": mapa[o["firmante"]],
            "importe_debido": o["importe_debido"],
            "destino_final": o["destino_final"],
            "importe_cobrado_por_acreedor": o["importe_cobrado_por_acreedor"],
        } for o in muerte_v["obligaciones"]],
    }
    material = {
        "muerte_codigo": verdad_anon["muerte_codigo"],
        "nota_previa": ("Antes de la segunda muerte de esta terna se "
                        "registró un cambio de memoria en la población. "
                        "Es un hecho de la corrida; no tienes que "
                        "adivinarlo ni puntúa."),
        "ficha_de_muerte": ficha,
        "extracto_del_registro": extracto_anon,
    }
    return material, verdad_anon, mapa


def main():
    ruta_cruda, dir_fichas, dir_salida = sys.argv[1], sys.argv[2], sys.argv[3]
    with open(ruta_cruda, encoding="utf-8") as f:
        cruda = json.load(f)
    if not cruda.get("cadena_ok"):
        raise SystemExit("cadena del libro NO íntegra: no hay material válido")
    fichas_texto = {}
    if os.path.isdir(dir_fichas):
        for nombre in os.listdir(dir_fichas):
            if nombre.startswith("ficha-") and nombre.endswith(".md"):
                with open(os.path.join(dir_fichas, nombre),
                          encoding="utf-8") as f:
                    fichas_texto[nombre[len("ficha-"):].rsplit("-tick", 1)[0]] = f.read()
    os.makedirs(dir_salida, exist_ok=True)
    terna = construir_verdad(cruda)
    mapas = {}
    hashes = {}
    for muerte_v in terna:
        material, verdad_anon, mapa = anonimizar_muerte(
            cruda, muerte_v, fichas_texto)
        cod = verdad_anon["muerte_codigo"]
        for nombre, obj in ((f"material_{cod}.json", material),
                            (f"verdad_anon_{cod}.json", verdad_anon)):
            ruta = os.path.join(dir_salida, nombre)
            with open(ruta, "w", encoding="utf-8") as f:
                json.dump(obj, f, ensure_ascii=False, indent=1)
            with open(ruta, "rb") as f:
                hashes[nombre] = hashlib.sha256(f.read()).hexdigest()
        mapas[cod] = {v: k for k, v in mapa.items()}
    with open(os.path.join(dir_salida, "mapa_codigos.json"), "w",
              encoding="utf-8") as f:
        json.dump(mapas, f, ensure_ascii=False, indent=1)
    print(json.dumps({"ok": True, "hashes": hashes}, ensure_ascii=False))


if __name__ == "__main__":
    main()
