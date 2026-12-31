> **Copia pública saneada (2026-12-31):** los valores de semilla se sustituyen por `S-<8 primeros caracteres hex de su SHA-256>` (las huellas completas constan en el expediente interno; las semillas fueron reveladas a la revisora externa Eve en el paquete que ella confirmó el 2026-12-31); el nombre de usuario local de Windows se retira de las rutas; no se incluye ningún saldo exacto de cuenta (solo costes por llamada, topes y el suelo protegido, categorías publicables de la casa). El original interno se conserva sin tocar.

# ASIENTO DE LA ELECCIÓN §6.5 DE PR-SN-5 — PUBLICADA PASO A PASO, ANTES DE CUALQUIER GÉNESIS

**Fecha:** 2026-12-31, tras el cierre de la batería (`ASIENTO-BATERIA-SN5.md`: puerta superada, 24/24 y 8 candidatas con 3/3). **Datos de entrada:** exclusivamente los comprometidos antes de los ensayos en el asiento de preparación (sondeo §6.1–6.2, recomputado por Eve en su confirmación del revelado: vecinas 1/1/0/0/0/0/1/1; márgenes agregados 90/60/120/90/120/120/60/60) y el resultado de la batería. La regla se aplica una sola vez.

## Paso 0 — El conjunto elegible

Candidatas con 3/3 en su ensayo y no fallidas por el §6.4 (0 nulos en todo el instrumento): **las ocho del pool**.

| # | Combinación | Vecinas C1–C4 (dato C5) | Margen C6 agregado |
|---|---|---|---|
| 1 | S-6d8de49a / g20 | 1 | 90 |
| 2 | S-6d8de49a / g30 | 1 | 60 |
| 3 | S-a65dfa4f / g10 | 0 | 120 |
| 4 | S-0fdb6775 / g20 | 0 | 90 |
| 5 | S-9d33d8bf / g10 | 0 | 120 |
| 6 | S-e2a57684 / g10 | 0 | 120 |
| 7 | S-e2a57684 / g30 | 1 | 60 |
| 8 | S-4202231b / g30 | 1 | 60 |

## Paso (i) — Meseta C5 (≥2 vecinas C1–C4)

Ninguna candidata alcanza 2 vecinas (máximo: 1, en las candidatas 1, 2, 7 y 8). El subconjunto del paso (i) queda **vacío**; la cascada recae en el paso (ii) sobre las ocho, como ya anticipaba la declaración de selección del §17 del prerregistro.

## Paso (ii) — Mayor margen C6 agregado

Máximo: **120**, compartido por tres candidatas: la 3 (S-a65dfa4f/g10), la 5 (S-9d33d8bf/g10) y la 6 (S-e2a57684/g10).

## Paso (iii) — Desempate por orden del pool

La primera de las tres en el orden del pool es la candidata **3**.

## COMBINACIÓN ELEGIDA PARA LA CORRIDA SELLADA

**Semilla S-a65dfa4f, granos_promesa 10, vence_en_ticks 30** (huella de la semilla `a65dfa4f…bb68`, la del §10 del prerregistro). Granos heredados de su terna determinista: 119 / 244 / 373 (M9/M10/M11 del sondeo).

La corrida sellada será una nueva realización estocástica de los brazos LLM sobre esta combinación: puede fallar P-N2.2 aunque la admisión haya pasado, y si falla, el veredicto es el de la familia, sin segundo intento (§6.5).
