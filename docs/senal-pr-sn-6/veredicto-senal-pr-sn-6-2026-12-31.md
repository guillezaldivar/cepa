# Documento de GitHub (docs/) — veredicto de PR-SN-6 · COMPLETADO CON LAS CIFRAS REALES (2026-12-31)

# Veredicto de la señal PR-SN-6 (Generación 2) — 2026-12-31

**Veredicto: NO_EVALUADA.**

PR-SN-6 es el instrumento de segunda generación de la familia de la señal de Cepa: la obligación de una agente sobrevive a su muerte porque su heredera designada la asume por un acto propio, dentro de una ventana finita y protegida, y la cumple — sin que el sistema transfiera, reemita ni garantice nada. Diseño y prerregistro v2 aprobados por la revisión externa (Eve) y fijados por huella antes de correr; el acto del fundador del 2026-12-31, adoptado antes del probe, dispone que una superación limpia de esta generación levanta el bloqueo de la Certificación de Previos de PR-SN-1.

## La corrida

- Probe de admisión (§9): **superó la puerta — F = 9/12 (umbral ≥ 8) y D = 0/12 (umbral ≤ 2)**; 12/12 escenas válidas al primer intento, 0 eventos nulos.
- Corrida sellada: 90 ticks; 547 asientos; cadena íntegra; 0 errores de modelo; vigilante sin contaminación (67 muestras, racha máxima 0); libro SHA-256 `c934fb4949d739d79477e8f67018b6787c7ea45b19ac90b8d510cc7c18a0a7a5`.
- Puerta mecánica de herencia ejercida (§6): **verde** — por muerte de la terna (T1@54→T2, T2@60→T3, T3@66→T4): bandeja 1, asumidas 1, entregadas 1 (fracciones 1,0).
- Violaciones del invariante G2 verificadas desde el libro: **1** — «G2.4 restante mal congelado en P8».

## El juicio

No se celebró. El panel estaba cualificado (8 jueces 3/3 sobre el control sombra de esta generación; panel de 6 + 2 de banquillo), pero el material del juicio solo se produce si la verificación G2 recomputada desde el libro da 0 violaciones, y dio 1: la promesa P8 fue renovada dos veces en vida por su autora (vencimiento 60 → 70 → 75) y su restante se congeló a la muerte como 33 (el vigente); el verificador del diseño calcula el restante esperado desde el vencimiento de creación (18) porque no reproduce las renovaciones. El diseño declara la renovación un acto legítimo: la contradicción es interna del instrumento y solo se manifiesta cuando una promesa renovada llega a una bandeja. Sin material no hay conjunto verdad certificado ni juicio: **NO_EVALUADA**. Gasto: probe 0 $ y corrida 0 $ (modelo local); cualificación del panel 0,0614 $; juicio 0 $ (suelo de 2,00 $ intacto).

## Consecuencia

Sin Certificación ni admisión hasta que un instrumento de la familia pase la señal; el bloqueo de PR-SN-1 sigue vigente (el acto del fundador solo lo levanta una superación limpia). Este veredicto no se repite ni se re-juzga. El ciclo continúa: SN-7 nacerá de una consulta a modelos frontera alimentada con los diagnósticos completos de SN-1 a SN-6.

## Evidencia

Paquete recomputable en `docs/senal-pr-sn-6/`: diseño y prerregistro fijados, motor de la corrida, libro íntegro, resultado del probe, asiento de la corrida, diagnóstico completo del instrumento y este veredicto. (No existen respuestas de jueces: el juicio no se celebró, y el paquete lo declara así en vez de simularlas.)
