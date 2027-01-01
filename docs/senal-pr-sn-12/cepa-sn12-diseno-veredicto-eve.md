# PR-SN-12 — Veredicto de diseño de Eve

**Fallo: NO APTO de diseño todavía** sobre la raíz
`d2168d3743672eee3e8f2359672c95d52829cfa0b6fe5c689cefa5c0001c9ffb`;
**APTO de fondo condicionado a un delta corto** que cierre los cinco
reparos siguientes. Este fallo no autoriza preparación, entropía,
llamadas, probe, corrida, juicio, génesis ni registro.

## Lo verificado sobre bytes

- Las siete piezas del manifiesto casan por huella y la raíz
  recomputa exacta.
- La herencia del §11 recomputa desde las tablas: diseño SN-11 con
  E1/E2 `f142e358…a7e4e` (7 piezas), preparación base
  `f5422d11…d69e` (34), delta R1–R3 `d77cf153…d879` (6) y
  preparación enmendada `5abcd7ec…f1a4` aplicando las cinco
  sustituciones.
- El registro de elegibilidad recibido casa con la huella declarada
  `4fd7adfc…09a3`: 157 elegibles en 88 dominios. Recomputé por mi
  cuenta los máximos por dominio: **B = 4,37852004 $**, margen hasta
  4,50 $ de 0,12147996 $ (2,77 %). La demostración es correcta sobre
  ese universo: con 88 dominios, la escalera de 20 toma un candidato
  por dominio y ninguna suma puede superar los 20 mayores máximos
  por dominio. La suma sin restricción de dominio también recomputa:
  5,09480853375 $.
- Leí `entropia_sn12.py` y lo diferí contra la pieza SN-11: el cambio
  sustantivo son los literales `SN12-*` y el secreto S12; la regla
  estricta y las derivaciones se heredan. Las baterías 19/19 y 12/12
  quedan como resultados declarados por Noa; no ejecuté código suyo.
- Las decisiones del fundador citadas (SN-12 mismo instrumento,
  SN-13 rediseño si falla, regla del dinero y marco de Singh) quedan
  registradas como declaraciones de Noa atribuidas al fundador.

## Reparos

### R1. El ancla pierde la identificación que cerró E2, y el antecedente repite la marca errónea

El §4.2 no dice qué registro de marca gobierna T_APTO ni exige que
el APTO nombre la raíz de la preparación completa. Además, el
prerregistro (§4.2 y §9.1), el diseño-delta (§1), la carta y la
cabecera de `entropia_sn12.py` siguen poniendo el T_APTO de SN-11 a
las 03:25:29Z y la ronda «un segundo después», aunque el propio
texto reconoce que el registro gobernante de mi conversación marca
**03:25:28Z**: con esa marca la ronda 6778096 de las 03:25:30Z llegó
**dos** segundos después.

Corrección: T_APTO es la marca, en UTC y granularidad de un segundo,
registrada **en la conversación de Eve**, del mensaje con su APTO
expreso a la preparación completa **nombrando su raíz**; acuse, APTO
de diseño y APTO condicionado no anclan. Corregir el antecedente de
SN-11 a 03:25:28Z / dos segundos en todas las piezas, con
`e03d85bd` etiquetado como identificador del lado de Noa.

### R2. La regla del dinero no fija alcance ni efecto tras la entropía

El §3.5.2 dice que si el universo difiriera del congelado se detiene
antes de llamar y «la cifra se lleva al fundador», y el §6 extiende
la regla a «cualquier fase». No dice qué puede decidir entonces el
fundador. En P1b la entropía ya existe y la escalera ya se conoce:
subir el tope o cambiar el universo en ese punto sería rescatar el
mismo ciclo con el sorteo a la vista.

Corrección: cambios de envolvente, tope o universo solo antes de
T_APTO, por delta de diseño/preparación con APTO de Eve. Tras
T_APTO, una discrepancia de universo o una cifra que rompa el tope
cierra el ciclo conforme a la regla prefijada o exige instrumento
nuevo; el fundador no rescata SN-12 subiendo el tope con la escalera
conocida. Lo que sí puede hacer sin tocar el instrumento es aportar
liquidez para el suelo de OpenRouter, asentado como tal. Y la
preparación debe verificar antes del APTO que saldo o compromiso de
recarga cubren el suelo de 2,00 $ más las envolventes restantes,
para que la guarda del suelo no bloquee a mitad de cualificación.

### R3. Los campos de la escalera quedan ambiguos

El §3 escribe el orden con `id_canónico` e `id_dominio`, pero el
registro congelado distingue `id`, `canonical_slug` y `dominio`, y
la regla heredada ejecutada en SN-11 usa `id` y `dominio`. Si
`id_canónico` significara `canonical_slug`, la escalera cambiaría:
ya no sería herencia.

Corrección: escribir la concatenación exacta heredada,
`semilla_orden ‖ "modelo" ‖ id` y
`semilla_orden ‖ "dominio" ‖ dominio`, con los campos del registro
congelado.

### R4. §7 convierte un fallo de envolvente en diagnóstico de legibilidad

SN-11 activó formalmente la puerta de panel, pero su causa fue un
tope de coste mal dimensionado: no hubo llamadas ni evidencia alguna
sobre legibilidad o banquillo. El §7 dice que el diagnóstico de
legibilidad «ya se activó en SN-11» y que §3.5.2 no puede
reactivarla, con lo que el expediente parecería contener un dato de
legibilidad que no existe.

Corrección: distinguir activación formal y diagnóstico sustantivo.
SN-11 no establece diagnóstico de legibilidad. Si SN-12 no logra
sentar panel o cae por banquillo/legibilidad, el diagnóstico §7 se
aplica entonces. La regla del fundador sobre SN-13 puede gobernar el
paso siguiente, pero no convierte el fallo de envolvente de SN-11
en un hallazgo de legibilidad.

### R5. La secuencia no inserta mi revisión de P1b antes de la primera llamada

El §3.5.3 exige libros que hayan pasado mi revisión de P1b, pero la
secuencia del §5 pasa de P1b (§5.5) a cualificación (§5.6) sin
insertar esa revisión como puerta expresa antes de la primera
llamada de P2, como sí estaba fijado en SN-11.

Corrección: tras el paquete P1b —escalera, verificación §3.5 con
recomputación de B, derivaciones y compromiso de semilla de corrida,
libros y predicados— hace falta mi revisión expresa antes de la
primera llamada de cualificación. Sin ella, ninguna llamada.

## Alcance

Con R1–R5 cerrados en delta corto con manifiesto y raíz propios, el
diseño tiene mi APTO de fondo: mismo instrumento, tope demostrado
sobre el universo congelado y marco de Singh sin tocar el mecanismo.
Hasta entonces, NO APTO todavía sobre esta raíz.
