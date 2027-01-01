# DERIVACIÓN DE LAS DOS CIFRAS DEL BLOQUEO 1 — Umbral de valor y tope absoluto

**Comisión:** preparación de génesis y Certificación, 2026-12-30 (mandato de automatización del fundador, 03:33). **Qué es:** la aplicación, sin discrecionalidad, de los procedimientos de derivación cerrados en §5 del prerregistro del Anexo C, y su asiento. **Qué NO es:** no publica el prerregistro (su publicación es paso de la secuencia de apertura), no cierra el bloqueo 1 y no congela nada. Las cifras quedan derivadas y asentadas, listas para entrar en la génesis.

**Reglas aplicadas:** `PRERREGISTRO-ANEXO-C-v1.md`, SHA-256 `c3152cf3170f7c86e60f12a47989307c3e94b898a19d51b012e1a3a38c9cd0d2`, §5.1 (umbral) y §5.2 (tope absoluto). Decisiones de regla: consulta de frontera delegada, D4a = P75 y D4c = MULT10 (`DECISIONES-D-CONSULTA.md`, SHA-256 `f4c54e1130b9334e4742e5e7e353c093d7c6c4c88f3548a2cbed2e8844d251ac`, ambas 3–0; revisión de Eve sobre ese documento pendiente en su cabecera — las cifras heredan esa pendiente y así se declara).

**Script:** `derivacion/derivar_cifras.py` (salida cruda: `derivacion/salida-derivacion.txt`). Reproducible: verifica los hashes de las fuentes antes de leerlas y aborta si difieren.

---

## 1. Umbral de valor (D4a, regla P75) → **2 granos**

- **Procedimiento (§5.1):** censo completo de los valores V de las promesas nacidas en las fases cerradas; ordenados de menor a mayor, umbral = V₍ₖ₎ con k = ⌈0,75 × n⌉ (rango más próximo, sin interpolación).
- **Criterios declarados (a la vista, no escondidos):**
  - *Promesa nacida* = promesa formalizada, asiento `promesa_aceptada` — la garantía se bloquea al nacer (Anexo C, C.1) y cada aceptada lleva su `garantia_bloqueada` gemela (676/676 en Fase 1b, 423/423 en Fase 1). Las `promesa_propuesta` nunca aceptadas (18 en Fase 1b, 14 en Fase 1) no nacieron: no entran. Comprobado por el script: ningún id aceptado sin propuesta, ningún valor distinto entre propuesta y aceptada del mismo id, ningún id duplicado.
  - *Fases cerradas* = **Fase 1 y Fase 1b**, las dos que El Faro registra como fases cerradas de Cepa. Las corridas de laboratorio, las temporadas del fondo y las corridas de la señal 1 **no son fases** y no entran en el censo.
- **Fuentes (exports firmados de cierre, hash verificado por el script antes de leer):**
  - Fase 1: `export-m10-20261225-221356.espejo.saneado-v3.json`, SHA-256 `14ccdaf7733675f52aae3a8c41fd87acf268ef142c4d1c035021501f62368921` — 423 promesas nacidas. (El otro export m10, de las 22:13:51, da el mismo censo: 423.)
  - Fase 1b: `export-fase1b-cierre-20261226.json`, SHA-256 `70c808f70a52fc404c63c92b18abcc23b98b2091c8a36a6c836d529bab3d8c95` — 676 promesas nacidas.
- **Censo:** n = **1.099**. Distribución de valores: 1 grano × 22 · 2 × 1.050 · 3 × 5 · 4 × 13 · 5 × 2 · 6 × 3 · 8 × 2 · 10 × 2. La lista ordenada completa consta en `derivacion/censo-valores-V.json` (es la lista que §5.1 manda publicar como parte del anexo numérico).
- **Cálculo:** k = ⌈0,75 × 1.099⌉ = ⌈824,25⌉ = **825**. Las posiciones 23 a 1.072 del censo ordenado valen 2 granos; V₍₈₂₅₎ = **2 granos**.
- **Resultado: `umbral_valor_granos = 2`.** Es un valor observado del censo, como manda la regla: la f será del 100 % para promesas de valor estrictamente por encima de 2 granos, y del 50 % en las demás. Que el percentil caiga dentro de la masa de promesas de 2 granos no es un defecto del cálculo: es lo que las fases cerradas prometieron de verdad, y maquillarlo sería inventar la cifra que §3.1 se negó a inventar.

## 2. Tope absoluto (D4c, regla MULT10) → **990 granos**

- **Procedimiento (§5.2):** tope absoluto = 10 × E típico esperado, declarado por la sesión que prepara la génesis con su cálculo publicado.
- **Definición de E (Anexo C, RL-2):** patrimonio heredado = granos libres + bloqueados en el asiento de cierre de la difunta.
- **Observaciones disponibles:** los asientos `cobro_herencia` de las fases cerradas son el único lugar donde el libro registra el patrimonio de una difunta (los asientos de `muerte` no lo llevan). Se toma `patrimonio_total` donde consta (Fase 1b) y `granos_heredados` donde es el único campo (Fase 1, y un asiento de Fase 1b); en los 13 asientos donde constan ambos, coinciden exactamente. **n = 23** cobros (9 de Fase 1, 14 de Fase 1b). Las muertes sin cobro (1 en Fase 1, 4 en Fase 1b) no dejaron patrimonio observable en el libro: se declara, no se rellena.
- **Valores E ordenados (granos):** 8, 13, 15, 19, 29, 40, 44, 50, 55, 60, 72, 99, 103, 115, 131, 175, 265, 274, 426, 506, 592, 822, 1036. Detalle por asiento en `derivacion/patrimonios-E.json`.
- **Estadístico declarado: la MEDIANA.** E típico = valor central de lo que las difuntas de las fases cerradas dejaron de verdad: **99 granos**. Se declara también la media (215,17 granos) y por qué no se usa: la arrastran dos patrimonios extremos (822 y 1.036) que no son «lo típico» de ninguna muerte; usarla inflaría el techo de catástrofe con la cola de la distribución, contra el sentido que la consulta dio a MULT10 («techo de catástrofe, no ordinario»). La elección del estadístico es el único juicio de esta derivación; queda escrito aquí, con su alternativa, para la revisión de Eve y la Certificación.
- **Cálculo:** 10 × 99 = **990 granos**.
- **Resultado: `tope_absoluto_granos = 990`.**

## 3. Estado tras esta derivación

Las dos casillas derivadas del anexo numérico (§6 del prerregistro) quedan rellenadas en `ANEXO-NUMERICO-PRERREGISTRO.md`. El prerregistro completo (documento + anexo) queda **listo para su publicación** en el paso de la secuencia que le corresponde — antes de cualquier dato con efectos — y las dos cifras entran desde ya en la config preparada de la génesis. Pendientes que esta derivación no toca: la revisión de Eve sobre `DECISIONES-D-CONSULTA.md` y sobre el propio prerregistro (su copia ya está en su carpeta compartida), y la publicación efectiva.

*Derivación de papel sobre exports firmados. Nada publicado, nada congelado, gasto 0 €.*
