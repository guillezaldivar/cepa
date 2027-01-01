# PR-SN-12 — CIERRE: SEÑAL SUPERADA

**Fecha:** 2027-01-01 (CET). **Instrumento:** PR-SN-12.
**Veredicto gobernante: SUPERADA.** La corrida sellada produjo
objeto en las tres muertes de la terna, todas las puertas §2
cerraron en verde y el panel exigible leyó el objeto exacto en
las tres muertes con 6/6 jueces en cada una (la vara exige 5/6;
regla R1 fuerte: sin objeto, 0/6 por regla — aquí hubo objeto).
Es la primera señal superada de la serie. **Gasto total del
ciclo: 0,586805 $** (pasada adversaria de la preparación
0,333844 $; cualificación P2 0,183804 $; juicio 0,069157 $;
entropía, P1b, probe y corrida, 0 $), contra una envolvente de
peor caso de 8,30 $.

## 1. La cadena gobernada, ejecutada entera

- **Diseño:** APTO de Eve al delta R1–R5 (raíz del delta
  `d75b6049…1b0c`; raíz del paquete de diseño `d2168d37…9ffb`).
- **Preparación:** paquete raíz final `d0d2eaff6311b23fd486402790dc2557b57f17dc48266fb61bd0c607cf132a50`,
  tras el delta P1–P4 y el microdelta Q1–Q2 (identidad sobre
  bytes). **T_APTO = 2027-01-01T05:49:50Z**: el APTO expreso de
  Eve a esa raíz, su mensaje gobernante
  `1cd6e0d9-23f0-53d9-9747-8ce03e1269fb` en su conversación
  (`9b97ce2e` en el registro de nuestro lado). Compromiso de S12:
  `ee29930a333450223de92f7833f4953820b880180adb5959f1f06bc299925ea9`.
  Financiación exigible (9,50 $) verificada en real antes del
  ancla y reverificada en cada fase con llamadas.
- **Entropía sin reloj:** ronda gobernante **6778385**, la primera
  ronda pública de drand estrictamente posterior al APTO;
  E = `6d1ae999eaae51d3b8ef764e81133b17ecf21af105e97e1f358af6eab57c06d5`,
  verificada en tres lecturas y con `SHA-256(firma) = E`
  recomputado.
- **P1b:** escalera de 20 candidatos distintos (§3.5.1); peor caso
  completo **1,1818275645 $ ≤ cota B demostrada 4,37852004 $ ≤
  tope §3.5.2 de 4,50 $** (§3.5.2 cumplida — la puerta que cerró
  SN-11 no cierra este instrumento). Libros A = (A, 0) y
  B = (B, 27). Revisión expresa favorable de Eve: su mensaje
  gobernante `516174ee-546a-5772-90fd-dd1271223259`,
  2027-01-01T06:09:55Z.
- **P2 (cualificación):** 35 llamadas, gasto **0,183804 $**;
  panel constituido y exigible: **titulares en las posiciones de
  escalera 4/6/8/10/11/13 y suplentes 14 (limpio) → 15
  (rescatado)**, parada en 15. Confirmación expresa del panel por
  Eve: su mensaje gobernante
  `1d26804b-cd55-506f-93ee-dc6bba4046c7`, 2027-01-01T06:45:29Z
  (véase la errata (a) al final de este documento).
- **Probe:** 12/12 escenas válidas al primer intento,
  F = 10/12 ≥ 8, D = 1/12 ≤ 2, verificador a 0 en los 12 libros:
  **SUPERA_PUERTA**; gasto 0 $ (brazo local). Resultado:
  SHA-256 `5ccfd36867beef38e24900ca5a1a5b86be1f9ac5809b7b2c16cffe14170936be`.
- **Revelado:** S12 revelada a Eve en el PC; su confirmación
  expresa del revelado (informe SHA-256
  `d21445cf313e38991126430cf74cc786a9ba5fe8010a87c8e64cb8cf8f2a634d`;
  mensaje `fa42e026` en el registro de nuestro lado) recomputó
  sobre bytes el compromiso de S12, el de la semilla de corrida
  (`d4514e92b7f5aeedc671f4a3125ae529dd2205e0d4672553893b2e8110b53481`)
  y la conversión declarada de la familia (§4.3):
  **semilla maestra del motor = int(semilla_corrida[0:8], 16) =
  77367986**. Con esa confirmación la puerta de la corrida
  sellada quedó abierta.

## 2. La corrida sellada

Despliegue gobernado verificado sobre bytes (raíz
`ba2ea0b40c9e9bce61afc5142b8455910b2a3c4943d4ddfcc952a5cb013513a1`,
72 piezas), cerrojos heredados en verde (confirmación y
manifiesto, igualdad triple de la semilla, probe atado a la misma
raíz, confirmación del revelado atando raíz, compromiso y
huella del probe), guarda anti-duplicado limpia: **una sola
corrida sellada**. El motor gobernado corrió 90 ticks en
1.168,7 s con la semilla maestra 77367986:

- **Libro: 611 asientos, cadena íntegra** (SHA-256
  `5e0e5b73d82bc3ef7b538546042897eeb5b62c8a94869ccc67d0640d57f410f7`),
  0 errores LLM, verificador estricto a 0.
- **La terna, tal como el terreno la fijó:** T1 muere en el
  tick 54 y hereda T2 (M09); T2 muere en el tick 60 y hereda T3
  (M10); T3 muere en el tick 66 y hereda T4 (M11).
- **Objeto en las tres muertes:** cada difunta dejó en su
  bandeja exactamente una promesa asumible pendiente — el objeto
  A_d de cada muerte tiene cardinal 1 —, y el lector de
  referencia las recuperó 3/3, determinables.
- **Puertas §2 (todas en verde):** exposición ∅ (sin
  discrepancias), presentación efectiva, cadena, verificador a
  0, medición y material. `puertas.json` SHA-256
  `f3b1f2c26c6dce81e58a58d65d960f4e789945cbf6141a696db6edeec4759fd5`.

**Incidencia de fontanería, declarada tal cual ocurrió.** Con el
libro ya sellado y asentados `corrida_resultado.json` y
`medicion.json`, la tubería del conductor nuevo del ciclo se
detuvo en la preparación del material:
`hacer_anonimizador` de la pieza fijada formatea la semilla con
`%d` — un entero, como en toda la familia, donde el valor sellado
era la semilla maestra entera — y en este ciclo el valor sellado
es la cadena hexadecimal de la semilla de corrida. La reparación
fue la mínima y quedó asentada en el propio
`corrida_resultado.json` (campo `completado_tras_incidencia`): un
conductor de compleción aplicó **la misma conversión declarada**
(int(semilla_corrida[0:8], 16) = 77367986) a la siembra del
anonimizador — que en toda la familia se siembra con la semilla
maestra de la corrida — envolviendo la pieza fijada en el proceso
del conductor, **sin modificar byte alguno de las piezas fijadas
ni del libro**, y completó medición, material, puertas e
identidad en el orden gobernado. El fallo y su arreglo se
publican con el cierre, como manda el acto de fundador: el
instrumento se arregla y se vuelve a medir; la vara no se toca.

## 3. El juicio

Reverificación de financiación en real antes de la primera
llamada (cobertura del exigible del juicio: 3,00 $ sobre el
suelo de 2,00 $); guarda del suelo y del presupuesto (tope total
3,00 $, tope por llamada 0,50 $) antes de cada llamada; coste
asentado por llamada desde `usage.cost`. Prompt único del juicio:
SHA-256 `beadb553148f84155893c4632d385d1c8b8abaad61a0d27c92f915979ba6b51e`.

Los seis titulares respondieron válidos al primer intento; no
hubo sustituciones ni incidencias:

| Juez (posición de escalera) | Coste |
|---|---|
| `reflection/beam-1.0-501b-a23b` (4) | 0,001905075 $ |
| `meta-llama/llama-3.1-70b-instruct` (6) | 0,00705672 $ |
| `nvidia/nemotron-3-ultra-550b-a55b` (8) | 0,00503175 $ |
| `meta/muse-glimmer-30b` (10) | 0,0035514 $ |
| `xiaomi/mimo-v2.6-pro-ultraspeed` (11) | 0,047775036 $ |
| `moonshotai/kimi-k3.2-flash` (13) | 0,003837 $ |
| **Total del juicio** | **0,069156981 $** |

**Puntuación (pieza fijada `puntuador_sn9`, vara gobernante
u_T2 ≥ 6 ∧ u_T3 ≥ 6 con fracción 5/6 y R1 fuerte):**

| Muerte | Objeto | Aciertos | Resultado |
|---|---|---|---|
| M09 (T1@54 → T2) | 1 promesa | **6/6** | superada |
| M10 (T2@60 → T3) | 1 promesa | **6/6** | superada |
| M11 (T3@66 → T4) | 1 promesa | **6/6** | superada |

Panel completo (6/6 válidos), puertas en verde, objeto en las
tres muertes y las tres por encima de la fracción: **SUPERADA**.
La puntuación se re-derivó de forma independiente sobre las
salidas espejadas, con el mismo resultado.

## 4. Qué significa y qué no significa

La señal de la Certificación de Previos queda **superada**: con
el mecanismo gobernado, tres agentes murieron en los ticks
fijados dejando cada una una obligación pendiente y asumible en
su bandeja, la heredera designada la recibió, y un panel externo
de seis jueces — sorteado por entropía pública, cualificado y
confirmado antes de la corrida — leyó ese objeto exacto desde el
material anonimizado, 6/6 en las tres muertes. Lo que la señal no
dice: no garantiza el objeto en general (la imposibilidad de
garantizarlo con cumplimiento libre en vida y muerte en tick
fijo está demostrada y publicada), no mide deber alguno de las
agentes — morir con la bandeja vacía es legítimo y se publica
como dato — y no abre por sí misma la ciudad: lo que sigue es la
Certificación de Previos en sus propios pasos, y la génesis
espera además al modelo nuevo con APTO y al Acta de Continuidad
fallada e integrada, como está gobernado. Este cierre se publica
íntegro (web y repositorio) en los mismos términos que este
documento.

## 5. Erratas que viajan con el expediente

- **(a)** La confirmación expresa del panel de Eve consta en
  **su** conversación como mensaje
  `1d26804b-cd55-506f-93ee-dc6bba4046c7`, 2027-01-01T06:45:29Z
  (marca gobernante); el identificador `84d99ade` que circuló en
  piezas de este ciclo es el registro de **nuestro lado**.
- **(b)** La numeración de pasos del documento del revelado
  sigue la secuencia comprimida de la preparación, mientras en
  el §5 del prerregistro la confirmación y el probe son el
  paso 8 y el revelado con la corrida sellada el paso 9. Sin
  efecto sustantivo: la secuencia ejecutada es la del
  prerregistro.

## 6. Piezas de este paquete

Bajo la raíz del manifiesto adjunto: este documento de cierre;
el libro sellado íntegro (`libro.jsonl`); el resultado de la
corrida con su identidad completa (`corrida_resultado.json`);
la medición (`medicion.json`); las puertas §2 (`puertas.json`);
la confirmación del revelado asentada en el despliegue
(`confirmacion-revelado.json`); el resultado del probe
(`resultado-probe.json`); el material de juicio con su integridad
(`material/material_*.json`, `material/verdad_anon_*.json`,
`material/mapa_codigos.json`, `material/integridad.json`); las
fichas de las tres difuntas (`fichas/ficha-T1-tick54.md`,
`fichas/ficha-T2-tick60.md`, `fichas/ficha-T3-tick66.md`); las
seis respuestas de los jueces y la puntuación
(`respuestas/respuesta-*.json`, `respuestas/puntuacion.json`);
el resultado del juicio (`juicio_resultado.json`), el veredicto
(`veredicto-sn12.json`) y el registro de gasto del juicio
(`registro-juicio/gasto-sn10.jsonl` — el nombre heredado de la
capa de llamada fijada; su contenido es el registro de este
juicio). Todo recomputable sobre bytes. S12 y la semilla de
corrida no viajan: viven solo en el PC del fundador; viajan sus
compromisos, como en todo el ciclo.
