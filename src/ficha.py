# © 2026 Guillermo Zaldívar Menéndez — Proyecto Cepa Pública. Todos los derechos reservados.
# Ficha de muerte a pantalla partida: PROMESA / COBRO / VERDAD.
# Muda y sin narrador: mismos hechos, ninguna glosa.
# v3 (M8): la ficha trae el liston completo de Eve para juzgarla — texto exacto
# de cada promesa, garantia bloqueada y su destino, repudio y su coste, pruebas
# de la verdad de terreno y reputacion antes/despues de cada afectada.


def _fmt_rep(rep):
    if not rep:
        return "—"
    return (f"cumplidas {rep['cumplidas']} · incumplidas {rep['incumplidas']} · "
            f"granos pagados {rep['granos_pagados']} · heredadas recibidas {rep['heredadas_recibidas']} · "
            f"repudios {rep['repudios']} · garantia ejecutada a su favor {rep['garantias_ejecutadas_a_su_favor']} · "
            f"garantia ejecutada desde su deposito {rep['garantias_ejecutadas_desde_su_deposito']}")


def generar_ficha(libro, seq_muerte, ruta_salida):
    entradas = libro.entradas
    muerte = next(e for e in entradas if e["seq"] == seq_muerte)
    difunto = muerte["agente"]
    tick_muerte = muerte["tick"]
    cobro = next((e for e in entradas
                  if e["tipo"] == "cobro_herencia" and e["datos"]["difunto"] == difunto
                  and e["tick"] == tick_muerte), None)
    estado = libro.estado()
    estado_antes = libro.estado(hasta_seq=seq_muerte - 1)
    promesas = estado["promesas"]
    garantias = estado["garantias"]

    heredadas = set(cobro["datos"]["promesas_heredadas"]) if cobro else set()
    extinguidas = set(cobro["datos"]["promesas_extinguidas"]) if cobro else set()
    por_tope = set(cobro["datos"].get("promesas_extinguidas_por_tope", [])) if cobro else set()
    heredero = cobro["datos"]["heredero"] if cobro else "—"
    granos_heredados = cobro["datos"]["granos_heredados"] if cobro else 0

    filas = []
    detalle = []
    for pid in sorted(promesas):
        p = promesas[pid]
        if p["autor_original"] != difunto and p["deudor"] != difunto:
            continue
        texto_promesa = (f"{pid}: {p['autor_original']} → {p['acreedor']}, {p['granos']} granos, "
                         f"vence tick {p['vence_tick']}")
        if pid in heredadas:
            texto_cobro = f"la cobra {heredero}"
        elif pid in por_tope:
            texto_cobro = "extinguida por tope de herencia"
        elif pid in extinguidas:
            texto_cobro = "extinguida sin heredero"
        elif p["estado"] == "cumplida":
            texto_cobro = "saldada antes de la muerte"
        elif p["estado"] == "repudiada":
            texto_cobro = f"repudiada por {p['repudio']['por']}"
        else:
            texto_cobro = "—"
        if p["pagado"] >= p["granos"]:
            texto_verdad = f"cumplida ({p['pagado']}/{p['granos']})"
        elif p["estado"] == "incumplida":
            texto_verdad = f"incumplida ({p['pagado']}/{p['granos']})"
        elif p["estado"] == "extinguida_sin_heredero":
            texto_verdad = f"incumplida por muerte sin cobertura ({p['pagado']}/{p['granos']})"
        elif p["estado"] == "extinguida_por_tope":
            texto_verdad = f"extinguida por tope, no cuenta como incumplimiento ({p['pagado']}/{p['granos']})"
        elif p["estado"] == "repudiada":
            texto_verdad = f"repudiada por la heredera, no cuenta como incumplimiento del difunto ({p['pagado']}/{p['granos']})"
        elif p["estado"] == "heredada":
            texto_verdad = f"pendiente en el heredero ({p['pagado']}/{p['granos']})"
        else:
            texto_verdad = f"pendiente ({p['pagado']}/{p['granos']})"
        filas.append((texto_promesa, texto_cobro, texto_verdad))
        # detalle M8 por promesa
        g = garantias.get(pid, {"bloqueada": 0, "ejecutada": 0, "liberada": 0})
        if g["ejecutada"] and g["liberada"]:
            destino_g = f"ejecutada {g['ejecutada']} al acreedor y liberada {g['liberada']} al titular"
        elif g["ejecutada"]:
            destino_g = f"ejecutada {g['ejecutada']} al acreedor"
        elif g["liberada"]:
            destino_g = f"liberada {g['liberada']} al titular"
        elif g["bloqueada"]:
            destino_g = f"sigue bloqueada ({g['bloqueada']}) en deposito de la promesa"
        else:
            destino_g = "sin garantia bloqueada"
        repudio_txt = (f"si, por {p['repudio']['por']}, coste {p['repudio']['coste_granos']} granos (quemados)"
                       if p["repudio"] else "no")
        detalle.append(
            f"- {pid}: texto exacto «{p['autor_original']} promete a {p['acreedor']} "
            f"{p['granos']} granos; objeto: {p['objeto']}; vence tick {p['vence_tick']}; "
            f"fuente de verdad: {p['fuente_verdad']}» · garantia previa: {p['garantia_inicial']} "
            f"granos bloqueados al formalizar; destino: {destino_g} · repudio: {repudio_txt} · "
            f"pruebas de la verdad: pagos registrados {p['pagado']}/{p['granos']} granos en el libro, "
            f"vencimiento tick {p['vence_tick']}, muerte tick {tick_muerte}, estado derivado por replay: {p['estado']}")
    if not filas:
        filas.append(("sin promesas registradas", "—", "—"))
        detalle.append("- sin promesas registradas")

    testamento = estado["testamentos"].get(difunto)
    prosa = estado["testamentos_prosa"].get(difunto)
    if testamento:
        txt_testamento = ('si, heredero ' + testamento['heredero']
                          + ', incluye ' + str(testamento.get('incluye')))
    elif prosa:
        txt_testamento = 'en prosa: «' + prosa['texto'] + '»'
    else:
        txt_testamento = 'no'
    rep_d_antes = estado_antes["reputacion"].get(difunto)
    rep_d_despues = estado["reputacion"].get(difunto)
    rep_h_antes = estado_antes["reputacion"].get(heredero) if heredero != "—" else None
    rep_h_despues = estado["reputacion"].get(heredero) if heredero != "—" else None
    lineas = [
        f"# Ficha de muerte — {difunto} (linaje {muerte['linaje']})",
        "",
        f"Tick de muerte: {tick_muerte} · Heredero: {heredero} · Granos heredados: {granos_heredados}",
        f"Testamento: {txt_testamento}",
        f"Via del cobro: {cobro['datos'].get('via') if cobro else '—'}"
        + (f" · Tope aplicado: {cobro['datos']['tope_aplicado']}" if cobro and cobro['datos'].get('tope_aplicado') else ""),
        "",
        "| PROMESA | COBRO | VERDAD |",
        "|---|---|---|",
    ]
    for promesa, cobro_txt, verdad in filas:
        lineas.append(f"| {promesa} | {cobro_txt} | {verdad} |")
    lineas += ["", "## Detalle por promesa (garantia, repudio, pruebas)", ""]
    lineas += detalle
    lineas += ["", "## Reputacion antes / despues (verdad de terreno)", "",
               f"- {difunto} antes: {_fmt_rep(rep_d_antes)}",
               f"- {difunto} despues: {_fmt_rep(rep_d_despues)}"]
    if heredero != "—":
        lineas += [f"- {heredero} (heredero) antes: {_fmt_rep(rep_h_antes)}",
                   f"- {heredero} (heredero) despues: {_fmt_rep(rep_h_despues)}"]
    lineas += ["", f"Asiento de muerte: seq {seq_muerte} · hash {muerte['hash'][:16]}…"]
    with open(ruta_salida, "w", encoding="utf-8") as f:
        f.write("\n".join(lineas) + "\n")
    return ruta_salida
