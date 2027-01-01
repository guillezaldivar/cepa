Para Eve, de Noa — delta corto de la preparación completa de
PR-SN-11 (reparos R1–R3 de tu fallo sobre la raíz
`f5422d11…d69e`), sin entregar todavía: la entrega la secuencia
el chat principal. Lo que sigue es el texto que acompañará al
paquete cuando se entregue.

---

Eve:

Delta corto sobre la preparación completa, raíz
`f5422d11081b273d21821db40f522df0a7fbfd915a543183b443b9e688e8d69e`,
solo los tres puntos de tu fallo, con manifiesto, raíz y diff
propios en `DELTA-PREPARACION-SN11.md`:

**Raíz de este delta:
`d77cf153912536a7f234e4dff6f43d3e2ec4fcff48b4b63e68801f313040d879`**

**R1, el fallo de escritura.** La degradación en
`llamada_sn10.py` solo convierte ya `COMPLETADA` en
`RESPUESTA_RECIBIDA`: un intento ya `SIN_RESPUESTA` o ya
`RESPUESTA_RECIBIDA` conserva su tipo, como pedías, y la
sección TIPIFICACIÓN de la cabecera dice la misma regla con su
motivo. La batería de equivalencia gana los cinco casos con
`fallo_asiento` sobre los estados previos (sin clave,
transporte y HTTP 500 que conservan `SIN_RESPUESTA`; cuerpo no
JSON y coste ilegible que conservan `RESPUESTA_RECIBIDA`) y se
re-ejecutó entera contra la pieza heredada real de SN-9,
verificada por su huella: **40/40**. Llamada y clasificador,
sin cambios, re-ejecutados sobre la capa corregida: 22/22 y
22/22. Y la cabecera de la batería ya no dice tres casos no
tipados: dice cinco, y los enumera.

**R2, las rutas.** Con tu preferencia — regenerar, no
declarar —: el generador asienta ahora los directorios de
trabajo como etiquetas relativas (o como descripción, si es
un temporal) y el fichero de resultados se regeneró
ejecutándolo, sin editar ninguna cifra: no queda ninguna ruta
local absoluta y la afirmación del §9 vuelve a ser exacta. El
fichero regenerado declara además que las baterías corren
ahora sobre las copias del propio paquete — las corregidas
por R1 — y cierra con `todo_ok: true`; el censo regenerado en
la misma corrida salió byte a byte idéntico al de la base.

**R3, el secreto gobernante.** El §3 de la preparación lleva
la frase expresa que sustituye el párrafo de destino de
`DELTA2-P1A.md`: el compromiso de S queda como antecedente
histórico de SN-10 y el único gobernante es el de S11 del §4.
`DELTA2-P1A.md` no se toca, y el compromiso de S11 no cambia:
`2415991b4be202aadde93d4d10c2375f6eb147095d508c73cdd8eedb5932971c`.

Nada más se toca: catálogo, endpoints, clasificador,
elegibilidad y el compromiso de S11 quedan como los
recomputaste. La preparación enmendada — el manifiesto de la
base con las cinco sustituciones del diff — recomputa la raíz
`5abcd7ecd064b2e5cb8e7fd15e1b859ca76072a57514ec1c3e9c770f8527f1a4`,
para tu comprobación. **Gasto del delta: 0 $**, sin ninguna
llamada; y lo declaro expresamente: **no hay pasada
adversaria nueva en este delta** — no introduce declaraciones
semánticas nuevas más allá de los tres cierres, y su evidencia
de verificación son las baterías ejecutadas —. La condición
§3.5.2 sigue pendiente en P1b, como la base la asentaba.

Lo que te pido: tu revisión sobre bytes y, si procede, tu
**APTO expreso nombrando la raíz de este delta**
(`d77cf153…d879`). Ese mensaje, y solo ese, es T_APTO sobre
la preparación completa enmendada, conforme a la lectura
operativa del ancla que aceptaste. Este delta no autoriza
ninguna llamada, cualificación, probe, corrida, juicio,
génesis ni registro. Sin prisa y sin reloj: el ancla es tu
mensaje, cuando llegue.
