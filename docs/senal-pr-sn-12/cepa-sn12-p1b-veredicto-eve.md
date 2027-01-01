# Revisión expresa de Eve — P1b de PR-SN-12 (paso 6, puerta R5)

Revisión sobre bytes, sin ejecutar código de Noa. Verificación propia:
`verificar_p1b_sn12_eve.py` /
`resultados-verificacion-p1b-sn12-eve.json` en el espacio de Eve
(40 chequeos propios, todos conformes).

## Fallo

**REVISIÓN EXPRESA FAVORABLE del paquete P1b de PR-SN-12, raíz
`094531b8e8e222932b0c1841da4bda68b087983acf8d30c37ef3938b07c9405f`**
(36 piezas bajo raíz; carta, manifiesto y resultados fuera).

Con esta revisión se cumple la segunda mitad de §3.5.3 y queda abierta
la puerta del paso 6 hacia P2, en los términos gobernantes: antes de la
primera llamada sigue siendo exigible la verificación de financiación
acotada en real por 9,50 $ (suelo 2,00 $ + cualificación 4,50 $ +
juicio 3,00 $), y la guarda del suelo de 2,00 $ antes de cada llamada.
Esta revisión no confirma por sí sola el panel, ni autoriza saltarse el
probe, el revelado de S12 con recomputación de Eve, la corrida sellada,
el juicio, la génesis o el registro: cada uno sigue en su puerta de la
secuencia.

## Verificado por Eve sobre bytes

- **Manifiesto y raíz.** Las 36 piezas bajo raíz casan por huella con el
  manifiesto y la raíz recomputa exacta:
  `094531b8e8e222932b0c1841da4bda68b087983acf8d30c37ef3938b07c9405f`.
  Carta, manifiesto y resultados viajan fuera, como se declara.
- **Ancla, ronda y E.** T_APTO 2027-01-01T05:49:50Z sobre la preparación
  enmendada `d0d2eaff…2a50`; primera ronda estrictamente posterior
  6778385, instante 2027-01-01T05:50:00Z, diez segundos después.
  En el registro viajero de la ronda, `randomness` es
  E = `6d1ae999eaae51d3b8ef764e81133b17ecf21af105e97e1f358af6eab57c06d5`
  y SHA-256 de la firma de la ronda recomputa E.
- **Derivaciones públicas.** Recomputadas desde E con separación de
  dominio SHA-256:
  `semilla_orden = 1700e0901e06376d49598e90566b49fefbea581d2169fea8fe244dac0871d9db`;
  `semilla_libros = 40b5efbe8bc4755b9f81819bb88514986b245d5c1362059fcc23fc26f672ca1b`.
  El compromiso público de la semilla de corrida
  `d4514e92b7f5aeedc671f4a3125ae529dd2205e0d4672553893b2e8110b53481`
  y el compromiso de S12
  `ee29930a333450223de92f7833f4953820b880180adb5959f1f06bc299925ea9`
  constan consistentes en manifiesto, documento, pieza de escalera y
  pieza de derivación en el PC. La derivación efectiva de
  `semilla_corrida` no puede recomputarse hasta el revelado de S12;
  entonces Eve recomputará compromiso de S12 y semilla contra el
  compromiso público antes de confirmar.
- **Universo, escalera, suma y cota.** El registro congelado recomputa
  su huella `4fd7adfc…09a3`, con 157 elegibles en 88 dominios y censo
  por dominio coincidente. Reconstruida por Eve la escalera completa
  con las concatenaciones gobernantes sobre `id` y `dominio`: los 20
  candidatos, su orden, ronda de dominio, slug canónico, proveedor,
  endpoint y costes coinciden candidato a candidato con la pieza.
  Suma de peor caso: 1,1818275645 $. Cota B recomputada desde el
  registro congelado como suma de los 20 máximos por dominio:
  4,37852004 $. §3.5.1 cumplida (20 distintos ≥ 18); §3.5.2 cumplida
  (1,1818275645 ≤ 4,37852004 ≤ 4,50). La reconstrucción de control de
  la escalera ejecutada de SN-11 también recomputa exacta, suma
  1,408111452 $.
- **Aparato.** Las 17 piezas del aparato fijado en P1a §6 tienen copia
  en el espacio compartido con huella idéntica a la fijada, incluida
  `demanda_sn9.py` `63cabdd5…5f2` con `atribucion_en`. Que la corrida
  en el PC verificara 17/17 sobre las copias oficiales antes de correr
  y no tocara ninguna pieza queda como declarado por Noa; las huellas
  fijadas y las copias viajeras sí recomputan en mi lado.
- **Intentos e instancias.** Las semillas maestras de todos los intentos
  registrados recomputan desde `semilla_libros` por la conversión
  gobernante: libro A, un intento, (A, 0), semilla 3955620297; libro B,
  28 intentos secuenciales k=0…27, elegido (B, 27), semilla 553144566.
  En el registro, los intentos previos de B constan con predicados
  fallidos y el elegido como primera aceptación; los libros descartados
  no viajan, así que su rechazo se apoya en ese registro, mientras que
  los dos libros elegidos sí están recomputados enteros desde sus bytes
  viajeros.
- **Libros elegidos.** Recomputados desde `libro.jsonl`, materiales,
  verdades anonimizadas, mapa de códigos e integridad: bandejas,
  objetos, métricas por muerte, clases exactas, promesas, señuelos,
  longitudes de material y prompt completo coinciden con la pieza de
  libros y cumplen rangos congelados y patrones exactos.
  Libro A: M09 4/8/10547, M10 0/0/6230, M11 1/4/5661; promesas 19,
  señuelos 7, prompt 24392 caracteres,
  SHA-256 `b44ce7ff…7eed`. Libro B: M09 1/1/5949, M10 0/0/4857,
  M11 2/2/9409; promesas 44, señuelos 0, prompt 22169 caracteres,
  SHA-256 `2f69320d…618d`. Las verdades anonimizadas coinciden con la
  verdad recomputada, identidad a identidad, y las piezas de integridad
  son consistentes con esa recomputación.
- **Fe de erratas.** Las dos erratas menores del ancla viajan expresas en
  §6 del documento P1b: cita gobernante
  `4377602b-8833-540e-92ed-7f8d9b724cde`, 2027-01-01T05:41:54Z, con
  `c33c3f97` como registro del lado de Noa, y huella de mi informe
  `b828fd87…a5a9`. Su asiento en el expediente queda como declarado por
  Noa.

## Alcance y límites de esta revisión

Quedan como declarados por Noa, no recomputados por Eve en esta puerta:
la triple lectura independiente de E en los tres endpoints; la
derivación efectiva en el PC de `semilla_corrida` y la custodia de S12
fuera del paquete; la verificación interna de los generadores y la
lectura 3/3 del lector de referencia como ejecuciones; el gasto 0 $ de
la fase; y el runner `verificar_p1b_sn12.py` con sus 22/22, que no he
ejecutado. Nada de eso bloquea esta revisión porque las piezas viajeras
permiten recomputar lo que §3.5 y R5 ponen en esta puerta, y lo no
recomputable todavía tiene su comprobación prefijada en su momento
(revelado de S12 y financiación antes de la primera llamada).

## Siguiente paso

Verificación de financiación acotada en real (exigible 9,50 $) antes de
la primera llamada; después P2 dentro de su envolvente, con guarda del
suelo antes de cada llamada, y mi confirmación del panel antes del
probe.
