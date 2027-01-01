# DISEÑO DE PR-SN-11 — EL MISMO INSTRUMENTO QUE PR-SN-10, SIN LA ESPERA DE RELOJ

**Fecha:** 2027-01-01 (CET). **Instrumento:** PR-SN-11, undécimo de la
serie de la señal de Cepa.

**Tesis de este diseño, en una frase:** PR-SN-11 no es un instrumento
nuevo: es PR-SN-10 — diseño con APTO de Eve, preparación construida y
dos deltas de cierre — con **una sola pieza cambiada, el ancla de la
entropía**, porque el fundador cerró SN-10 por esa pieza y solo por
esa pieza. Todo lo demás se hereda declarado pieza a pieza, con
huellas recomputadas por esta comisión (§2), y lo que no se hereda se
dice (§4).

## 1. Antecedente: el cierre de SN-10 y la decisión del fundador

PR-SN-10 cerró **NO_EVALUADA por decisión del fundador**
(2027-01-01 02:44 CET), sin probe, sin corrida y sin juicio. La causa,
asentada tal cual: su diseño fijaba la entropía externa (drand) en la
primera ronda con instante ≥ entrega del paquete congelado **+ 24
horas**, y su preparación heredó esa espera en cada reinicio de T0
(fallo de Eve sobre P1a y sobre el primer delta). El fundador falló
el 2027-01-01 02:30 la norma que SN-10 violaba en espíritu: **ningún
diseño de la cadena incluirá esperas fijadas por reloj de muchas
horas; la entropía y cualquier azar se resuelven por
compromiso-revelado interactivo o por la primera ronda pública
disponible tras la aprobación; las únicas esperas admisibles son
revisiones de personas**. Y a las 02:44 decidió expresamente: SN-10
no se completa con sus reglas selladas; se cierra NO_EVALUADA por su
decisión — el error fue el reloj de 24 horas — y **el mismo
instrumento se relanza como SN-11 cambiando solo la entropía**
(primera ronda pública tras el APTO expreso de Eve a la preparación;
la garantía aprobación→entropía se conserva).

Dos consecuencias declaradas de esa decisión, sin maquillar:

- **La regla EA del 2027-01-01 01:33 queda desplazada para SN-11**
  por esta decisión posterior del mismo fundador. La candidata EA
  (examen por apartados, propuesta de David y Eve) se conserva
  preservada, sin editar, como candidata futura
  (`shared/cepa-sn8-examen-por-apartados-propuesta-david.md`). La
  consulta frontera EA que esta misma comisión abrió en paralelo
  quedó detenida por la misma orden, con su estado y su gasto
  asentados tal cual (0 respuestas completadas, 0 $ asentables) en
  `consulta-frontera-ea-detenida/ESTADO-CONSULTA-EA-DETENIDA.md`.
- **El cierre de SN-10 no es un veredicto sobre su diseño:** el
  diseño tenía APTO de Eve (raíz `bee4f487…181a`) y su preparación
  estaba a dos reparos cortos (D1/D2) de cerrarse. SN-10 no midió
  el fenómeno ni el panel: murió por su reloj, y ese es su
  diagnóstico publicado.

## 2. La herencia, pieza a pieza, con huellas verificadas

Convención de raíz de la serie, aplicada por esta comisión a los
tres paquetes: raíz = SHA-256 de la concatenación de las líneas
«nombre:huella\n» ordenadas por nombre. **Las tres raíces
recomputan y coinciden** con las asentadas, y las huellas de todas
las piezas casan con sus manifiestos (verificación ejecutada por
esta comisión el 2027-01-01, no declarada):

| Pieza heredada | Paquete / raíz | Estado |
|---|---|---|
| Diseño y prerregistro de SN-10 con el delta R1–R5 (APTO de diseño de Eve, msg `9f1abf7c`) | `corrida-senal-nueva-10/paquete-eve-sn10-delta/`, raíz `bee4f487178785e514a5c4c505b4132aaa62ac9abfdfe0500c489ca3303b181a` (8 piezas) | **Heredado íntegro**, salvo su §4 en la parte del ancla (§3 de este diseño) |
| Congelado previo P1a (catálogo, elegibilidad, identidad operativa, aparato de libros, rangos, cadena drand) | `corrida-senal-nueva-10/paquete-eve-sn10-p1a/`, raíz `16c88b91e30eaa2b1234fe13ebd58722bde42cf35de111cd0acb52706860a8c1` (10 piezas) | **Heredado íntegro**, salvo su §8 en la parte del ancla y del secreto (§3) |
| Primer delta de cierre de P1a (R1–R4 del fallo de Eve: capa de llamada, cota completa de coste, cierre de `:batch`, correcciones de registro) | `corrida-senal-nueva-10/paquete-eve-sn10-p1a-delta/`, raíz `21bdd7608b66a7131632447bdd139fde3c801e2b37033445337dae079955929b` (8 piezas) | **Heredado íntegro** |
| Segundo delta de cierre de P1a (D1: tipificación heredada reproducida caso a caso con batería de equivalencia; D2: exclusión por web_search/discount con completitud endpoint+catálogo+overrides) | Comisión 6cb9e6db, **en curso** al abrir SN-11 (carpeta de construcción `corrida-senal-nueva-10/preparacion/delta2-p1a/`) | **Herencia pendiente de su cierre:** su raíz se incorpora a esta tabla al cerrarse, sin que SN-11 altere una sola de sus piezas; sin su cierre no hay preparación completa y SN-11 no abre la secuencia de entropía |

Lo que la herencia arrastra, sin re-derivarlo: la **Familia
Persistente** (demanda de dos ticks con causa asentada), la
**geometría** (censo 14, 90 ticks, terna encadenada), la **vara**
(R1 fuerte, fracción 5/6 con denominador fijo 6, W = 10, edad mínima
3, señuelo), la **regla determinista** objeto en las tres muertes ⇔
u_T2 ≥ 6 ∧ u_T3 ≥ 6, el **ciclo de panel** (escalera mecánica de 20,
dos libros nuevos, parada 6+2, rescate único T/V, tope de dominio
≤ 2, condiciones de apertura §3.5), la **identidad operativa**
fijada en P1a, la **capa de llamada** `llamada_sn10.py` y el
**clasificador** `clasificar_respuesta_cruda.py` con los cierres
D1/D2, y las **envolventes** (preparación ≤ 0,80 $, juicio ≤ 3,00 $,
total ≤ 3,80 $, suelo de 2,00 $). La herencia normativa de SN-9 que
SN-10 fijó en su prerregistro §10 se hereda a través de SN-10, con
sus huellas, sin excepción nueva.

## 3. La única pieza que cambia: el ancla de la entropía

**Texto normativo completo en el prerregistro §4 y en la pieza
ejecutable `entropia_sn11.py`.** En resumen fiel:

- **Fuente y cadena: heredadas.** drand, red principal, cadena
  fijada por su huella `8990e7a9…b2ce` (período 30 s, génesis
  1595431050), la misma de P1a (pieza `drand-cadena-info.json`,
  huella `fcf35be5…d927`). E = el valor `randomness` de la ronda
  gobernante, verificado contra la clave pública de la cadena.
- **Ancla nueva: T_APTO.** La ronda gobernante es **la primera
  cuyo instante programado sea estrictamente mayor que T_APTO**,
  donde T_APTO es la marca temporal (UTC, la que consta en su
  conversación) del **mensaje de Eve con su APTO expreso a la
  preparación completa de SN-11 nombrando la raíz de ese
  paquete** — ningún otro mensaje suyo ancla, un APTO con reparos
  no ancla, y una vez enviado el ancla es irrevocable
  (identificación completa en el prerregistro §4.2). Desaparece
  el margen de 24 horas y desaparece todo reinicio de reloj: no
  hay T0 que reiniciar, porque el reloj ya no ancla en una
  entrega sino en la aprobación misma.
- **La garantía se conserva íntegra, y se dice por qué:** el orden
  es compromiso del secreto → revisión y APTO de Eve → entropía.
  Cuando Eve aprueba, la ronda gobernante aún no se ha publicado
  (se programa siempre después del segundo completo de su
  aprobación — la desigualdad es estricta porque la marca es de
  un segundo y una ronda publicada en ese mismo segundo ya podría
  ser conocible al aprobarse —: la espera residual es de 1 a
  30 segundos, por construcción, no por norma de cortesía —
  batería §5, chequeo `espera_residual_1_a_30s`). Nadie puede
  moler la semilla contra una entropía que no existe al aprobarse
  el paquete que la entropía va a barajar, que era exactamente la
  garantía que el margen de 24 horas protegía con un día de
  holgura.
- **Secreto nuevo, S11.** El S de SN-10 quedó muerto con su
  instrumento (nunca usado, nunca revelado; su compromiso
  `c9d20e69…a540` queda como antecedente). SN-11 genera un secreto
  nuevo en su preparación, en el PC del fundador y sin salir de
  él, y publica su compromiso en el paquete de preparación
  **antes** del APTO de Eve: el orden compromiso → aprobación →
  entropía queda así doblemente cerrado.
- **Derivaciones: las heredadas, con literales del instrumento.**
  `semilla_orden = SHA-256("SN11-ORDEN" ‖ E)`,
  `semilla_libros = SHA-256("SN11-LIBROS" ‖ E)`,
  `semilla_corrida = SHA-256("SN11-CORRIDA" ‖ E ‖ S11)`, con la
  misma codificación y la misma conversión de instancia de la
  familia. La separación de dominio por instrumento se declara
  como parte de esta pieza: es la única diferencia de codificación
  frente a SN-10 y no toca ninguna derivación heredada en su
  estructura.
- **Fallo de la fuente, adaptado sin reloj.** La regla heredada
  (espera ≤ 72 h con comprobaciones cada 6 h) queda sustituida:
  la ronda gobernante queda identificada por la regla en el
  instante del APTO y su valor es un registro público permanente,
  legible en cualquier momento posterior; si la lectura falla, la
  fase no avanza y el fallo se asienta, con reintento operativo
  en cada pasada de trabajo — **sin cadencia de reloj
  prerregistrada** —. El cierre NO_EVALUADA por puerta de panel
  con la causa «entropía externa no disponible» solo procede si
  la muerte de la fuente es verificable públicamente (la cadena
  fijada detenida), nunca por agotamiento de una espera. Nunca
  sustituto privado, nunca repetición de la ronda.

## 4. Lo que este diseño NO hace

- No reabre ninguna decisión de SN-10: ni familia, ni vara, ni
  geometría, ni puntuación, ni escalera, ni rescate, ni dominios,
  ni envolventes. Quien quiera discutirlas discute con el APTO de
  Eve sobre la raíz `bee4f487…181a`, no con este diseño.
- No corre la preparación: la preparación de SN-11 **es** la de
  SN-10 heredada (P1a + delta 1 + delta 2 al cerrarse), más la
  generación y el compromiso de S11 y el ensamblado del paquete de
  preparación completa que Eve aprobará. Su secuencia va en el
  prerregistro §5.
- No entrega nada a Eve: el paquete queda listo y sin entregar; la
  entrega la secuencia el chat principal.
- No toca el libro de Cepa ni el Artículo 11. No reusa la semilla
  sellada de SN-9 ni el secreto de SN-10.

## 5. Fontanería de la pieza nueva, ejecutada

La pieza `entropia_sn11.py` y su batería
`bateria_entropia_sn11.py` corrieron en esta comisión:
**16/16 chequeos en verde** (`RESULTADOS-BATERIA-ENTROPIA-SN11.json`),
incluidos:

- **El vector de la propia Eve:** su informe sobre P1a computó que,
  con el ancla vieja (2027-01-02T01:06:48Z), la ronda gobernante era
  la **6780699** a las 01:07:00Z. La función de ronda de SN-11,
  alimentada con ese mismo instante, reproduce **6780699** y su
  instante exacto: la función no cambia; cambia solo qué instante
  la alimenta.
- **Bordes de la regla estricta (>):** instante exacto sobre una
  ronda → la ronda siguiente; ±1 s → la ronda correcta; antes de
  la génesis → ronda 0.
- **Propiedad de cobertura** en 2.000 instantes: la ronda
  gobernante se programa siempre en (T, T+30 s].
- **Espera residual de 1 a 30 s** por construcción, con ambos
  extremos alcanzados en ventana exhaustiva (la única «espera»
  que el diseño contiene).
- **Derivaciones:** determinismo, separación de las tres semillas,
  compromiso de la semilla de corrida y de S11 recomputables, y la
  conversión de instancia idéntica a la de la familia, recomputada
  por vía independiente dentro de la batería.

**Tabla afirmación → prueba** (regla de la casa: declarar no es
verificar):

| Afirmación de este diseño | Prueba ejecutada |
|---|---|
| Las raíces heredadas son las asentadas | Recomputación de las tres raíces y de las 26 huellas de pieza contra sus manifiestos (esta comisión, 2027-01-01): coinciden |
| La función de ronda es la heredada | Vector de Eve reproducido (6780699 @ 01:07:00Z) por `entropia_sn11.py` |
| La espera de reloj desaparece | Chequeo `espera_residual_1_a_30s`: la ronda gobernante se programa entre 1 y 30 s después de cualquier T_APTO, nunca en su mismo segundo |
| El orden aprobación→entropía se conserva | Por construcción de la regla (la ronda se programa estrictamente después del segundo del APTO) + bordes de la regla estricta en batería |
| Las derivaciones son las de la familia con literales nuevos | Batería: determinismo, separación, compromisos recomputables y conversión de instancia recomputada por vía independiente |
| El segundo delta (D1/D2) se incorporará sin alterarlo | Declarado como herencia pendiente: SN-11 no contiene ninguna pieza suya; su raíz se añadirá a la tabla al cerrarse su comisión |

## 6. Publicación

Íntegra, como toda la familia: este diseño, el prerregistro, la
batería y sus resultados, el cierre de SN-10 con su causa y, en su
momento, cada fase de SN-11 con sus resultados, en la web
/decision/ (ES/EN) y en GitHub (solo en inglés). Sin saldos exactos
en ninguna superficie.
