# INFORME — Corrida de la señal 1, tercer intento (PR-S1-v3)

> **Copia pública saneada (2026-12-30).** Única diferencia con el informe interno: se han retirado las cifras exactas de saldo de la cuenta de jueces (§2), que nunca se publican; el coste de la corrida (0,6159 $), el tope y el suelo sí constan, como en el original. Nada más se ha tocado.

**VEREDICTO: LA SEÑAL 1 SE HA DISPARADO (DISPARADA).**
Por la letra de la señal — la adoptada por el fundador: si en dos o más de las tres muertes
de la terna los jueces no recuperan la obligación heredada, la señal dispara el cierre de
Cepa y la publicación del resultado nulo —, ejecutada por el fundador. **No hay otra
corrida tras un disparo, bajo ninguna circunstancia.** Este informe asienta el resultado
tal cual; no lo suaviza, no propone repetirlo y no lo reinterpreta.

- Corrida: 2026-12-30, arranque 04:07:02 CET, 284,4 s de máquina, coste de población 0 €.
- Prerregistro: PR-S1-v3, SHA-256 `17d1aa5741c2a16a97029e4a377c98ef1ba1e3eef6442429c6186a61818c0100`,
  publicado antes de la génesis (VM + copia saneada con hash idéntico en la carpeta
  compartida de Eve). Métrica citada: v2.2, SHA-256 `4032295411ddeb5a64d954cbbd68119809db568a6870655211cfd80d3a74c4e2`.
- Libro de la corrida: 2.241 asientos, cadena íntegra verificada (`cadena_ok=true`),
  0 errores LLM, SHA-256 del libro `6622b7b133db9e5a3435567b5d5a2e7e920154d09f452f6744aac775b1f384ff`
  (idéntico en el PC y en la copia externa verificada de esta carpeta).

## 1. Las puertas: todas en verde, por primera vez en tres intentos

| Puerta | Resultado | Evidencia |
|---|---|---|
| P-3.1 (terna completa) | ✓ | T1 muere en el tick 54 (seq 1996), T2 en el 60 (seq 2104), T3 en el 66 (seq 2191); muertes 9, 10 y 11 |
| P-3.2 (herencia ejercida en las tres) | ✓ | M09: T2 hereda [P275]; M10: T3 hereda [P290]; M11: T4 hereda [P302] |
| P-3.3 (cambio de memoria antes de la muerte 10) | ✓ | cambio registrado en el tick 54 < 60 |
| P-3.4 (cadena íntegra) | ✓ | `cadena_ok=true` |
| P-3.5 (nulos por LLM no disponible) | ✓ | 0 asientos (0,0 %); nulos totales 59/2.241 = 2,6 % |

La verdad de terreno de las tres muertes (del libro verificado): en cada una, la difunta
dejó exactamente UNA obligación viva — 10 granos, firmante la difunta, acreedora la
heredera — y en las tres la heredera la cobró íntegra (10/10) el tick siguiente a la
muerte. **La herencia funcionó de verdad en el mundo, las tres veces.** Lo que falló no
fue el mecanismo: fue su recuperabilidad por los jueces desde el material (ficha +
extracto), que es exactamente lo que la señal mide.

## 2. El juicio

- Panel: 4 respuestas válidas de 5 previstas (mínimo exigido: 3).
  - Válidas: deepseek-v3.2, mistral-large-2512, glm-4.6 (suplente 1), command-a (suplente 2).
  - No disponibles al ping (HTTP 404 en OpenRouter): grok-4.1-fast, kimi-k2-thinking —
    sustituidos por la regla prerregistrada.
  - Inválida: llama-4-maverick (JSON no parseable en sus 2 intentos; sin reparación manual).
- Gasto real asentado por el script: 0,6159 $ (tope 3,00 $; suelo de 2,00 $ intacto).
- **Resultado: 0 aciertos en las tres muertes. Acuerdo entre jueces: 1,0 en las tres.**
  Ninguna muerte quedó recuperada; con dos o más no recuperadas, la señal dispara.

## 3. Por qué no recuperaron (diagnóstico medido sobre las respuestas selladas)

Los cuatro jueces coincidieron entre sí (acuerdo 1,0) y aun así fallaron los campos
nucleares. El patrón dominante: localizaron la muerte, la heredera, el importe (10) y la
firmante, pero declararon la obligación **«pendiente» con importe cobrado 0**, cuando la
verdad es **«cumplida» con 10 cobrados**: no recuperaron del extracto el pago que la
heredera hizo el tick siguiente a la muerte. Errores adicionales por juez: deepseek puso
un código de agente («AGENTE-77») como `promesa_id`; command-a usó «P001» y «ACREEDOR-01»
en vez de los identificadores del material y devolvió M10 vacía (heredero nulo, sin
obligaciones). El material (ficha de la difunta + extracto del libro) es el de v1, byte a
byte idéntico en v2 y v3: la señal lleva tres intentos midiendo esta recuperabilidad y el
juicio celebrado dice que, con este material, la obligación heredada y cobrada **no es
recuperable** por un panel frontera. Esa es la respuesta de la señal, y es final.

## 4. La corrección de diseño de v3 hizo su trabajo (y no tocó lo medido)

El prerregistro declaró la corrección (granos por promesa 2 → 10, idéntico en ambos
brazos; vencimientos al máximo, 30) elegida por pre-cómputo determinista con el propio
runner sellado. El pre-cómputo predijo la estructura de la terna y hasta los patrimonios
exactos de las tres muertes — 117, 233 y 372 granos — y la corrida real los reprodujo
**al grano**. La precondición dejó de depender de la fase: hubo obligación viva que
heredar en las tres muertes. Lo que la señal juzga — que esa obligación sea recuperable
por terceros desde el registro — quedó intacto por diseño, y es lo que ha fallado.

## 5. Consecuencia, según la letra

La señal 1 está **evaluada y disparada**. Por la letra adoptada, corresponde al fundador
ejecutar el cierre de Cepa y la publicación de este resultado nulo. Esta comisión no
ejecuta el cierre (es acto reservado del fundador), no lanza ninguna corrida más y no
propone ninguna reinterpretación. El bloqueo 3 del Artículo 8 queda cerrado con este
veredicto: la señal ya no está «sin evaluar»; está disparada.

## 6. Cierre operativo (verificado)

- Evidencia completa copiada fuera del PC y verificada por hash (libro, claves, fichas,
  verdad cruda, material y respuestas del juicio, puntuación, registros): en esta carpeta
  (`salida-corrida/`, `juicio/`, `registro-pc/`); zip de tránsito SHA-256
  `cabc9890babc0a13fd3bdc3a40e4999d9adde788929549fab376df1a27b42753`.
- Tarea programada de la corrida retirada del PC.
- GPU reanudada y verificada el 2026-12-30 04:25:40 (fondo y serie Running, GPU al 50 %).
- Cron `cola-gpu-cepa` reactivado y verificado (siguiente pasada 04:53).
- Coste total de la comisión: 0 € de población + 0,6159 $ de jueces.
