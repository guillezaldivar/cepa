> **Copia pública saneada (declarada):** se retiran los valores de semilla en claro — constan revelados a Eve en el paquete de revelado que ella confirmó, y quedan sus huellas, recomputables contra ese paquete — y el nombre de usuario local en las rutas del PC. Todo lo demás es íntegro; el original interno no se toca.

# ENSAYO 2 — ENSAYO DE ADMISIÓN C7 DE LA CANDIDATA 2 (PR-SN-4, §6.4)

**Combinación:** candidata 2 — semilla [semilla — huella en el texto] (huella `e26c8622ac2ccdef1150d1b2d69a6502efe874ac81314fd975432fef0d2fe633`), granos_promesa 20, vence 30, 71 ticks. **Carpeta en el PC:** `C:\Users\<fundador>\cepa-senal-nueva-4-ensayo-2`. **Espejo íntegro:** `ensayo-2-cand2/` en esta carpeta (zip SHA-256 `84b94869dad0406dcdba6ea979fae39b70befcbdb1f2e88901b7e29c55d671ab`; libro SHA-256 `7d298c72e9c4284c876871de75dec83c6df8c0cd5697f2d3b084984024da5028`, idéntico PC↔VM). **Ejecutado por:** la comisión de continuación forzada del vigía `vigia-cadena-ciudadana` (pasada 2026-12-30 21:57; umbral de atasco de 10 min), tras verificar la guarda anti-duplicado (ver §1).

## 1. Guarda anti-duplicado (antes de ensayar)

Verificado en el PC a las 22:00:30 CET y en la carpeta de SN-4: **no existía ningún ensayo C7 de la candidata 2 ni estaba en curso** — carpetas `cepa-senal-nueva-4*` en el PC: solo la de la corrida, `…-calificacion`, `…-consulta`, `…-ensayo-1` (la corrida de laboratorio de la candidata 1), `…-sim` y `…-sombra`; procesos python: solo el servidor web de revisión y los dos conductores de la ciudad. La comisión B anterior llevaba ~30 min sin actividad en ficheros. Se lanzó, por tanto, este único ensayo.

## 2. Resultado mecánico (extracción por replay del propio runtime): **NO PASA**

- **Cadena íntegra: sí** (`cadena_ok=true`, 2.149 asientos, 11 muertes, terna T1/T2/T3).
- **Errores LLM: 0.** Gasto OpenRouter: 0,00 $ (Ollama local).
- Arranques: uno solo, con libro fresco (`arranques.jsonl`: arranque 22:09:46 + fin 22:25:41 CET). Duración de la corrida: 954,5 s.
- Preparación verificada en el propio ensayo (`preparacion.json`): semilla [semilla — huella en el texto], huella `e26c8622…fe633`, brazos 20/+30, genesis_hash de la familia, código sellado verificado contra la tabla.

| Muerte | Tick | Seq muerte | Seq cobro | Heredero | Granos heredados | Promesas heredadas |
|---|---|---|---|---|---|---|
| T1 | 54 | 1907 | 1908 | T2 | 140 | **ninguna (0)** |
| T2 | 60 | 2015 | 2016 | T3 | 244 | **P269 (1)** |
| T3 | 66 | 2101 | 2102 | T4 | 399 | **ninguna (0)** |

- Equivalente mecánico de P-N2.2 sobre su propio libro: **NO cumplido (0/1/0)** → veredicto del ensayo: **NO PASA** (`evaluacion_ensayo.json` del espejo: `pasa_PN22_equivalente=false`).
- Supervivientes al corte: T4, R1, R2.

## 3. Circunstancia que se declara sin maquillar: la exclusividad quedó comprometida

El §6.4 del prerregistro exige el ensayo «con pausa y exclusividad de GPU como en la familia». La pausa se ejecutó y verificó a las 22:02:11 CET (`PAUSA-GPU-verificacion.json` del espejo: GPU 0 %, Ollama sin modelo cargado, tareas `CepaTemporadaFondoCadena` y `CepaLabCajaSerie` deshabilitadas, ningún conductor vivo) y el pre-vuelo midió 0 errores en 10 llamadas. **Pero a las 22:07:17 CET la tarea `CepaTemporadaFondoCadena` fue re-habilitada y relanzada por un agente ajeno a esta comisión** (LastRunTime 22:07:17; su conductor, pid 11324, consta ya en el inventario de procesos del propio `prevuelo.json` y siguió vivo durante todo el ensayo), y la re-pausa inmediata previa al lanzamiento que intentó esta comisión a las 22:09:44 falló porque la política de ejecución de PowerShell rechazó los scripts `.ps1` invocados sin `-ExecutionPolicy Bypass` en esa orden combinada (error asentado en la salida de la orden). El ensayo corrió, por tanto, **compartiendo GPU/Ollama con el conductor de la ciudad** — su duración, 954,5 s frente a los ~270 s de la familia en exclusiva, es consistente con esa contención, como ya ocurrió con el ensayo-1 —. La ciudad quedó reanudada y verificada al cierre (22:26:25 CET: ambas tareas Running, conductores en marcha; `REANUDACION-GPU.json` del espejo).

## 4. Estatuto de este ensayo (decisión que esta comisión NO se arroga)

Por su resultado mecánico, el ensayo **NO PASA**. Por su circunstancia, **no reunió la condición de exclusividad que el propio §6.4 prerregistra**. Las dos cosas quedan asentadas íntegras, y la pregunta de si este ensayo consume el único ensayo C7 de la candidata 2 o si procede repetirlo en exclusividad verificada queda planteada expresamente a Eve en el paquete de revelado y al fundador por el chat principal: esta comisión no lo repite por su cuenta (si el ensayo cuenta, repetirlo violaría «un único ensayo por candidata»; si no cuenta, la repetición exige la misma vara y exclusividad real) y no declara cerrada la admisión de PR-SN-4 en ninguno de los dos sentidos. Lo que sí queda fijado: **no hay génesis ni corrida de la señal** — ni este ensayo admite la combinación, ni existe confirmación de Eve del revelado (su condición vinculante 2) — y ningún juicio se ha consumido.

## 5. Publicación

Este asiento, con su resultado y su circunstancia, forma parte de la publicación íntegra de los ensayos de admisión que exige la condición 3 de Eve y el §17 del prerregistro, junto con el ENSAYO-1 (laboratorio, candidata 1, fuera de la admisión C7).
