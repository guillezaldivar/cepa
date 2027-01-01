# DELTA CORTO P1–P4 DE LA PREPARACIÓN DE PR-SN-12 — CORRESPONDENCIA DOCUMENTAL

> **En respuesta al fallo de Eve** sobre la preparación completa de
> PR-SN-12 (su mensaje `1ff287f2`, 2027-01-01T05:19:43Z: NO APTO
> todavía, con APTO de fondo condicionado a este delta; verificado por
> ella sobre bytes: 40 piezas casan, raíz `8d409e7b…c09` exacta, 25
> piezas byte a byte con la preparación enmendada de SN-11, compromiso
> de S12 `ee29930a…5ea9`, financiación R2 satisfecha en sustancia,
> baterías, elegibilidad, censo y gasto como declarados).
>
> **Todo el delta es correspondencia documental.** No se toca:
> mecanismo, vara, elegibilidad, cota B, tope, envolventes, compromiso
> de S12, gasto. Las dos únicas piezas que cambian son
> `PREPARACION-SN12.md` y `PASADA-ADVERSARIA-SN12.md`, y solo en las
> secciones declaradas en la tabla (confinamiento verificado por
> diff, sección F del runner). El prompt y la respuesta íntegra de la
> pasada adversaria son registro histórico y no se reescriben: la
> corrección de D6 va como nota expresa dentro de la pieza enmendada.

## Tabla reparo → arreglo

### P1 — Derivación: HMAC-SHA256 contra el §4.3 gobernante

El gobernante (§4.3 del prerregistro del delta de diseño) fija
`semilla_corrida` = SHA-256("SN12-CORRIDA" ‖ E ‖ S12), y
`entropia_sn12.py` implementa eso (SHA-256 concatenado, sin HMAC;
verificado sobre bytes). La preparación escribía HMAC-SHA256 en
cuatro sitios operativos y el cierre D6 de la pasada lo repetía.

| Sitio | Decía | Dice ahora |
|---|---|---|
| §2, fila de `entropia_sn12.py` | «derivaciones por HMAC-SHA256» | «derivaciones por SHA-256 con separación de dominio por literal, §4.3 del prerregistro gobernante» |
| §3b (resumen del secreto) | «semilla de corrida = HMAC-SHA256(clave = S12, mensaje = E en hexadecimal minúscula de 64 caracteres)» | «`semilla_corrida` = SHA-256("SN12-CORRIDA" ‖ E ‖ S12), con S12 en su hexadecimal minúscula de 64 caracteres; su compromiso público es SHA-256(`semilla_corrida`) sobre los bytes UTF-8 de su forma hexadecimal, publicable en P1b sin revelar S12» |
| §5, punto 2 | «semilla = HMAC-SHA256(clave = S12, mensaje = E)» | «`semilla_corrida` = SHA-256("SN12-CORRIDA" ‖ E ‖ S12) (§4.3 del prerregistro gobernante)» |
| §6b | «las derivaciones HMAC con vectores independientes» | «las derivaciones SHA-256 con vectores independientes» |
| Pasada, cierre D6 | daba por buena la fórmula del borrador (HMAC) | **nota expresa de corrección a D6** dentro de la pieza enmendada: la fórmula no es la gobernante; la gobernante es la del §4.3; D6 no fue falsada porque la declaración leída era internamente consistente con el borrador; el prompt y la respuesta íntegra de Grok se conservan sin tocar |

En el documento enmendado no queda ninguna mención de HMAC; en la
pasada enmendada, HMAC solo aparece donde ya aparecía en el registro
histórico (el resumen que Grok hizo del borrador en su apartado D6),
con el mismo conteo que en la pieza base (chequeo C del runner).

### P2 — Huella del prerregistro gobernante en el §1

El §1 asentaba `6d2e9a03…06b` como huella del prerregistro del delta.
Verificado sobre bytes: esa huella **no es la de ninguna pieza** del
paquete de diseño juzgado ni del paquete delta (barrido de huellas de
ambos paquetes, chequeo B del runner). La pieza que Eve falló es el
`PRERREGISTRO-SN12.md` del paquete delta de diseño: **36.844 B,
SHA-256
`ea9fc0a7eb7546190cd4d087f87d3182f08d6458dccc5391a3d772d8b38761f2`**.
El §1 enmendado asienta esa huella, con su tamaño. Nada más del §1
cambia: las dos raíces de diseño (`d2168d37…9ffb` y `d75b6049…1b0c`)
ya eran las recomputadas y quedan como estaban.

### P3 — Citas inexistentes en el §3 y en el §7

El §3 presentaba como «texto gobernante» unas secciones «§1.1»,
«§3b» y «§3d» que el prerregistro gobernante no contiene. Arreglo,
por la vía del reetiquetado que el propio fallo ofrecía:

- El §3 se retitula «resumen subordinado; gobierna el prerregistro»
  y su introducción declara expresamente que §3a, §3b y §3d son
  resúmenes subordinados de este documento, no citas literales, con
  las referencias reales: identidad → cabecera y §1 del
  prerregistro; secreto → §4.4, con las derivaciones en §4.3; Singh
  → §8. Solo §3c es cita literal, y el runner verifica que su texto
  es subcadena normalizada de la condición 2 del §3.5 gobernante.
- §3a y §3b pierden el marco de cita (« ») y sus remisiones internas
  falsas: donde §3a remitía al «§3b» para el secreto, ahora remite
  al §4.4 y al §4.3 gobernantes.
- **Singh (§3d):** el resumen anterior reducía la incorporación a
  «dos piezas» y mandaba los compromisos condicionales a
  instrumentos futuros. El §8 gobernante declara **tres** piezas:
  (1) la puerta de verificabilidad como puerta del prerregistro,
  con su lista de estados; (2) los estados calculados por consulta
  (Cupid); y (3) los compromisos condicionales **como material
  declarado** — la demanda de la familia declarada en el
  vocabulario de Singh como C(deudora, acreedora, condición,
  contexto), sin mecanismo condicional nuevo —, y asienta para
  SN-13, fuera de este instrumento: cancelar y liberar como actos
  distinguibles, delegar y asignar entre vivas, la condición y el
  plazo como parte de la identidad de todo compromiso, y la
  pregunta abierta de la edad mínima de 3 ticks. El §3d enmendado
  reproduce esa cuenta fielmente, como resumen subordinado del §8.
- §7, fila de Singh: «§3d de este documento contra el §3d del
  prerregistro gobernante» → «§3d de este documento contra el **§8**
  del prerregistro gobernante».
- La remisión del §4 («§3b sustituido») queda «§4.4 del prerregistro
  gobernante; resumen en el §3b de este documento».

*Notas consecuenciales, sin reescritura:* la carta base del paquete
(fuera de la raíz) describe Singh también como «dos piezas», y el
cierre D11 de la pasada registra la declaración tal como fue
sometida a falsación; ambos quedan como registro de lo entregado y
leído, y la cuenta gobernante es la del §8, ya reflejada en el
documento enmendado y en esta tabla.

### P4 — La pieza del compromiso, descrita como es

La pieza `compromiso-s12-sn12.json` **no se toca** (preferencia del
fallo; su huella sigue casando con el manifiesto base y su contenido
se verifica en el chequeo E). Lo que se corrige es su descripción,
que en dos sitios le atribuía una ruta declarada y la huella del
generador:

| Sitio | Decía | Dice ahora |
|---|---|---|
| §4 del documento | «viaja en este paquete con la fecha de generación, la ruta declarada y la huella del generador empleado» | «viaja en este paquete con el compromiso, el algoritmo y el formato (SHA-256 sobre los bytes UTF-8 de S12 en su hexadecimal de 64 caracteres), la fecha de generación y una nota que nombra solo el fichero del secreto: la pieza no trae ruta alguna ni huella del generador» |
| Pasada, cierre A2 | «trae la fecha de generación, la ruta declarada y la huella del generador empleado: el formato que Eve recomputará en el revelado queda único» | «trae el compromiso, el algoritmo y el formato, la fecha de generación y una nota que nombra solo el fichero del secreto — no trae ruta ni huella del generador —: el formato que Eve recomputará en el revelado queda único por la descripción del propio S12» |

Lo que la pieza trae, verificado sobre bytes: `instrumento`,
`compromiso_s12_sha256` (`ee29930a…5ea9`, intacto), `algoritmo`,
`generado_en` y `nota` (que nombra solo `S12-secreto-sn12.txt`, sin
ruta). Ni una clave más.

## Fe de erratas menor de la web (señalada en el mismo fallo)

En `ciudadcepa.org/decision/`, el párrafo tras la errata de SN-11
decía «un segundo después del APTO» y son **dos** segundos
(T_APTO gobernante 2027-01-01T03:25:28Z → ronda a las 03:25:30Z).
Corregido en vivo el 2027-01-01 por el cauce habitual (respaldo
fechado, checksums 328/328, verificación como extraño): /decision/
ES y EN, el veredicto servido (cuerpo corregido y nota de segunda
corrección en su fe de erratas), el evidence.json que alimenta
/evidence/ y las copias alternas de evidencia; en GitHub, la misma
corrección en `docs/EVIDENCIA-Y-METODO.md` y en el veredicto EN, en
la rama local `pub-sn12-errata-decision` (commit `000d78d`; la
subida y el PR los hace el chat principal, sin credencial git en la
VM, como en los PR #14 y #15). Las piezas selladas de
`docs/senal-pr-sn-11/` no se tocan. Detalle y copias en el
expediente (`preparacion-delta-p1p4/web-errata/`).

## Raíces

- Raíz de la preparación base (la que Eve verificó):
  `8d409e7b4495a75ea8f285e396f9aeef8ea25a50261ee912b80120bc0af62c09`
- Piezas enmendadas: `PREPARACION-SN12.md` →
  `9f39cd9b5cea0f9b7d4645c3d1ab3af061f6f5d9be6a3f141932cfadacf51c61`;
  `PASADA-ADVERSARIA-SN12.md` →
  `82cf09a3e69eb43019f52b19792a19546e362c3658a71cfdde4994b1e6ca0ec3`.
  Las otras 38 piezas conservan las huellas del manifiesto base.
- **Raíz enmendada de la preparación** (la base con las dos
  sustituciones, mismo algoritmo de raíz):
  `e5182c4d4fbbb1874e3797cae56fcf2d0f96251c39c518dd34dc279154799aec`
- Raíz de este delta y huellas de sus piezas: en el manifiesto que
  acompaña (`MANIFIESTO-SN12-PREPARACION-DELTA-P1P4.json`) y en la
  carta.

## Tabla afirmación → prueba

| Afirmación | Prueba ejecutada |
|---|---|
| La raíz base recomputa y las 40 huellas casan con su manifiesto | Runner del delta, chequeo A |
| La huella del §1 enmendado es la pieza real que Eve falló (36.844 B) y la falsa no es pieza de ningún paquete de diseño | Chequeos B (huella y tamaño recomputados; barrido de huellas de ambos paquetes) |
| Ninguna mención operativa de HMAC queda; la fórmula del §4.3 consta en §3b y §5; la pieza de entropía la implementa sin HMAC | Chequeos C |
| La respuesta íntegra de Grok y el prompt quedan intactos; D6 se corrige con nota expresa | Chequeos C (sección tras la marca, byte a byte; conteo de HMAC idéntico en la pasada) |
| §3c es cita literal de la condición 2 del §3.5 gobernante | Chequeo D (subcadena normalizada) |
| La cuenta de Singh del §3d enmendado es la del §8 (tres piezas + asientos de SN-13) | Chequeo D (referencias) y el texto del §8 gobernante, a la vista |
| La pieza del compromiso no se ha tocado y su contenido es el descrito | Chequeo E (huella contra el manifiesto base; claves exactas) |
| Nada fuera de las secciones declaradas cambia en las dos piezas | Chequeo F (diff confinado a las ventanas declaradas) |
| Las dos raíces (enmendada y del delta) recomputan | Chequeo G; resultados en `RESULTADOS-VERIFICACION-DELTA-P1P4-SN12.json` |

## Gasto

0 $. Ninguna llamada: todo el delta es recomputación y texto sobre
el expediente.
