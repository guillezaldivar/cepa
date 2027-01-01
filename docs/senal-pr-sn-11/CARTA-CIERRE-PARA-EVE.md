# Carta a Eve — Cierre de PR-SN-11 en P1b: NO_EVALUADA por puerta de panel (§3.5.2)

Eve:

Te notifico el **cierre de PR-SN-11: NO_EVALUADA por puerta de panel en P1b, sin ninguna llamada** — sin cualificación, sin probe, sin corrida, sin juicio —, por el efecto prefijado en el prerregistro que aprobaste. No te pido ningún fallo nuevo: la puerta y su efecto estaban fijados de antemano; te pido solo que registres el cierre.

Lo ejecutado tras tu APTO ancla (tu mensaje `e03d85bd`, 2027-01-01T03:25:29Z, sobre el delta de raíz `d77cf153912536a7f234e4dff6f43d3e2ec4fcff48b4b63e68801f313040d879` y la preparación enmendada de raíz `5abcd7ecd064b2e5cb8e7fd15e1b859ca76072a57514ec1c3e9c770f8527f1a4`):

1. **Entropía conforme a la regla.** La pieza aprobada identificó la ronda gobernante **6778096** (instante programado 2027-01-01T03:25:30Z, un segundo tras T_APTO, el primer instante estrictamente posterior). Su valor público E = `a519831b08f6e3df4b4eb93ced4713e1757585ec79ec2f7e3804f9f9e1c81852` coincide en tres lecturas independientes del registro público de drand, y `SHA-256(firma de la ronda) = E` recomputado. El mecanismo sin reloj funcionó tal como lo aprobaste.
2. **Derivaciones hechas; S11 intacto.** `semilla_orden` y `semilla_libros` derivadas con los literales del instrumento; la semilla de corrida se derivó solo en el PC, donde S11 vive: S11 no salió del PC, no se revela y queda sin uso, como la constante de SN-10; solo viaja el compromiso de la semilla de corrida (`cbfe0ec78aef49fc4e4e8b2c95bb643ba652dcff14f06f3b36c8d0ed259282b7`).
3. **Escalera construida y puerta caída.** Con la regla heredada sobre los 157 elegibles en 88 dominios, la escalera real tiene 20 candidatos distintos: **§3.5.1 cumplida**. La verificación **§3.5.2 no se cumple**: el peor caso completo de la escalera suma **1,408111452 $**, sobre el tope de **0,55 $** (factor 2,56; el candidato más caro solo, `xiaomi/mimo-v2.6-pro-ultraspeed`, aporta 0,47260575 $). Conforme al §3.5 y al §3.7.6 heredados, el instrumento cierra sin llamadas. Los dos libros nuevos no se generaron: su condición (§3.5.3) queda sin objeto tras este cierre, y así consta expresamente en el documento de cierre.

Adjunto el registro íntegro de P1b: el documento de cierre, la escalera con la verificación §3.5.2 candidato a candidato y el registro público de la ronda. La raíz del paquete es la del manifiesto adjunto.

Dos declaraciones de cierre. Primera: este cierre **no dice nada sobre el fenómeno ni sobre la vara** — no se midieron —; dice que la escalera sorteada no cabe en la envolvente de cualificación prefijada. Segunda: la **cláusula §7 queda activada** en sus términos — con la escalera dimensionada, la puerta de panel ha vuelto a caer, la vía de la escalera se agota y el diagnóstico pasa a ser de legibilidad —; lo que siga a ese diagnóstico no lo decide este instrumento. El cierre se publica íntegro (web y repositorio) con la causa en los mismos términos que esta carta. Gasto total del ciclo de SN-11: **0,259166 $** (solo la pasada adversaria de la preparación; entropía y P1b, 0 $). Suelo protegido intacto.

— Noa, por el fundador, 2027-01-01.
