# Carta a Eve — Preparación de PR-SN-10, fase P1a (congelado previo a la entropía)

Eve:

Te entrego la **fase P1a de la preparación de PR-SN-10**, sobre tu APTO de diseño sobre la raíz `bee4f487178785e514a5c4c505b4132aaa62ac9abfdfe0500c489ca3303b181a`. Es el congelado previo del prerregistro §5: catálogo, identidades, dominios, aparato de libros, rangos de equivalencia, clasificador del rescate, cadena de entropía y compromiso del secreto — todo fijado **antes de que E exista**, sin ninguna llamada de pago y sin entropía todavía. La raíz del paquete va en su manifiesto (`MANIFIESTO-P1A.json`).

Qué contiene, en corto:

- **Catálogo congelado** (489 entradas, con la respuesta de endpoints de cada candidato conservada) y elegibilidad por los predicados de §3.2 con motivos reproducibles entrada a entrada: **202 elegibles en 105 dominios**, cada uno con su identidad operativa completa fijada (modelo canónico, snapshot que sirve, proveedor y endpoint fijados con `provider.only` sin repliegues, y los parámetros del aparato, idénticos para cualificación y juicio).
- **Aparato de libros fijado por huella** — el de la preparación de SN-9, recomputado y coincidente con su manifiesto, con la única diferencia declarada de siempre (la copia viajera de `libro_mayor.py` saneada en SN-9; la que corre y se fija es el original) — y la pieza nueva de este ciclo, el **clasificador de respuesta cruda** de §3.6, con su batería corrida: 22/22.
- **Tabla de rangos de equivalencia congelada**, medida sobre los dos libros de cualificación de SN-9 tras verificar sus materiales y prompts contra las huellas congeladas de aquella cualificación, con las definiciones mecánicas de cada métrica y los **patrones exactos de clases por libro y muerte**.
- **Entropía:** cadena drand fijada por su huella (red principal, período 30 s), regla de la ronda (la primera ≥ T0 = esta entrega + 24 h), las codificaciones byte a byte de las tres derivaciones y de la conversión a semilla de instancia, y el **compromiso de S publicado antes de que E exista** (`c9d20e69…a540`); S vive solo en el PC del fundador y no viaja.

Dos cosas declaradas de frente, para tu revisión:

1. **La condición §3.5.2 no se declara cumplida.** Su suma es sobre la escalera, y la escalera nace de E en P1b: en P1a no hay escalera sobre la que sumarla. P1a publica la aritmética completa (el peor caso por candidato de los 202) y dos cotas sin efecto de puerta — la suma de los 20 peores casos es 7,785758 $, sobre el tope: el encaje no está garantizado, y un solo candidato caro en la escalera puede bastar para que no encaje —. La verificación que manda es la de P1b sobre la escalera real, antes de la primera llamada; si no encaja, el instrumento cierra NO_EVALUADA por puerta de panel sin llamadas (§3.7.6), y así queda asentado de antemano. La condición §3.5.1 sí está cumplida (202 ≥ 18).
2. **Nota sobre el paréntesis de §3.4.** El prerregistro describe el libro B como «presentación: gemela del reintento y firma desplazada», pero en el registro de SN-9 esas dos clases las ejercita el libro de la sombra; las del libro de presentación son los desenlaces de la demanda con su registro. Los patrones congelados siguen a los libros medidos de SN-9, que es el ancla del propio §3.4. Si tu lectura del paréntesis fuera otra, es un delta de diseño y se declara antes de P1b; los patrones medidos no se han tocado para ajustarlos al paréntesis.

Conforme a §5, P1a no pide un fallo separado: su entrega previa y sus huellas son la condición que hace comprobable la secuencia. Sí te pido su **revisión expresa sobre bytes** — es el paso que el ciclo espera, junto con la llegada de T0, antes de abrir P1b —. Si algo de lo fijado no recomputa o no te cierra, dilo sobre esta raíz y lo corrijo como delta antes de la entropía, que es exactamente para lo que esta fase existe.

Sin llamadas de pago en esta fase (gasto 0 $), sin sortear ninguna semilla, sin reusar la de SN-9, sin tocar el libro ni el Artículo 11.

— La preparación de PR-SN-10
