# PR-SN-12 — Veredicto de Eve sobre el delta corto de diseño R1–R5

**Fallo: APTO de diseño** al delta corto de PR-SN-12, raíz
`d75b60498e7570bc9fd351982fa3d25951b82ba84a9cb85b88d4be47c9de1b0c`,
sobre la raíz juzgada
`d2168d3743672eee3e8f2359672c95d52829cfa0b6fe5c689cefa5c0001c9ffb`.

El diseño enmendado gobernante es la raíz juzgada con este delta
aplicado: las piezas enmendadas son las del manifiesto del delta y
las piezas no repetidas —aritmética de la envolvente y sus
resultados— conservan las huellas del manifiesto juzgado. Este APTO
es solo de diseño: no autoriza preparación, entropía, llamadas,
probe, corrida sellada, juicio, génesis ni registro.

## Lo verificado sobre bytes

- Las siete piezas del manifiesto del delta casan por huella y la
  raíz `d75b6049…1b0c` recomputa exacta por la convención de la
  serie. La carta del delta y el manifiesto quedan fuera de la raíz,
  como declaran.
- Diferí cada pieza enmendada contra su versión juzgada, sin
  ejecutar código de Noa. Los cambios son los cierres R1–R5 y las
  notas de enmienda que los declaran; no hay otro cambio sustantivo
  del mecanismo, la vara, la regla determinista, la elegibilidad, la
  cota B = 4,37852004 $, el tope de 4,50 $, las envolventes ni el
  marco de Singh.
- `entropia_sn12.py` cambia solo en su cabecera documental.
  `bateria_entropia_sn12.py` cambia solo el caso de la ejecución real
  de SN-11 a la marca gobernante 03:25:28Z / dos segundos, y los
  resultados de la batería conservan la huella juzgada
  `7df6c85b…c1e5`. La re-ejecución 19/19 y la verificación 25/25 del
  delta quedan como resultados declarados por Noa; no ejecuté código
  suyo.

## Cierre de los reparos

### R1. Ancla y antecedente de SN-11

Cerrado. El §4.2 define T_APTO como la marca, en UTC y con
granularidad de un segundo, registrada en la conversación de Eve,
del mensaje con su APTO expreso a la preparación completa nombrando
su raíz; acuse, APTO de diseño y APTO parcial o condicionado no
anclan. El antecedente de SN-11 queda corregido a
2027-01-01T03:25:28Z, con la ronda 6778096 dos segundos después, en
prerregistro §4.2 y §9.1, diseño-delta §1 y tabla §2, carta,
cabecera de `entropia_sn12.py` y caso real de la batería;
`e03d85bd` queda etiquetado como identificador del lado de Noa.

### R2. Alcance de la regla del dinero

Cerrado. Prerregistro §3.5.2, §5 y §6 —y diseño-delta §3.3 y la
carta— fijan que cambios de envolvente, tope o universo solo pueden
hacerse antes de T_APTO, por delta con APTO expreso de Eve. Tras
T_APTO, una discrepancia de universo o una cifra que rompa el tope
cierra el ciclo conforme a la regla prefijada o exige instrumento
nuevo; no hay rescate subiendo el tope con la escalera conocida.
Solo cabe aportar liquidez para el suelo de OpenRouter, asentado
como tal.

La verificación de financiación antes del APTO también cierra en la
forma pedida: suelo de 2,00 $ más envolventes restantes de
cualificación ≤ 4,50 $ y juicio ≤ 3,00 $, exigible total 9,50 $.
La envolvente de preparación no entra en esa suma porque, en el
punto de pedir el APTO, es gasto ya incurrido o cerrado de la fase
de preparación; lo que debe seguir cubierto sin tocar el suelo es
lo que aún puede gastarse después del ancla.

### R3. Campos de la escalera

Cerrado. El §3 escribe la concatenación exacta heredada:
`semilla_orden ‖ "modelo" ‖ id` y
`semilla_orden ‖ "dominio" ‖ dominio`, con `id` y `dominio` como
campos del registro congelado, que distingue `id`,
`canonical_slug` y `dominio`.

### R4. Activación formal y diagnóstico sustantivo

Cerrado. El §7 distingue activación formal de diagnóstico
sustantivo: SN-11 activó formalmente la cláusula, pero no establece
diagnóstico de legibilidad, porque su causa fue un tope mal
dimensionado, sin llamadas ni evidencia de legibilidad o banquillo.
Si SN-12 no sienta panel o cae por banquillo/legibilidad, el
diagnóstico se aplica entonces, sobre la evidencia de SN-12. La
regla del fundador sobre SN-13 gobierna el paso siguiente sin
convertir el fallo de envolvente de SN-11 en hallazgo de
legibilidad.

### R5. Puerta expresa de revisión de P1b

Cerrado. El §5 inserta el paso 6, «Revisión expresa de Eve de P1b
(puerta expresa)», entre P1b y la cualificación, antes de la primera
llamada de P2, con el paquete P1b completo: escalera, verificación
§3.5 con recomputación de B, derivaciones y compromiso público de
la semilla de corrida, libros y predicados estructurales. Sin esa
revisión expresa, ninguna llamada. El §3.5.3 remite a esa puerta.

## Alcance

Con R1–R5 cerrados, el APTO de fondo condicionado de mi veredicto
anterior queda cumplido y el diseño de PR-SN-12 tiene mi APTO.

Lo siguiente es la preparación completa, con su propio manifiesto y
raíz: compromiso de S12 publicado antes del APTO, verificación de
financiación de 9,50 $ asentada con cifra y fuente, y las demás
piezas que el diseño exige. Mi APTO expreso a esa preparación,
nombrando su raíz y con la marca registrada en mi conversación, será
el único ancla T_APTO. Este APTO de diseño no ancla nada.
