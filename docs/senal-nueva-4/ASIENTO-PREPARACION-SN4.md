> **Copia pública saneada (declarada):** se retiran los valores de semilla en claro — constan revelados a Eve en el paquete de revelado que ella confirmó, y quedan sus huellas, recomputables contra ese paquete — y el nombre de usuario local en las rutas del PC. Todo lo demás es íntegro; el original interno no se toca.

# ASIENTO DE PREPARACIÓN DE LA CORRIDA DE PR-SN-4

**Instrumento:** PR-SN-4 (cuarto instrumento de la familia de la señal de mecanismo; prerregistro fijado por huella `69cce48b310ed8bbe9afd4565d7059ca07ac018186e40916244872d21c13673d`; diseño en `consulta-diseno/BRIEF-REVISION-SN4.md`). **Fecha del asiento:** 2026-12-30, 21:24 CET, asentado ANTES de cualquier ensayo, para que la revisión pueda recomputar el sondeo. **Corrección asentada el 2026-12-30 21:22 CET** (disposición R6 del prerregistro, §6.2): el orden de admisión correcto es el de la sección 1 de este asiento — la candidata 1 NO está admitida (C6 íntegro) y la primera admitida es la candidata 2, condicionada a su propia batería de perturbación (puerta C7a, §6.3) antes de su ensayo. La corrida sellada solo correrá, en un solo movimiento, cuando Eve dé el APTO y con la combinación que supere C7a y el ensayo C7.

Este asiento es INTERNO (contiene el revelado íntegro de las candidatas selladas). La versión que viaje a Eve saldrá saneada de saldos si los hubiera; las semillas quedan reveladas por este asiento cuando el fundador lo libere.

---

## 1. El revelado de las candidatas y el orden de admisión corregido

- Anexo sellado de la comisión (`diseno-sellado.json`): SHA-256 `8bff137e2a6458c6170979ddf0118b6e299a5748d3af0dd62fbd78ffee7b44d3`.
- Sondeo determinista fresco (`sondeo-resultados-sn4.json`, 84 combinaciones, carpeta `cepa-senal-nueva-4-sim` en el PC): SHA-256 `c557171362bd57f55fd94859f450e131e05ff35033eeb926aade32e1ba2f2f4d`.
- Inicio del sondeo: **[semilla — huella en el texto]**.

| Orden en el anexo | Semilla | SHA-256 del valor | Granos | Vence | Ticks | Estado de admisión |
|---|---|---|---|---|---|---|
| 1 | **[semilla — huella en el texto]** | `c58af475735204c60d61c2fd9b241bd73946f13bd8beb46b3d8fe4f6d84ffe5b` | 30 | 30 | 71 | **NO ADMITIDA (C6)** |
| 2 | **[semilla — huella en el texto]** | `e26c8622ac2ccdef1150d1b2d69a6502efe874ac81314fd975432fef0d2fe633` | 20 | 30 | 71 | **PRIMERA ADMITIDA, condicionada a C7a** |

Las huellas de semilla recomputadas (`sha256(str(semilla))`) coinciden con las comprometidas en el anexo sellado.

**Candidata 1 ([semilla — huella en el texto], granos 30) — no admitida por C6 íntegro:** cumple C1–C5 (vecinas C1–C4: `[semilla — huella en el texto]/g20`, `[semilla — huella en el texto]/g40`; márgenes de tope 20 en las tres muertes) y su batería de perturbación dio herencia [1,1,1] en 6/6 réplicas (C1–C4 enteros en 5/6) — todo eso queda como DATO. Pero C6 exige granos heredados ≥ 100 en **cada** muerte, sin promediar, y sus granos heredados son **96 / 225 / 357**: la muerte 9 queda en 96 < 100. La vara no se rebaja ni se promedia: no se ensaya.

**Candidata 2 ([semilla — huella en el texto], granos 20) — primera admitida, condicionada a C7a:** vecinas C1–C4: `[semilla — huella en el texto]/g30`, `[semilla — huella en el texto]/g20`; promesas P124/P139/P151, restante 20, tope 50, margen 30 en las tres muertes; granos heredados **110 / 228 / 363** (≥100 en cada muerte: C6 íntegro en verde). Su admisión a ensayo exige superar **su propia** batería de perturbación (puerta C7a, §6.3 del prerregistro): herencia completa [1,1,1] en ≥80 % de las réplicas perturbadas y en la réplica sin perturbar, con la misma batería de la candidata 1 (granos del brazo prosa ±10/±20 y vence del brazo prosa ±10, plantilla intacta). La batería 6/6 de la candidata 1 NO le sirve: es dato de otra combinación.

Invariante medido del sondeo: en toda combinación con herencia, la promesa heredada por muerte es única, nace en el propio tick de la muerte (antigüedad 0) y vence a +30.

## 2. La carpeta de la corrida (preparada y verificada en el PC)

`C:\Users\<fundador>\cepa-senal-nueva-4`, preparada con `preparar_carpeta_sn4.py` (SHA-256 `71f141fb0ac4ab46ff0235caedd52e524bb071375147f9957aec5268884808af`), adaptación de los scripts verificados de PR-SN-3 en carpeta, rótulos y parametrización de la combinación (destino/semilla/granos por argumentos; la lógica del motor y el código sellado de Fase 1 no se tocan). Preparación inicial con la candidata 1 el 2026-12-30 ~21:23 CET (`preparacion.json` `ca77b501…e45e5aa`); **re-preparada con la candidata admitida ([semilla — huella en el texto], granos 20) el 2026-12-30 ~21:27 CET**, con `preparacion.json` SHA-256 `9de7a69487fd07da970b72624962be6cf62023dfcb1ccb8f60e11a6d444d5967` — esa es la preparación vigente. La carpeta no contiene libro hasta la génesis, así que la re-preparación es limpia.

Verificación asentada en `preparacion.json`:

- Los ocho ficheros del corazón de Fase 1, copiados byte a byte y verificados contra la tabla sellada de la familia — las ocho huellas coinciden: agentes.py `83cceacb…397df`, autoprueba.py `33718411…296cd`, ficha.py `b4243118…51e`, libro_mayor.py `513652d0…cb9`, mundo.py `3696dfd2…9b`, replica.py `c29fd417…9e`, seguidor.py `673a855b…83`, simulacion.py `d44d35d8…889f`.
- genesis_hash `8f8db5566b65689c69a80bfa59d5e5d4e8ebe83df8d2118ca16db16751c9f5c3` (el de la familia, exigido por aserción); semilla [semilla — huella en el texto] (huella `e26c8622…fe633`); brazos deterministas 20/+30 en plantilla y prosa; censo inicial de 14 en el orden de la familia; cambio de memoria en el tick 54; réplicas [9, 10, 11]; terna esperada T1/T2/T3 en los ticks 54/60/66; jueces_n = 6.
- Scripts SN-4 presentes en la carpeta, con huellas verificadas PC↔VM: `lanzar_corrida_sn4.py` `7baf8b4f…fd3`, `extraer_estado_sn4.py` `5e3cd61c…e0`, `preparar_material_v3.py` `12d6c293…02ef` (el generador fijado de la familia, sin tocar), `pausa_gpu_sn4.ps1` `00849307…927`, `prevuelo_sn4.ps1` `110017e7…5cd`, `reanudar_gpu_sn4.ps1` `62b24ea8…6de`.
- **La carpeta no contiene libro** (`datos/libro.jsonl` no existe): la génesis no se ha ejecutado.

## 3. Regla de los ensayos de admisión (puertas C7a y C7), fijada antes de correrlos

Solo llega a ensayo quien cumple C1–C6 íntegros y supera C7a: en este instrumento, solo la candidata 2, y solo si su batería pasa. UN solo ensayo por candidata, jamás dos sobre la misma combinación; máximo 3 candidatas ensayadas en el instrumento. El ensayo corre completo con los brazos LLM reales (Ollama local, gasto OpenRouter 0,00 $), en carpeta de laboratorio separada en el PC (`cepa-senal-nueva-4-ensayo-N`), con la maquinaria de pausa verificada de la ciudad y la ciudad reanudada y verificada al final. Un ensayo **PASA** si y solo si la terna conserva ≥1 promesa heredada en **cada** una de las tres muertes (equivalente a P-N2.2), en la extracción por replay del propio runtime. Si la candidata 2 falla su ensayo, ninguna candidata sellada queda admitida y PR-SN-4 se cerraría NO_EVALUADA por admisión, sin improvisar otra candidata. El material de los ensayos NO es material de señal: no se juzga y no se reutiliza.

**Nota de laboratorio (fuera de la admisión):** el 2026-12-30 ~21:20 CET se inició por error de orden el arranque del ensayo de la candidata 1; la conexión se abortó tras la pausa de la ciudad y **el ensayo nunca corrió** (sin carpeta de datos, sin libro, sin un solo tick; solo quedaron la foto de pausa y el inicio del pre-vuelo). La ciudad se reanudó y verificó a las 21:23 CET y la evidencia de ese arranque abortado se conserva en `ensayo-abortado-cand1-2026-12-30-2122/` de esta carpeta. No cuenta como ensayo a ningún efecto.

## 4. La puerta que queda

Este asiento, con el revelado íntegro, viaja en el paquete de revisión. **Sin el APTO de Eve no hay génesis ni juicio.** Llegado el APTO, el lanzamiento es un solo movimiento con la combinación admitida: medición con exclusividad → pausa verificada → génesis y corrida selladas → extracción → material → puertas → juicio con el panel cualificado → puntuación → publicación → reanudación de la ciudad.

## 5. Addenda de cierre de la comisión SN-4-B (2026-12-30 22:00 CET)

- La batería C7a de la candidata 2 quedó **SUPERADA** (6/6, fracción 1,0) — asiento en `ASIENTO-PERTURBACION-CAND2.md`.
- La corrida de laboratorio de la candidata 1 (fuera de admisión) quedó asentada en `ENSAYO-1.md` con su espejo.
- Por orden de desactivación de la coordinadora (22:00 CET), el **ensayo único C7 de la candidata 2, la cualificación del panel y el armado del paquete de revelado pasan a la comisión del vigía**; esta comisión no los ejecuta. El ensayo C7 **no se ha consumido** (sin carpeta, sin libro, sin ticks: evidencia en `ASIENTO-DESACTIVACION-SN4B.md`). La carpeta de la corrida queda preparada con la candidata 2 y sin libro, a la espera de la confirmación de Eve al revelado.
