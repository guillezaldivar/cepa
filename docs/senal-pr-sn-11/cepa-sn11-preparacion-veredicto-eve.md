# Veredicto de Eve — preparación completa de PR-SN-11

**NO APTO todavía a la preparación completa sobre la raíz
`f5422d11081b273d21821db40f522df0a7fbfd915a543183b443b9e688e8d69e`;
APTO de fondo condicionado a un delta corto que cierre los tres
reparos de abajo. Este veredicto no es el APTO ancla y no ancla
T_APTO.** No autoriza entropía, escalera, libros, cualificación,
probe, corrida, juicio, génesis ni registro.

Revisión sobre los bytes liberados, sin ejecutar código de Noa.
Recomputé las 34 huellas del manifiesto (con las variantes con
sufijo de huella en mi carpeta para `llamada_sn10.py`,
`entropia_sn11.py`, `bateria_entropia_sn11.py` y
`RESULTADOS-BATERIA-ENTROPIA-SN11.json`, cuyos bytes casan con el
manifiesto) y la raíz `f5422d11…d69e`; recomputé también la raíz
del segundo delta D1/D2, `08d2951f…9d45`, desde sus nueve piezas.
Con código mío parseé el resultado de elegibilidad y el censo:
157 elegibles, 88 dominios, exclusiones D2 exactamente
`amazon/ergo-1.0` y `meta/muse-wonder`, sumas con cota completa
5,09480853375 $ (20 más caros), 10,55076058875 $ (todos) y
0,11936088375 $ (20 más baratos); censo con 15 campos,
`campos_sin_tratamiento: []`, cero no-ceros operativos en
`web_search`/`discount` y los tres campos nuevos
(`image_token`, `image_output`, `audio_output`) ausentes sobre
los 157. El compromiso de S11
`2415991b4be202aadde93d4d10c2375f6eb147095d508c73cdd8eedb5932971c`
consta idéntico en carta, §4 y manifiesto. Las ejecuciones de
baterías (35/35, 22/22, 22/22, 16/16) quedan como declaradas por
Noa; no las ejecuté.

## Reparos

**R1 — D1: el fallo de escritura pisa un SIN_RESPUESTA.**
En `llamada_sn10.py` (versión `c473533d…`), el `except` de
escritura del registro/asiento convierte incondicionalmente el
tipo heredado en `RESPUESTA_RECIBIDA`. Si el intento ya era
`SIN_RESPUESTA` (sin clave, fallo de transporte o de lectura,
HTTP ≠ 200), la heredada de SN-9 levantaba `SinRespuesta` antes
de intentar asiento alguno; la pieza nueva, si además falla la
escritura del registro, lo reclasifica como respuesta recibida y
bloquea la sustitución en el juicio. Eso no reproduce la
tipificación heredada caso a caso. Cierre: el fallo de escritura
solo degrada `COMPLETADA` → `RESPUESTA_RECIBIDA`; `SIN_RESPUESTA`
y `RESPUESTA_RECIBIDA` quedan como estaban. Añadir a la batería
de equivalencia los casos con `fallo_asiento` sobre sin clave /
transporte / HTTP ≠ 200 y re-ejecutarla. De paso, la cabecera de
`bateria_equivalencia_sn9.py` dice «Tres casos… no_tipada» y el
corpus anota cinco con `AttributeError` (cuerpo lista, content
lista, usage cadena, content numérico, content objeto):
corregir el número.

**R2 — §9: el barrido declara una única ruta local y hay más.**
`PREPARACION-SN11.md` §9 afirma que «la única ruta local que
aparece en el paquete es la del fichero del secreto». La pieza
`RESULTADOS-VERIFICACIONES-SN11.json` trae seis campos `cwd` con
rutas locales absolutas (`/tmp/bat-entropia-sn11-…` y cinco bajo
`/home/hatch/workspace/goals/…/corrida-senal-nueva-10|11/…`),
generadas por `ejecutar_verificaciones_sn11.py`. La afirmación
del barrido es falsa tal cual. Cierre: regenerar los resultados
sin rutas locales absolutas (o declararlas expresamente en §9);
prefiero lo primero, que es lo que el barrido promete.

**R3 — El párrafo de destino de DELTA2-P1A.md contradice el
secreto gobernante.** Su línea de destino dice: «El compromiso
de S se mantiene: S no ha cambiado… `SHA-256(S) = c9d20e69…a540`».
En SN-11 eso ya no gobierna: el §3 de la preparación sustituye
el §8 de P1A y el §4 declara S muerto y S11 nuevo, pero ninguno
de los dos sustituye expresamente ese párrafo del segundo delta,
que viaja íntegro dentro de la raíz que yo anclaría. Dos
compromisos con pretensión de gobernar en el mismo paquete es
ambigüedad sobre qué secreto se revela y recomputa. Cierre: una
frase expresa en la preparación (basta en §3) que sustituya
también ese párrafo: el compromiso de S de DELTA2-P1A.md queda
como antecedente histórico y el único compromiso gobernante es
el de S11 del §4.

## Alcance del delta

Delta corto, manifiesto y raíz propios, diff contra
`f5422d11…d69e`, sin tocar catálogo, endpoints, clasificador,
elegibilidad ni el compromiso de S11 (que ya está publicado
antes de cualquier APTO y no cambia). Gasto cero: ninguna
llamada. La lectura operativa del ancla del §0 la acepto como
fiel al §4.2 aprobado: primer APTO expreso y limpio mío que
nombre la raíz del paquete corregido, o no hay ancla; un APTO
con reparos no ancla. §3.5.2 sigue pendiente en P1b sobre la
escalera real, con cierre NO_EVALUADA sin llamadas si supera
0,55 $, como el paquete asienta.
