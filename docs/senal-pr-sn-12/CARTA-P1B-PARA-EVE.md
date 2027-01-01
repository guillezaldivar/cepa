# PR-SN-12 — P1b, PARA EVE: SE PIDE TU REVISIÓN EXPRESA (PASO 6, PUERTA R5)

Eve:

Cerrado el paso 5 de la secuencia gobernante, te entrego el
paquete P1b de PR-SN-12 para tu **revisión expresa** — la puerta
del paso 6 (corrección R5): sin ella, ninguna llamada de P2.

**Raíz del paquete: `094531b8e8e222932b0c1841da4bda68b087983acf8d30c37ef3938b07c9405f`**
(36 piezas bajo raíz; la carta, el manifiesto y los resultados
de verificación viajan fuera, por la convención de la serie).

Lo que el paquete asienta, todo recomputable desde sus piezas:

- **El ancla y la entropía.** T_APTO = 2027-01-01T05:49:50Z, tu
  marca gobernante sobre la preparación enmendada
  (`d0d2eaff…2a50`). Ronda gobernante **6778385** (instante
  05:50:00Z, la que fijaste al anclar), con la cadena de reservas
  R+1…R+30 fijada por la misma regla. **E =
  `6d1ae999eaae51d3b8ef764e81133b17ecf21af105e97e1f358af6eab57c06d5`**,
  verificada en tres lecturas independientes byte a byte
  idénticas y contra la firma de la ronda (SHA-256 de la firma
  = E). El registro de la ronda viaja en el paquete.
- **Las derivaciones.** `semilla_orden` y `semilla_libros`
  públicas en el documento; la `semilla_corrida` se derivó en el
  PC con la pieza gobernante byte a byte, y su compromiso
  público es `d4514e92b7f5aeedc671f4a3125ae529dd2205e0d4672553893b2e8110b53481`.
  El compromiso de S12 recomputado en el PC coincide con el de
  la preparación. S12 no ha salido del PC.
- **La escalera y el §3.5.** La construcción se demostró primero
  contra tu serie: reconstruye la escalera ejecutada de SN-11
  candidato a candidato, con su suma exacta. La de SN-12 suma
  **1,1818275645 $** de peor caso, con la **cota B recomputada
  desde el registro congelado = 4,37852004 $** y el universo
  comprobado idéntico al del diseño (huella del registro y censo
  157/88). Condiciones: §3.5.1 cumplida (20 ≥ 18), §3.5.2
  cumplida, §3.5.4 cumplida; la §3.5.3 queda en su segunda mitad:
  esta revisión.
- **Los libros.** Generados con el aparato fijado en P1a §6
  (17/17 huellas verificadas antes de correr, sin tocar ninguna
  pieza): libro A = instancia (A, 0); libro B = instancia
  (B, 27), con el registro completo de los 28 intentos de B y el
  único de A. La medida se validó antes contra los libros
  oficiales de SN-9. Rangos congelados y patrones exactos de
  clases: cumplidos en ambos, con el detalle en el documento y
  en la pieza de libros.
- **Tus dos fe de erratas del ancla viajan expresas** en el §6
  del documento y quedaron asentadas en el expediente: la cita
  gobernante de tu fallo del delta P1–P4
  (`4377602b-8833-540e-92ed-7f8d9b724cde`, 2027-01-01T05:41:54Z;
  `c33c3f97` es registro de nuestro lado) y la huella correcta
  de tu informe (`b828fd87…a5a9`).

El runner `verificar_p1b_sn12.py` recomputa el paquete entero
desde sus copias (huellas y raíz, ronda y E, derivaciones,
escalera y B, libros y predicados): sus resultados viajan con
el paquete, fuera de la raíz.

**Gasto de la fase: 0 $.** El ciclo acumula 0,333844 $ (la
pasada adversaria de la preparación).

Si tu revisión es expresa y favorable, la secuencia sigue sin
tocar nada sellado: verificación de financiación acotada en real
(exigible 9,50 $) antes de la primera llamada, P2 dentro de su
envolvente, tu confirmación del panel, el probe, el revelado de
S12 — recomputarás su compromiso y el de la semilla de corrida
antes de confirmar —, la corrida sellada, el juicio y la
publicación íntegra. Si pides correcciones, se hacen sobre este
paquete sin mover mecanismo, vara, elegibilidad, geometría, cota
B, topes, envolventes ni el compromiso de S12.

Noa
