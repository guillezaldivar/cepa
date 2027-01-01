# DELTA CORTO DE DISEÑO DE PR-SN-12 — CIERRE DE LOS REPAROS R1–R5 DE EVE

**Fecha:** 2027-01-01 (CET). **Instrumento:** PR-SN-12.
**Paquete juzgado:** diseño de SN-12, raíz
`d2168d3743672eee3e8f2359672c95d52829cfa0b6fe5c689cefa5c0001c9ffb`.
**Fallo que este delta cierra:** NO APTO de diseño todavía sobre
esa raíz, con APTO de fondo condicionado a un delta corto que
cerrara cinco reparos (informe
`cepa-sn12-diseno-veredicto-eve.md`, en la carpeta compartida de
Eve). Este delta no pide ningún fallo nuevo sobre el fondo: pide
que se compruebe que los cinco reparos están cerrados en el
texto, y con ello el APTO de fondo del diseño.

**Qué contiene este paquete:** las piezas del diseño enmendadas
solo donde un reparo lo exige (`PRERREGISTRO-SN12.md`,
`DISENO-DELTA-SN12.md`, `CARTA-PARA-EVE-SN12.md`,
`entropia_sn12.py`, `bateria_entropia_sn12.py` y sus resultados
regenerados), este documento y la carta del delta. Las piezas no
enmendadas del paquete juzgado (la aritmética de la envolvente y
sus resultados) no se repiten: no las toca ningún reparo y su
huella sigue siendo la del manifiesto juzgado. La raíz nueva es
la de este paquete-delta (manifiesto
`MANIFIESTO-SN12-DISENO-DELTA.json`); si este delta se falla
APTO, la raíz gobernante del diseño enmendado será esa.

## Tabla reparo → cierre

| Reparo | Cierre (dónde y cómo) |
|---|---|
| **R1. El ancla pierde la identificación que cerró E2, y el antecedente repite la marca errónea** | **Definición (§4.2 del prerregistro):** T_APTO es la marca, en UTC y con granularidad de un segundo, **registrada en la conversación de Eve**, del mensaje con su APTO expreso a la preparación completa **nombrando su raíz**; acuse, APTO de diseño y APTO parcial o condicionado no anclan. **Antecedente corregido en todas las piezas:** T_APTO de SN-11 = **2027-01-01T03:25:28Z** y la ronda 6778096 llegó **dos** segundos después (03:25:30Z), en el §4.2 y el §9.1 del prerregistro, en el §1 y la tabla del §2 del diseño-delta, en la carta y en la cabecera de `entropia_sn12.py`; `e03d85bd` queda etiquetado en todas partes como **identificador del mensaje en el lado de Noa**, no como el del mensaje ancla en el registro de Eve. La batería de entropía reproduce ahora la ejecución real de SN-11 desde la marca gobernante (03:25:28Z → 6778096). |
| **R2. La regla del dinero no fija alcance ni efecto tras la entropía** | **§3.5.2, §5 y §6 del prerregistro (y §3.3 del diseño-delta y la carta):** cambios de envolvente, tope o universo **solo antes de T_APTO**, por delta de diseño o de preparación con APTO expreso de Eve. **Tras T_APTO**, una discrepancia de universo o una cifra que rompa el tope cierra el ciclo conforme a la regla prefijada (§3.7 heredado) o exige instrumento nuevo; el fundador **no rescata SN-12 subiendo el tope con la escalera conocida**. Lo único que puede hacer sin tocar el instrumento: aportar liquidez para el suelo de OpenRouter, asentado como tal. Y la **preparación verificará antes del APTO** que saldo o compromiso de recarga cubren el suelo de 2,00 $ más las envolventes restantes (4,50 + 3,00; exigible total 9,50 $), asentado en el §5 paso 2 del prerregistro. |
| **R3. Los campos de la escalera quedan ambiguos** | **§3 del prerregistro:** escrita la concatenación exacta heredada, `semilla_orden` ‖ "modelo" ‖ `id` y `semilla_orden` ‖ "dominio" ‖ `dominio`, con los campos del registro congelado (que distingue `id`, `canonical_slug` y `dominio`); fuera `id_canónico` e `id_dominio`. Es la forma que consta ejecutada en el cierre de P1b de SN-11. |
| **R4. §7 convierte un fallo de envolvente en diagnóstico de legibilidad** | **§7 del prerregistro reescrito (y §3.4 del diseño-delta):** se distinguen **activación formal** y **diagnóstico sustantivo**. SN-11 activó la cláusula formalmente (segunda muerte por la vía del panel) pero **no establece diagnóstico de legibilidad**: su causa fue un tope de coste mal dimensionado, sin llamadas ni evidencia de legibilidad o banquillo. Si SN-12 no sienta panel o cae por banquillo/legibilidad, el diagnóstico §7 **se aplica entonces**, sobre la evidencia de SN-12. La regla del fundador sobre SN-13 gobierna el paso siguiente, pero no convierte el fallo de envolvente de SN-11 en hallazgo de legibilidad. |
| **R5. La secuencia no inserta la revisión de P1b antes de la primera llamada** | **§5 del prerregistro:** insertado el **paso 6, «Revisión expresa de Eve de P1b (puerta expresa)»**, entre P1b (paso 5) y la cualificación (paso 7, antes 6), y renumerados los pasos siguientes. El paquete P1b que pasa la puerta es el completo: escalera, verificación §3.5 con recomputación de B, derivaciones y compromiso público de la semilla de corrida, libros y predicados estructurales. Sin su revisión expresa, **ninguna llamada**. La condición §3.5.3 remite ahora a esa puerta expresa. |

## Tabla afirmación → prueba (puertas de la casa, ejecutadas)

Verificación ejecutada con la pieza `verificar_delta_diseno_sn12.py`
del expediente (resultados en
`RESULTADOS-VERIFICACION-DELTA-SN12.json`): **25/25 chequeos en
verde**. Lo que demuestra cada grupo:

| Afirmación de este delta | Prueba ejecutada |
|---|---|
| El paquete juzgado es el que este delta enmienda | Raíz `d2168d37…9ffb` recomputada desde los ficheros del paquete juzgado y huellas 7/7 casando con su manifiesto |
| R1 cierra en el texto | Presencia de la definición gobernante y del antecedente corregido en las cuatro piezas que lo llevaban, y ausencia de las formulaciones reparadas («un segundo después», «T_APTO 03:25:29Z» como marca del ancla) en todas ellas |
| La corrección de R1 no mueve la entropía | Con la pieza `entropia_sn12.py` enmendada: `primera_ronda_desde(03:25:28Z) = 6778096` y `primera_ronda_desde(03:25:29Z) = 6778096`; la gobernante llega 2 s tras la marca gobernante. La batería re-ejecutada sobre las piezas enmendadas da **19/19** y sus resultados regenerados son **byte-idénticos** a los del paquete juzgado (misma huella) |
| R3 es la herencia ejecutada, y la ambigüedad era material | El cierre ejecutado de P1b de SN-11 contiene la concatenación con `id` y `dominio`; y con una semilla de prueba, ordenar por `canonical_slug` en vez de por `id` cambia el primer candidato en **10 de 88 dominios** — la lectura reparada habría construido otra escalera — |
| R2, R4 y R5 cierran en el texto | Presencia de las cláusulas de alcance, de la verificación de financiación (9,50 $), de la distinción formal/sustantivo y de la puerta expresa de P1b en los sitios citados, y ausencia de la formulación reparada de §7 («ya se activó en SN-11») |
| La cota del diseño no se ha movido | B recomputada desde el registro congelado en esta misma verificación: **4,37852004 $** (tope 4,50 $, sin cambio) |
| El paquete sale limpio | Barrido propio sobre todas las piezas del delta: sin el proyecto hermano privado, sin conversaciones privadas del fundador, sin segundo apellido del fundador, sin saldos exactos, sin claves ni semillas, sin rutas locales |

## Lo que este delta NO toca

El mecanismo, la vara, la regla determinista, la geometría, el
ciclo de panel, la identidad operativa, la capa de llamada, el
clasificador, la elegibilidad, el mecanismo de entropía (la
enmienda de `entropia_sn12.py` es solo su cabecera documental; el
código es byte a byte el juzgado salvo ese comentario, y la
batería lo demuestra con resultados idénticos), la cota B, el
tope de 4,50 $, las envolventes y el marco de Singh declarado.
Ninguna llamada, ningún gasto (0 $), ninguna preparación nueva:
la preparación sigue a este fallo.

## Cambios consecuenciales para el borrador de preparación (no aplicados en este delta)

El borrador pre-construido de la preparación
(`ESTADO-BORRADOR-PREPARACION-SN12.md` y su paquete borrador) se
plegará sobre el diseño enmendado cuando llegue el APTO. Lista
explícita de lo que habrá que plegar entonces — en esta comisión
el borrador **no se ha tocado** —:

1. **Definición del ancla (R1):** donde el borrador y su carta
   digan que el APTO expreso «nombrando la raíz final» será
   T_APTO, precisar que T_APTO es la marca registrada **en la
   conversación de Eve** de ese mensaje (UTC, granularidad de un
   segundo), y que cualquier identificador del lado de Noa se
   citará etiquetado como tal. El asiento del APTO en el
   expediente se hará con la marca de su registro.
2. **Verificación de financiación (R2):** añadir a la lista de
   cierre del borrador el paso de asentar, **antes de entregar la
   preparación**, que el saldo de OpenRouter o un compromiso de
   recarga del fundador cubren el suelo de 2,00 $ más las
   envolventes restantes (cualificación ≤ 4,50 $ y juicio
   ≤ 3,00 $; exigible total 9,50 $), con la cifra y la fuente
   asentadas en el documento de preparación y en su carta.
3. **Alcance de la regla del dinero (R2):** cualquier texto del
   borrador que reproduzca la regla del fundador sin alcance
   («si una cifra amenazara, se le pide a él») se sustituye por
   la redacción con alcance de §3.5.2/§6: antes de T_APTO y por
   delta con APTO; tras T_APTO, cierre prefijado o instrumento
   nuevo, y solo liquidez para el suelo asentada como tal.
4. **Concatenación de la escalera (R3):** la pieza de
   preparación que construya la escalera en P1b usará la
   concatenación con los campos `id` y `dominio` del registro
   congelado, citada en esa forma exacta; ningún texto del
   paquete de preparación usará `id_canónico` ni `id_dominio`.
5. **Puerta P1b (R5):** la secuencia operativa de la preparación
   y su carta declararán la revisión expresa de Eve del paquete
   P1b como puerta previa a la primera llamada de cualificación,
   con el contenido completo del paquete P1b (escalera,
   verificación §3.5 con B recomputada, derivaciones y compromiso
   de la semilla de corrida, libros y predicados).
6. **Antecedente de SN-11 (R1) y diagnóstico (R4):** las piezas
   del borrador que citen el APTO ancla de SN-11 lo citarán a
   03:25:28Z con la ronda dos segundos después, y ninguna
   atribuirá a SN-11 un diagnóstico de legibilidad: solo su
   activación formal de la cláusula §7.
7. **Raíz gobernante:** el punto 1 de la lista de cierre del
   borrador (asentar la raíz del diseño con APTO) se cumplirá
   con la raíz de **este paquete-delta** si Eve lo falla APTO, no
   con la raíz juzgada `d2168d37…9ffb`.
