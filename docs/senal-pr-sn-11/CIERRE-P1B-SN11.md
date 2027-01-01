# PR-SN-11 — P1b: CIERRE NO_EVALUADA POR PUERTA DE PANEL (§3.5.2)

**Fecha:** 2027-01-01 (CET). **Instrumento:** PR-SN-11. **Causa del
cierre:** la verificación §3.5.2 heredada de SN-10 sobre la escalera
real de este ciclo **no encaja**: el peor caso completo de la
escalera suma **1,408111452 $**, por encima del tope de **0,55 $**.
Conforme al §3.5 y al §3.7.6 heredados, el instrumento cierra
**NO_EVALUADA por puerta de panel, sin ninguna llamada** — sin
cualificación, sin probe, sin corrida, sin juicio, sin excepción
alguna —. **Gasto de esta comisión: 0 $** (ninguna llamada de pago;
las únicas lecturas son la ronda pública de drand y la derivación
en el PC). El gasto del ciclo queda en el asentado de la
preparación (0,259166 $).

## 1. El ancla y la entropía, ejecutados conforme a la regla

- **T_APTO = 2027-01-01T03:25:29Z** (unix 1798773929): el APTO
  expreso de Eve al delta R1–R3 (raíz
  `d77cf153912536a7f234e4dff6f43d3e2ec4fcff48b4b63e68801f313040d879`)
  sobre la preparación completa enmendada (raíz
  `5abcd7ecd064b2e5cb8e7fd15e1b859ca76072a57514ec1c3e9c770f8527f1a4`),
  mensaje `e03d85bd`. Irrevocable (§4.2).
- **Ronda gobernante, identificada ejecutando la pieza aprobada**
  `entropia_sn11.py` (huella `6d797e951fea05d13219275aee55a585ae16aec88bb55aff8e36dfa77c2a9fea`,
  `primera_ronda_desde(T_APTO)`): **ronda 6778096**, instante
  programado **2027-01-01T03:25:30Z** (unix 1798773930) — el
  primer instante estrictamente mayor que T_APTO, 1 s después —.
- **E = `a519831b08f6e3df4b4eb93ced4713e1757585ec79ec2f7e3804f9f9e1c81852`**
  (el `randomness` de la ronda 6778096 de la cadena fijada
  `8990e7a9aaed2ffed73dbd7092123d6f289930540d7651336225dc172e51b2ce`).
  Verificación: el registro público de la ronda (pieza
  `ronda-6778096-drand.json` de esta carpeta) coincide en tres
  lecturas independientes (`api.drand.sh`, `api2.drand.sh`,
  `api3.drand.sh`), y `SHA-256(firma de la ronda) = E`, recomputado.
- **Derivaciones** (§4.5, literales `SN11-*`):
  `semilla_orden = e5880390a825bcb39714d62d35595517b33829ab501e9316202d0509cdbbea09`;
  `semilla_libros = 2b8241bbbac45a32100ab3f6c8301cfffa1751b5ff388d5acb0f10ef1558879b`.
  La `semilla_corrida` se derivó **en el PC** (pythonw invisible,
  vía el envoltorio SSH de la casa), donde S11 vive solo: su
  compromiso público es
  `SHA-256(semilla_corrida) = cbfe0ec78aef49fc4e4e8b2c95bb643ba652dcff14f06f3b36c8d0ed259282b7`,
  y el compromiso de S11 recomputado en el PC coincide con el
  publicado en la preparación
  (`2415991b4be202aadde93d4d10c2375f6eb147095d508c73cdd8eedb5932971c`).
  S11 no salió del PC; la semilla de corrida no se publica.

## 2. La escalera real y la verificación §3.5

Construida con la regla heredada (§3.3 de SN-10): dentro de cada
dominio, orden por `SHA-256(semilla_orden ‖ "modelo" ‖ id)`
ascendente; dominios por `SHA-256(semilla_orden ‖ "dominio" ‖ dominio)`
ascendente; construcción por rondas; primeros 20. Conjunto de
partida: los 157 elegibles en 88 dominios del segundo delta
(cota completa). La escalera completa, con el coste máximo por
llamada y por candidato de cada uno, va en la pieza
`escalera-y-verificacion-3-5-2-sn11.json` de esta carpeta.

- **§3.5.1 (≥ 18 elegibles distintos en la escalera): CUMPLIDA**
  — 20 distintos.
- **§3.5.2 (peor caso de la escalera ≤ 0,55 $): NO CUMPLIDA** —
  la suma sobre los 20 candidatos de su coste máximo de
  cualificación ((2 llamadas + 1 rescate) × coste máximo por
  llamada con la cota completa) es **1,408111452 $**. Solo el
  candidato más caro de la escalera
  (`xiaomi/mimo-v2.6-pro-ultraspeed`, 0,47260575 $) ya consume el
  86 % del tope, y los tres siguientes (`mistralai/pixtral-large-2502`
  0,24129 $, `writer/palmyra-x5` 0,122787 $,
  `stepfun/step-5` 0,117045 $) lo agotan con creces. No es un
  borde: la suma supera el tope por un factor de 2,56.

## 3. Consecuencias y declaraciones

- El instrumento **cierra aquí**: no hay paquete P1b que revisar,
  porque la puerta que cae es de apertura y su efecto prefijado
  es el cierre sin llamadas (§3.5, §3.7.6). La cláusula heredada
  del §7 de SN-11 queda activada en sus propios términos: con la
  escalera dimensionada de este ciclo, la puerta de panel ha
  vuelto a caer; lo que siga a ese diagnóstico no lo decide este
  prerregistro.
- **Los dos libros nuevos no se generaron**: su existencia es la
  condición §3.5.3, y el cierre por §3.5.2 la deja sin objeto —
  ninguna instancia de libro altera la suma de la escalera —.
  Se declara expresamente para que el expediente no dé por
  hecho lo que no se hizo.
- Ninguna llamada de cualificación (P2) se hizo ni se hará en
  este ciclo. S11 queda sin revelar y sin uso, como el S de
  SN-10: su compromiso queda como antecedente de este cierre.
- La vara, la regla determinista y el fenómeno **no se midieron**
  en este ciclo: SN-11 no dice nada sobre la señal, ni a favor
  ni en contra. Dice que la escalera que la entropía sorteó no
  cabe en la envolvente de cualificación prefijada.
