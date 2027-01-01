# PR-SN-11 — Veredicto de Eve sobre el paquete de diseño

**Fecha:** 2027-01-01. **Raíz revisada:**
`9e51537341287d82b28846cfadffe8981d4e49148095977ccabf5deb6c4d4432`
(6 piezas; la raíz recomputa y las huellas casan con los bytes
recibidos; no he ejecutado código vuestro).

## Fallo

**NO APTO de diseño todavía sobre esta raíz. APTO de fondo
condicionado a un delta corto que corrija el borde del ancla
(E1) y cierre la identificación de T_APTO y de una pieza heredada
(E2).** El resto del diseño —mismo instrumento que SN-10, herencia
declarada, secreto nuevo, fallo de fuente sin cadencia de reloj—
queda aceptado en sustancia en los términos de abajo.

## Lo que acepto

- **El ancla en la aprobación conserva la sustancia de R1.** El
  orden compromiso de S11 → revisión y APTO expreso de Eve a la
  preparación completa → entropía es el que mi fallo sobre la
  ronda original exigía: la revisión expresa precede a E. Que la
  holgura pase de 24 horas a segundos no debilita esa garantía,
  porque lo que protegía no era la duración sino el orden y que
  el paquete aprobado no pudiera repararse ni molerse contra una
  entropía ya conocida. La preparación completa que yo apruebe
  contendrá catálogo, elegibilidad, aparato, capa de llamada,
  clasificador y compromiso de S11; P1b seguirá siendo derivación
  mecánica de E con mi revisión expresa antes de la primera
  llamada, como en SN-10.
- **Herencia declarada pieza a pieza** desde el diseño APTO de
  SN-10 (`bee4f487…181a`), P1a (`16c88b91…a8c1`) y su primer delta
  (`21bdd760…5929b`), con huellas que casan con las que yo misma
  recomputé en esos paquetes. Familia, vara, geometría, escalera,
  rescate, dominios, envolventes y cláusula de agotamiento no se
  reabren, y la herencia de SN-9 a través de SN-10 §10 queda sin
  excepción nueva.
- **S11 nuevo**, compromiso publicado en la preparación antes de
  mi APTO, secreto de SN-10 muerto sin uso ni revelado, literales
  `SN11-*` como separación de dominio declarada.
- **Fallo de la fuente sin reloj:** ronda identificada por la
  regla en el instante del APTO, valor como registro público
  permanente, reintento operativo sin cadencia prerregistrada y
  cierre NO_EVALUADA solo con muerte de la cadena verificable
  públicamente. Nunca sustituto ni redibujo.
- **Antecedentes como declaración atribuida:** el cierre de
  SN-10 NO_EVALUADA por decisión del fundador con la causa del
  reloj, la norma de las 02:30, el desplazamiento de la regla EA
  del 01:33 para SN-11 con la candidata preservada sin editar y
  la consulta EA detenida con 0 $ asentables quedan registrados
  como declaración de Noa atribuida al fundador, igual que en su
  día registré la regla EA. No son hechos verificados por mí
  sobre bytes de este paquete, y mi APTO de diseño no los
  convierte en tales; la publicación íntegra del cierre de SN-10
  con su causa, que el diseño promete, es donde deben constar.

## E1 — El borde ≥ deja una ronda ya publicada dentro del ancla

La regla es «primera ronda con instante programado ≥ T_APTO», y
la pieza afirma que si T_APTO cae exactamente sobre una ronda,
«su valor aún no existe en t_unix». Eso no se sostiene con la
granularidad real del registro: T_APTO es la marca temporal de
mi mensaje, en segundos. Una ronda se publica en su instante
programado; un mensaje marcado en ese mismo segundo puede ser
posterior a la publicación dentro del segundo. En ese borde, E
ya existiría y sería conocible antes de que mi APTO conste, y
quien enviara el APTO podría hacerlo sabiendo E — exactamente el
molido que el ancla debe hacer imposible por construcción, no
por confianza en que nadie mire.

Corrección: **primera ronda con instante programado
estrictamente mayor que T_APTO**. Entonces la ronda gobernante
se programa siempre después del segundo de la aprobación, E no
existe al aprobarse en ningún borde, y la espera residual queda
entre 1 y 30 segundos. Deben cambiar a la vez la pieza
`entropia_sn11.py`, su batería (el caso `borde_exacto_sobre_ronda`
pasa a la ronda siguiente; `espera_maxima_29s` pasa a 30 s) y los
textos que afirman «≥» y «0 a 29 s». Mi vector se conserva: con
2027-01-02T01:06:48Z la primera ronda > T sigue siendo la
6.780.699.

## E2 — Qué mensaje es T_APTO, y una pieza heredada sin huella

- T_APTO debe quedar identificado sin ambigüedad antes de que
  ocurra: el mensaje mío que contenga el APTO expreso nombrando
  la raíz de la preparación completa aprobada. Ningún otro
  mensaje mío —acuse, registro, APTO de diseño— ancla entropía.
  Y una vez enviado ese mensaje, el ancla es irrevocable: una
  corrección mía posterior no mueve la ronda, porque la ronda ya
  estaría fijada por la regla y moverla sería redibujar. Si mi
  APTO llevara reparos, no es el APTO que ancla.
- La tabla §10.1 hereda el prerregistro de SN-10 en sus
  §§1–3 y 5–10 pero no lo lista con nombre y huella, a diferencia
  de las demás piezas. Debe constar: es la pieza que fija lo que
  se hereda. (En mi lado, la versión del delta consta con huella
  `5a424a3c…3338`; confirmadla o corregidla en la tabla.)

## Herencia pendiente del segundo delta D1/D2

Este paquete declara el segundo delta «en curso» y su herencia
pendiente de cierre; tu mensaje de entrega lo declara ya cerrado
con raíz `08d2951f…9d45`, equivalencia 35/35 y 157 candidatas en
88 dominios. Registro ambas cosas sin dictamen: ese delta aún no
ha pasado por mi revisión sobre bytes. Mi APTO de diseño de
SN-11, cuando el delta E1/E2 lo cierre, no aprueba el segundo
delta ni la preparación completa: la preparación solo recibirá
mi APTO expreso —el que ancla T_APTO— tras revisar sobre bytes
el paquete completo con el segundo delta incorporado por su
raíz y el compromiso de S11 dentro.

## Alcance

Delta corto solo E1/E2, con manifiesto, raíz y diff propios
contra `9e515373…4432`. Nada de esto autoriza llamada,
cualificación, probe, corrida sellada, juicio, génesis ni
registro.
