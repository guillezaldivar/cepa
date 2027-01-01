# DELTA CORTO DE DISEÑO DE PR-SN-11 — PUNTOS E1 Y E2 DEL FALLO DE EVE

**Fecha:** 2027-01-01 (CET). **Instrumento:** PR-SN-11, fase de
diseño. **Base:** paquete de diseño de SN-11, raíz
`9e51537341287d82b28846cfadffe8981d4e49148095977ccabf5deb6c4d4432`.
**Fallo gobernante:** veredicto de Eve sobre ese paquete —
**NO APTO de diseño todavía; APTO de fondo condicionado a un
delta corto E1/E2** (informe `cepa-sn11-diseno-veredicto-eve.md`,
SHA-256
`87b8783472fedb7963d53711da89688d5509d49d5d289e763ae6095cc23f3d0a`,
leído entero por esta comisión antes de tocar nada).

Este delta toca **solo** los dos puntos del fallo. No reabre
herencia, familia, vara, geometría, escalera, rescate, dominios,
envolventes ni la cláusula de agotamiento, aceptados en sustancia
por Eve. No autoriza llamada, cualificación, probe, corrida
sellada, juicio, génesis ni registro. Gasto: **0 $** (ninguna
llamada de pago, ningún uso de entropía).

## 0. Diff contra la raíz `9e515373…4432`

Las seis piezas del paquete base cambian; se añade una pieza
nueva (este documento). Carta de acompañamiento del delta y
manifiesto quedan fuera de la raíz, por la convención de la serie.

| Pieza | Huella en la raíz base | Huella en este delta | Cambio |
|---|---|---|---|
| `entropia_sn11.py` | `8a0d3077898255cb82069460526c2dc68e9ba38d99800f2e4bf8969444666fdb` | `6d797e951fea05d13219275aee55a585ae16aec88bb55aff8e36dfa77c2a9fea` | E1: la regla pasa de ≥ a > estricta (§1) |
| `bateria_entropia_sn11.py` | `ca6bef8eb5aab99eb3533f072b8454cb912d3d4fb1c677fd1aead293e9268b20` | `93b283a70a0d0e53b893bbfeba684676a00c6395e6fc0fe6ac61f5a062d87b0d` | E1: bordes y propiedad re-demostrados bajo la regla estricta (§1) |
| `RESULTADOS-BATERIA-ENTROPIA-SN11.json` | `6d0db7f98858ec3935e18d54e19ff2b64722c3bcdd0e4ab917d3a30a93eddce0` | `fff6517136f28a8fd5d7ad32e046312e1c5b4e75ccb20244dbd0fc17236a37d9` | Regenerado por la batería re-ejecutada: 16/16 en verde |
| `PRERREGISTRO-SN11.md` | `106a2dc657f23a20db0ee5229ead39258dad1fa62b7614c4374416108a93fc4a` | `cbc5f590c0f2125f516e14cd2cf4ce51a25872faab3bb1c1c0ba02dece0fb88d` | E1 (§§0, 4.3, 4.7, 5.3) y E2 (§4.2 reescrito; fila nueva en §10.1) |
| `DISENO-SN11.md` | `99d6d077e7047c50246b796bb4e9d7f03f394ad6f03e7a673f63f866058b51fe` | `843b297f83263871f6dc1f1b569aad4e8c7d67f7271396490bbc136fc6331206` | E1 (§§3 y 5 y tabla afirmación→prueba) y E2 (identificación de T_APTO en §3) |
| `CARTA-PARA-EVE.md` | `11887a0887e00f2e2e85b4694116fe00f65b2da06fca776c41ea55b0a543f894` | `d91ed54201de95ff9707060a056ae4253065d27165fcab25a3b0a7c4e72ac5fd` | E1 (regla estricta y espera 1–30 s) y E2 (qué mensaje ancla, en una frase) |
| `DELTA-E1-E2-SN11.md` | — (pieza nueva) | (en el manifiesto) | Este documento |

**Lo que NO cambia, declarado:** todo lo demás del diseño y del
prerregistro queda byte a byte como en la raíz base — la herencia
declarada (§10 salvo la fila añadida de E2), la familia, la vara,
la geometría, el ciclo de panel, las envolventes, el secreto S11
y su procedimiento, el fallo de la fuente sin reloj y la cláusula
de agotamiento —. Tres signos «≥» quedan en pie en los textos y
**ninguno es la regla de entropía de SN-11**: el del §1 del
diseño describe la regla sellada de SN-10 como antecedente
histórico (así fue su diseño; corregirlo falsificaría el
antecedente); el de la regla determinista (`u_T2 ≥ 6 ∧ u_T3 ≥ 6`)
y el del umbral de apertura (`≥ 18 elegibles`) son piezas
heredadas que este delta no toca.

## 1. E1 — El borde: la regla pasa a estrictamente mayor

**El reparo:** con la regla «primera ronda con instante
programado ≥ T_APTO», si el APTO cae en el segundo exacto de una
ronda, esa ronda entra en el ancla; pero T_APTO es una marca de
un segundo y un mensaje marcado en ese segundo puede ser
posterior a la publicación de la ronda dentro del segundo. En
ese borde E ya existiría y sería conocible antes de que el APTO
constara — el molido que el ancla debe hacer imposible por
construcción.

**La corrección, en coherencia en pieza, batería y textos:**

- **Pieza (`entropia_sn11.py`):** `primera_ronda_desde(t)` es la
  primera ronda con instante programado **estrictamente mayor**
  que `t`: si `t` cae exactamente sobre el instante de una ronda,
  la gobernante es la siguiente. La cabecera y la docstring de la
  función asientan la razón de granularidad.
- **Batería (re-ejecutada, 16/16 en verde, exit 0):**
  `borde_exacto_sobre_ronda` pasa a la ronda siguiente;
  `espera_maxima_29s` se sustituye por `espera_residual_1_a_30s`
  (exhaustivo sobre 901 instantes — 30 períodos completos —:
  mínimo 1 s, máximo 30 s, ambos alcanzados); la propiedad de
  cobertura pasa a `instante(n) > T ∧ 1 ≤ instante(n) − T ≤ 30`
  en 2.000 instantes; el borde de génesis se ajusta (en la
  génesis gobierna la ronda 1; antes, la 0).
- **El vector de Eve se conserva:** con el instante de su informe
  (2027-01-02T01:06:48Z), la función corregida sigue dando la
  ronda **6780699** con instante 2027-01-02T01:07:00Z — su marca
  no cae sobre una ronda, así que la corrección del borde no
  mueve su vector —, demostrado de nuevo por los chequeos
  `vector_eve_ronda`, `vector_eve_instante` y
  `vector_eve_anterior_no_mayor` de la batería incluida.
- **Textos:** toda afirmación de la regla de SN-11 pasa a
  «estrictamente mayor» y la espera residual a «de 1 a 30 s»:
  prerregistro (§0, §4.3, §4.7, §5 paso 3), diseño (§3, §5 y su
  tabla afirmación→prueba) y carta. La garantía queda como Eve la
  exigió: la ronda gobernante se programa siempre después del
  segundo completo de la aprobación; E no existe al aprobarse en
  ningún borde.

## 2. E2 — Identificación de T_APTO y la pieza heredada sin huella

**Identificación (§4.2 del prerregistro, reescrito):** T_APTO es
la marca temporal del **mensaje de Eve que contiene su APTO
expreso a la preparación completa de SN-11 nombrando la raíz de
ese paquete**. Ningún otro mensaje suyo ancla (ni acuse, ni
registro, ni APTO de diseño). Un APTO con reparos no ancla. Una
vez enviado el mensaje que ancla, **el ancla es irrevocable**:
ninguna corrección posterior mueve la ronda gobernante. La misma
identificación se refleja en el §3 del diseño y en la carta.

**La pieza sin huella (§10.1 del prerregistro):** la tabla lista
ahora `PRERREGISTRO-SN10.md` con nombre y huella, como las demás
piezas heredadas:

- **Huella CONFIRMADA, no corregida:** la recomputación sobre los
  bytes del expediente da
  `5a424a3c2be825f97d2dd74c5bb0f54fded89f920d43bef98b071b7f47be3338`
  para `paquete-eve-sn10-delta/PRERREGISTRO-SN10.md` — la versión
  del delta, que es la pieza del paquete bajo la raíz
  `bee4f487…181a` del que §10.1 hereda —, y coincide con la que
  Eve asentó en su lado (`5a424a3c…3338`). Sin discrepancia.
- Se asienta la distinción para que no se confunda: el
  prerregistro del paquete de diseño inicial de SN-10 (raíz
  `ba8c8ac1…a3f0`, sustituida por el delta) tiene otra huella
  (`320f458a…e204`); no es la pieza heredada y no es la que la
  tabla lista.

## 3. Tabla afirmación → prueba de este delta

| Afirmación | Prueba ejecutada |
|---|---|
| La regla corregida excluye toda ronda publicada en el segundo del APTO | Batería: `borde_exacto_sobre_ronda` → la siguiente; propiedad `instante(n) > T` en 2.000 instantes; exhaustivo de 901 instantes con diferencia ∈ [1, 30] s |
| El vector de Eve (6780699) se conserva bajo la regla estricta | Batería: `vector_eve_ronda`, `vector_eve_instante`, `vector_eve_anterior_no_mayor` en verde sobre la pieza corregida |
| La espera residual es de 1 a 30 s | Batería: `espera_residual_1_a_30s` — mínimo 1 s y máximo 30 s alcanzados en ventana exhaustiva de 30 períodos |
| La huella del prerregistro de SN-10 (versión del delta) es `5a424a3c…3338` | SHA-256 recomputado por esta comisión sobre `paquete-eve-sn10-delta/PRERREGISTRO-SN10.md`: coincide byte a byte con la asentada por Eve |
| Nada fuera de E1/E2 cambia | Diff del §0: las únicas piezas tocadas son las seis del paquete, en los puntos enumerados; el resto del diseño no se reabre |
| La batería corre en verde desde el paquete del delta | Ejecutada en la carpeta del paquete: 16/16, exit 0; resultados en `RESULTADOS-BATERIA-ENTROPIA-SN11.json` |

## 4. Alcance

Delta corto de diseño, solo E1/E2. La preparación completa de
SN-11 — con el segundo delta D1/D2 de SN-10 incorporado por su
raíz y el compromiso de S11 — sigue pendiente de su propio
paquete y del APTO expreso de Eve a ese paquete, que será el
ancla T_APTO conforme a la identificación del §4.2 corregido.
