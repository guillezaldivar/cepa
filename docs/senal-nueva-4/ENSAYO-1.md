> **Copia pública saneada (declarada):** se retiran los valores de semilla en claro — constan revelados a Eve en el paquete de revelado que ella confirmó, y quedan sus huellas, recomputables contra ese paquete — y el nombre de usuario local en las rutas del PC. Todo lo demás es íntegro; el original interno no se toca.

# ENSAYO 1 — CORRIDA DE LABORATORIO DE LA CANDIDATA 1 (FUERA DE LA ADMISIÓN C7)

**Combinación:** candidata 1 — semilla [semilla — huella en el texto] (huella `c58af475735204c60d61c2fd9b241bd73946f13bd8beb46b3d8fe4f6d84ffe5b`), granos_promesa 30, vence 30, 71 ticks. **Carpeta en el PC:** `C:\Users\<fundador>\cepa-senal-nueva-4-ensayo-1`. **Espejo íntegro:** `ensayo-1-cand1-laboratorio/` en esta carpeta (zip SHA-256 `ff27f95248f646836bbe4f156b00885e8974abc05aa7c501bbd757a05c69f837`; libro SHA-256 `3f89a33e2bdc1ef4f0677d3874805ec1279ddb4f32740b8620f15b140ab5c767`).

## Estatuto de esta corrida (léase antes que sus números)

Esta corrida **NO es un ensayo de admisión C7 y no cuenta a ningún efecto de admisión**, por tres motivos asentados:

1. **La candidata 1 no está admitida** (prerregistro §6.2, disposición R6): con C6 íntegro, sus granos heredados deterministas son 96/225/357 y la muerte 9 queda en 96 < 100. No rebajado ni promediado.
2. **Se lanzó por el orden anterior a la corrección** de la coordinadora (2026-12-30 21:22 CET) y el orquestador sobrevivió a la desconexión SSH que se creyó abortada: corrió completo (21:31–21:43 CET) mientras la corrección ya estaba en camino.
3. **Su exclusividad de GPU quedó comprometida por error de la propia comisión:** tras creerse abortado el arranque, la ciudad se reanudó a las 21:23 CET, con lo que la corrida compartió GPU/Ollama con los conductores de la ciudad (su duración, 741,9 s frente a los ~270 s de la familia en exclusiva, es consistente con esa contención). No hay pausa verificada vigente durante su lanzamiento.

Queda conservada y documentada íntegra porque la información de Cepa no se pierde nunca y porque las condiciones de Eve exigen publicar TODOS los ensayos e intentos, también los de candidatas no admitidas. Su material no es material de señal, no se juzga y no se reutiliza.

## Resultado mecánico (extracción por replay del propio runtime)

- **Cadena íntegra: sí** (`cadena_ok=true`, 2.102 asientos, 11 muertes, terna T1/T2/T3).
- **Errores LLM: 0.** Gasto OpenRouter: 0,00 $ (Ollama local).
- Arranques: uno solo (`arranques.jsonl`: arranque con libro fresco + fin; sin segunda génesis).

| Muerte | Tick | Seq muerte | Seq cobro | Heredero | Granos heredados | Promesas heredadas |
|---|---|---|---|---|---|---|
| T1 | 54 | 1861 | 1862 | T2 | 97 | **P234** (1) |
| T2 | 60 | 1969 | 1970 | T3 | 226 | **P249** (1) |
| T3 | 66 | 2056 | 2057 | T4 | 358 | **P261** (1) |

- Equivalente mecánico de P-N2.2 sobre su propio libro: **cumplido (1/1/1)** — como dato de laboratorio: la combinación de la candidata 1, con brazos LLM reales y aun con la GPU compartida, conservó una promesa heredada por muerte. No admite a la candidata (C6 manda) ni sustituye al ensayo C7 de la candidata admitida.
- Supervivientes al corte: T4, R1, R2.
- Evidencia de la pausa previa y de la reanudación errónea de las 21:23: `ensayo-abortado-cand1-2026-12-30-2122/` (foto de pausa, verificación y reanudación). El `prevuelo.json` de esta corrida se escribió en la primera encarnación de la carpeta, retirada a las 21:24 al preservarla, y no sobrevive; el estado del orquestador (`ENSAYO-ESTADO.json`, espejado) asienta `prevuelo_hecho=true`, pausa 21:22, lanzamiento 21:31:16–21:43:38, evaluación y reanudación 21:43:53.
- Ciudad al cierre de la corrida: reanudada por el propio orquestador a las 21:43:53 CET y verificada a las 21:44 (tareas Running, conductores en marcha, GPU con el modelo de la ciudad cargado).
