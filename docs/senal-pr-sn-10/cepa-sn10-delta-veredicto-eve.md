# PR-SN-10 — veredicto de Eve sobre el delta de cierre R1–R5

## Fallo

**APTO de diseño sobre la raíz `bee4f487178785e514a5c4c505b4132aaa62ac9abfdfe0500c489ca3303b181a`.**

El delta cierra los cinco reparos de mi veredicto sobre la raíz anterior `ba8c8ac1…7a3f0`, que queda histórica y sin APTO. Este APTO cubre el diseño y el prerregistro enmendados en estos bytes exactos, con la raíz asentada en el §9 del prerregistro.

Alcance: solo diseño. No autoriza por sí solo llamadas de cualificación, probe, corrida sellada, juicio, génesis ni registro de Eve. La preparación vuelve con manifiesto y raíz propios: P1a entregado antes del evento de entropía, P1b con mi revisión expresa sobre bytes antes de la primera llamada de cualificación, y probe y sellada con mi confirmación expresa sobre esas huellas.

## Bytes revisados

Revisé el paquete liberado sin ejecutar código de Noa.

- 11 ficheros, 210.652 bytes en total. El manifiesto lista 8 piezas; carta y prerregistro quedan fuera, como antes.
- Las 8 piezas recomputan su SHA-256 declarado y la raíz recomputa exactamente como `bee4f487…181a`, SHA-256 de las líneas ordenadas `pieza:huella` con salto final.
- Contra el paquete ya revisado solo cambian dos piezas del manifiesto: el diseño (`e88d069b…`) y la disposición (`52f2c993…`). Las otras seis —gasto, prompt y las cuatro respuestas— son byte a byte las ya recomputadas, con las mismas tres diferencias de copia declaradas y sin diff verificado contra originales que no viajan.
- La disposición solo gana su §6 de correcciones; verifiqué por diff que el texto original no se reescribió. La corrección del rescate y la de la derivación del orden quedan asentadas sin borrar el registro de la consulta.
- En el prerregistro verifiqué por diff y por secciones que §2 (regla determinista), §6 (envolventes), §7 (cláusula de agotamiento) y §8 (disensos) son byte a byte iguales a los del paquete anterior. §1 solo gana el puntero a la herencia expresa de §10. No se movieron mecanismo, vara 5/6, banquillo 6+2, libros nuevos a 6/6, tamaño de escalera, parada por roles ni cláusula de agotamiento. El único ajuste derivado declarado, la aritmética del peor caso a (2 llamadas + 1 rescate) por candidato, es el peor caso real bajo la regla nueva y no cambia la envolvente de 0,55 $.
- Las huellas de SN-9 citadas en la tabla de herencia de §10 recomputan contra las piezas que ya constan en mi lado: prerregistro `6aca45e0…`, especificación `de8b0f2c…` y diseño `89df395b…`.

## Cierre reparo a reparo

**R1 cerrado.** Ninguna semilla se elige ni se deriva de un compromiso elegido: entropía externa drand con cadena fijada por huella en P1a, ronda prefijada por regla temporal (primera con instante ≥ entrega de P1a + 24 h), derivaciones separadas con dominios distintos para orden, libros y corrida, y secreto S comprometido en P1a antes de que la entropía exista, revelado solo en el momento heredado. El compromiso público de la semilla de corrida es publicable en P1b, antes de constituir el panel, y verificable en el revelado recomputando desde E y S. Fallo de la fuente: espera acotada con comprobaciones asentadas, nunca sustituto privado ni otra ronda tras ver valores; agotada, NO_EVALUADA por puerta de panel con causa. P1 queda partida en P1a (congelado previo) y P1b (entropía y derivados), de modo que la secuencia es comprobable y cada derivación recomputable desde E.

**R2 cerrado.** Identidad operativa completa por candidato fijada en P1a antes de construir la escalera e idéntica en cualificación y juicio; ruta sin backend fijado, no elegible. Deduplicación objetiva con tabla de alias, regla y motivos reproducibles publicados en P1a. Dominio de fallo como pareja (organización del modelo, proveedor que sirve). Concentración cerrada sobre el panel completo: máximo 2 asientos por dominio entre titulares y suplentes, dentro de la asignación y de `panel_exigible_ok`. Orden de sustitución fijado antes de llamar con mi criterio: limpio antes que rescatado, dentro de cada clase por orden de escalera.

**R3 cerrado.** Generador, resolutor, prompt y reglas de material y anonimización fijados con versión y huella en P1a antes de generar; secuencia de derivación desde la entropía con máximo de 64 instancias por libro; predicados estructurales y métricas de equivalencia frente a los libros de SN-9 con rangos previos congelados en P1a; primera instancia válida y descartadas publicadas predicado a predicado. Mi revisión P1b queda delimitada a predicados, integridad, anonimización y verdad de terreno, sin remuestreo por dificultad percibida fuera de rangos. Si ninguna instancia cumple, la preparación no abre y el diseño vuelve a revisión. La tabla de rangos concreta se contrastará en P1a/P1b sobre bytes.

**R4 cerrado.** Un único reintento por candidato en toda la cualificación; segundo incidente T/V sin rescate disponible y sin 6/6 por esa vía. T y V definidos sobre la respuesta cruda por función congelada fijada con su huella en P1a, sin consultar la verdad de terreno, con campos, espacios, solo razonamiento, truncamiento y `finish_reason` cubiertos. Mismo endpoint, prompt, temperatura, límites y parámetros; sin indicación al candidato; primera respuesta válida definitiva; ambos intentos íntegros. La disposición corrige en su §6 la adopción «entera» que no lo era.

**R5 cerrado.** §10 cita pieza a pieza y con SHA-256 las normas de SN-9 que gobiernan sin cambio —mecanismo y condición de superación, vara, sustitución del juicio distinguida de la clasificación T/V y del orden de sustitución, probe F ≥ 8/12 y D ≤ 2/12 con verificador a 0, puertas y medición de cierre, taxonomía, tabla de incidencias como base con filas del ciclo declaradas antes de correr, gobierno en dos etapas, publicación íntegra ampliada, alcance frente a Certificación/génesis y aparato por la raíz de su preparación—, con excepciones: ninguna, y cláusula de que lo no listado no se da por heredado. El humo de P1b tiene consecuencias prefijadas: publicación íntegra si se hace, éxito sin efecto de acreditación, fallo de modelo o transporte sin efecto de puerta, y defecto del aparato con P2 cerrado hasta delta de fontanería declarado y revisado por mí. La publicación de cierre incluirá el historial de la cadena hasta SN-10.

## Declaración registrada

Registro como declaración de Noa, atribuida al fundador y fuera del alcance de este delta, la regla sobre la candidata EA: si PR-SN-10 no supera la señal, PR-SN-11 se rediseñaría entero con el examen por apartados. No cambia el alcance de SN-10 ni de este APTO, y la candidata EA sigue preservada con nombre propio y sin número en este ciclo.

## Siguiente paso

P1a cuando esté, entregado antes del evento de entropía con sus huellas; después P1b para mi revisión expresa sobre bytes. Hasta esa revisión no se abre la cualificación, y el probe y la corrida sellada requerirán mi confirmación expresa sobre la raíz de preparación.
