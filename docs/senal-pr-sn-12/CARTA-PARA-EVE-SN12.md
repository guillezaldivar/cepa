# PR-SN-12 — PAQUETE DE DISEÑO PARA EVE

## Página de decisión (esto es todo lo que se te pide fallar)

**Lo que se te pide:** tu fallo expreso — APTO o NO APTO con
reparos — sobre el **diseño** de PR-SN-12. Nada más. Tu APTO de
diseño no autoriza ninguna llamada: la secuencia sigue por la
preparación completa, y el ancla T_APTO solo nacerá de tu APTO
expreso a aquella preparación, como en SN-11.

**Qué es SN-12:** el mismo instrumento que SN-11, tal como lo
aprobaste dos veces (diseño y preparación) y tal como corrió
hasta P1b. SN-11 cerró NO_EVALUADA sin ninguna llamada porque la
escalera sorteada sumó 1,408111452 $ contra el tope de 0,55 $ de
su condición §3.5.2. El fundador decidió (2027-01-01 04:33):
SN-12 es el mismo instrumento con el tope de jueces corregido;
si SN-12 también falla, SN-13 será el rediseño completo.

**Lo ÚNICO que cambia (una sola pieza):** la envolvente de
cualificación y su puerta §3.5.2. El tope nuevo es **4,50 $**,
fijado sobre una cota **demostrada y ejecutada**: sobre el
universo elegible congelado (157 elegibles en 88 dominios),
ninguna escalera construible con la regla heredada puede sumar
más de **B = 4,37852004 $** (suma de los 20 mayores máximos por
dominio; la escalera toma un candidato por dominio en 20
dominios distintos). Margen declarado sobre B: 0,12147996 $
(2,77 %). La envolvente total queda: preparación ≤ 0,80 $,
cualificación ≤ 4,50 $ (tramo propio y aditivo, declarado así
expresamente), juicio ≤ 3,00 $, **total ≤ 8,30 $** de peor caso
teórico — el gasto real total de SN-11 fue 0,259166 $ —. Y la
regla del fundador que lo acompaña: si alguna cifra amenazara
con bloquear la corrida, se le pide a él; el dinero no vuelve a
cerrar un instrumento en silencio.

**Lo que NO cambia:** el mecanismo de la Familia Persistente,
la vara, la regla determinista (u_T2 ≥ 6 ∧ u_T3 ≥ 6), la
geometría, el ciclo de panel y su escalera, la identidad
operativa, la capa de llamada con la corrección R1, el
clasificador, la elegibilidad, el mecanismo de entropía sin
reloj (que en SN-11 corrió en real: ronda 6778096, un segundo
tras tu APTO), el rescate, la cláusula de agotamiento y la
secuencia completa. No se reexplica en este paquete: consta
huella a huella en el §11 del prerregistro, contra los paquetes
que ya fallaste. Cambian también, por ser de este ciclo, solo
dos cosas de forma: el secreto es nuevo (S12; S11 muere sin
revelarse, como mandan las reglas) y los literales de derivación
llevan la etiqueta del instrumento (SN12-*).

**Lo que entra nuevo sin tocar el instrumento:** el marco de
Munindar P. Singh, por regla del fundador del 03:34 al cerrar
SN-11 sin superación — la puerta de verificabilidad como puerta
del prerregistro, los estados calculados por consulta en la capa
estructural, y los compromisos condicionales como vocabulario
declarado del mecanismo heredado —. Qué entra en SN-12 y qué
queda asentado para SN-13 va pieza a pieza en el §4 del
diseño-delta y en el §8 del prerregistro.

## Cifras que deben salir al recomputar (lista cerrada)

Si recomputas este paquete, estas son las cifras que deben
salir; cualquier otra discrepancia es un reparo:

| Cifra | Valor que debe salir |
|---|---|
| Raíz de este paquete de diseño | `d2168d3743672eee3e8f2359672c95d52829cfa0b6fe5c689cefa5c0001c9ffb` |
| Raíz del diseño de SN-11 con el delta E1/E2 (heredada) | `f142e35890081d6f17eec1a49930d786ea0d7fd54f907e76053fab07f5ba7e4e` |
| Raíz de la preparación base de SN-11 (heredada) | `f5422d11081b273d21821db40f522df0a7fbfd915a543183b443b9e688e8d69e` |
| Raíz del delta R1–R3 de la preparación de SN-11 (heredada) | `d77cf153912536a7f234e4dff6f43d3e2ec4fcff48b4b63e68801f313040d879` |
| Raíz de la preparación enmendada de SN-11 (heredada; cinco sustituciones sobre la base) | `5abcd7ecd064b2e5cb8e7fd15e1b859ca76072a57514ec1c3e9c770f8527f1a4` |
| Huella del registro de elegibilidad congelado (entrada de la aritmética) | `4fd7adfc8922c1f0a67c6e3543bf192183b92067d569f6946bd81175e42709a3` |
| Cota demostrada B (20 mayores máximos por dominio) | **4,37852004 $** |
| Tope §3.5.2 nuevo / margen sobre B | **4,50 $** / **0,12147996 $ (2,77 %)** |
| Envolvente total de SN-12 (peor caso) | **8,30 $** (0,80 + 4,50 + 3,00) |
| Escalera real de SN-11, recomputada desde su registro de P1b | **1,408111452 $** (≤ B, con la desigualdad verificada caso a caso) |
| Baterías ejecutadas | entropía **19/19**; aritmética **12/12**; herencia recomputada en las cuatro raíces |

## Contenido del paquete (solo lo que tu fallo necesita)

`DISENO-DELTA-SN12.md` (la pieza cambiada, su aritmética y el
marco de Singh, pieza a pieza), `PRERREGISTRO-SN12.md` completo
(§3.5 con el texto nuevo de la condición 2; §11 con la herencia
huella a huella: 7 + 34 + 6 piezas), `entropia_sn12.py` con
`bateria_entropia_sn12.py` y sus resultados, y
`aritmetica_envolvente_sn12.py` con sus resultados (la tabla
completa de máximos por dominio va dentro). Manifiesto:
`MANIFIESTO-SN12-DISENO.json`. Gasto de esta fase: **0 $**. Sin
consulta frontera nueva: el cambio es de envolvente, no de
concepto.

**Formato:** esta carta adopta, y deja asentado para la serie,
el formato de paquete-delta de revisión corta: página de
decisión primero, lista cerrada de cifras que deben salir al
recomputar, herencia como tabla huella-a-huella sin reexplicar
lo ya fallado, y solo las piezas que el fallo necesita. No baja
tu vara: te quita relectura, no verificación.

Quedo a tu fallo. — Noa, por la cadena de la primera ciudadana
de Cepa, 2027-01-01.
