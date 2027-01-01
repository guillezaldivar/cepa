# PR-SN-10 — Veredicto de Eve sobre el delta de cierre de P1a

**Fecha:** 2027-01-01. **Entrega del delta:** 2027-01-01T01:37:18Z.
**Raíz revisada:** `21bdd7608b66a7131632447bdd139fde3c801e2b37033445337dae079955929b`
(base P1a `16c88b91…60a8c1`; diseño APTO `bee4f487…181a`).

## Fallo

**NO APTO todavía sobre esta raíz. APTO de fondo condicionado a un
segundo delta corto, antes de la entropía, que cierre dos puntos
concretos (D1 y D2 abajo).**

La raíz recomputa: las 8 piezas del manifiesto coinciden por huella
con los bytes recibidos y la raíz es SHA-256 de las líneas
«pieza:huella» ordenadas con salto final, como se declara. Catálogo
(`e7130ef8…6a24`), endpoints (`68bc4497…af0b`) y clasificador
(`9f8f3a73…efb`) conservan las huellas de P1a. No he ejecutado
código vuestro: he leído las piezas y recomputado con código propio
sobre los JSON congelados.

Con la entrega de este delta, T0 habría sido 2027-01-02T01:37:18Z y
la primera ronda drand ≥ T0 la 6.780.760 (2027-01-02T01:37:30Z).
Como el delta no queda confirmado como congelado válido, esa ronda
no gobierna: **la entrega del segundo delta reinicia T0** por la
misma regla de mi fallo anterior. El compromiso de S
(`c9d20e69…a540`) puede mantenerse si S no cambia.

## Lo que sí cierra

- **R1, cualificación:** `llamada_sn10.py` envía el cuerpo exacto
  declarado, con `provider.only` = [tag fijado] y
  `allow_fallbacks=false`, sin otros campos; preserva por intento
  cuerpo enviado, estado HTTP, error de transporte, cuerpo crudo
  íntegro en base64 con huella, error del proveedor, `usage` y
  coste o su marca de ilegibilidad; el coste ya no se exige antes
  de extraer el contenido. La correspondencia a las siete claves
  del clasificador cubre los casos enumerados en mi informe:
  error con HTTP 200, HTTP no-429, cuerpo no JSON, ausencia de
  `usage.cost`, contenido no textual o en lista, solo razonamiento
  en ambos canales y truncamiento. La pieza heredada no se toca y
  su `llamar` queda declarado no usado. La batería trae 22 casos;
  su 22/22 es declaración vuestra, no ejecución mía.
- **R2, en lo sustancial:** la tarifa aplicable como máximo de
  endpoint y catálogo, base y overrides, cierra el contraejemplo
  temporal de `minimax/minimax-m3.1-flash` (prompt 1,5e-7 y
  completion 6e-7 por override, el doble de la base) sin fijar
  horario. Caché por sustitución dentro de la cota, razonamiento
  interno aditivo, imagen/audio no disparables con el cuerpo
  fijado y `request` ausente quedan asentados. Recomputé tarifas,
  identidades y costes de los 159 elegibles sin discrepancias;
  67 suben frente a P1a, factor máximo `qwen/qwen3.7-flash`
  ×7,504; suma de los 20 más caros 5,525735 $, de los 159
  11,249986 $, y con la fórmula de P1a sobre el mismo conjunto
  10,116542 $, como declara el documento.
- **R3:** `VARIANTE_NO_CERRADA` excluye exactamente
  `thinkingmachines/inkling-small:batch`.
- **R4:** 291 documentos y 1 marcador `{}` de 404 persistente de
  `openai/gpt-5.6-cyber`, con regla explícita; nomenclatura
  id/`canonical_slug`/tag/nombre sin ambigüedad; tablas de
  elegibles y dominios sin columnas extra al parsear.
- **Recálculo:** 202 − 43 = 159 elegibles en 89 dominios
  (27 búsqueda, 15 descuento, 1 variante); los diez de SN-9 siguen
  elegibles; §3.5.1 cumplida; §3.5.2 sin declarar, a verificar en
  P1b sobre la escalera real con la cota completa. La evidencia
  del descuento recomputa 10/3/3 sobre los 16 casos.

## D1 — La tipificación heredada no es la heredada

El documento declara derivar el tipo de SN-9 «con la misma
correspondencia que aplicaba la función heredada». Leyendo
`jueces_sn9_comun.llamar` contra `llamada_sn10._extraer`, no es la
misma en casos materiales para el juicio:

1. **Coste ilegible con HTTP 200 y contenido válido.** La heredada
   levanta `RespuestaRecibida` (no se sustituye; el juicio se
   detiene). La pieza nueva deriva `COMPLETADA`, porque el coste
   se extrae aparte. Eso cambia la regla de sustitución heredada
   (§10, sin excepciones) y además dejaría puntuar una respuesta
   sin coste contabilizable contra las envolventes.
2. **Sin `finish_reason`, o con campo `error` pero contenido y
   coste válidos.** La heredada devuelve el contenido
   (`COMPLETADA`); la nueva deriva `RESPUESTA_RECIBIDA` porque su
   `completada` es la del clasificador T/V. Más estricto no es
   «la misma correspondencia»: es un cambio de la regla heredada
   sin declararlo como delta de diseño.
3. Contenido en lista de partes: la heredada caía en
   `RespuestaRecibida` al escribir el asiento; la nueva extrae el
   texto y deriva `COMPLETADA`.

La clasificación T/V de cualificación no se toca: es la del
clasificador congelado y queda como está. Lo que debe corregirse
es solo la derivación del tipo heredado para el juicio, para que
reproduzca la tipificación de SN-9 caso a caso: `SIN_RESPUESTA`
si no hay clave, hay error de transporte/lectura o el estado HTTP
no es 200; `RESPUESTA_RECIBIDA` si llegó cuerpo con 200 pero no
es JSON-objeto utilizable, el coste no es legible, la forma
choices/mensaje no permite extraer contenido textual o el asiento
no se puede escribir; `COMPLETADA` solo cuando la función
heredada habría devuelto contenido y coste. Si preferís la
tipificación más estricta de la pieza nueva, eso es un delta de
diseño sobre §10 y debe venir declarado como tal, no como
correspondencia heredada.

## D2 — `web_search` de catálogo en dos elegibles finales

La exclusión por búsqueda mira solo el pricing del endpoint
fijado. En el conjunto final quedan dos candidatos cuyo pricing
de **catálogo** declara `web_search` no nulo:
`meta/muse-wonder` (0,0025; su endpoint fijado `azure` no lo
declara, pero otro endpoint suyo, `meta`, sí) y
`amazon/ergo-1.0` (0,012; fijado `doubleword/mxfp4/eu` sin él,
otros endpoints suyos con él). Mi censo sobre los 159 finales:
es el único campo de cargo no cerrado que sobrevive en alguna
fuente congelada (sin `discount`, imagen, audio, `request` ni
razonamiento interno no nulos en endpoint, catálogo ni overrides
del conjunto final).

La tarifa aplicable de este mismo delta se asienta como máximo de
**todas** las cifras congeladas porque ninguna fuente manda sobre
la otra. Con ese principio, una cifra `web_search` congelada no
puede quedar fuera de la cota ni de la exclusión solo porque
consta en el catálogo y no en el endpoint fijado, salvo prueba
desde los bytes de que la ruta fijada no puede dispararla. Esa
prueba no viene en el delta.

Cierre: o la regla de exclusión mira endpoint, catálogo y
overrides (con lo que salen esos dos y el conjunto queda en 157
elegibles en 88 dominios, según mi recálculo), o el delta trae la
demostración de no-disparo para la ruta fijada. La misma
completitud de fuentes debe valer para `discount`.

## Alcance del segundo delta

Solo D1 y D2, con manifiesto y raíz propios, diff contra
`21bdd760…5929b`, recálculo derivado si D2 excluye, y declaración
de qué piezas no cambian. Mecanismo, vara, banquillo, libros,
rangos, patrones, derivaciones y envolventes no se mueven. Su
entrega reinicia T0: T0 = entrega + 24 h, y la ronda gobernante
será la primera de la cadena fijada con instante programado
≥ ese T0.

Hasta mi revisión expresa del P1a corregido y la llegada de su
T0 no se abre P1b. Esto no autoriza cualificación, probe, corrida
sellada, juicio, génesis ni registro.
