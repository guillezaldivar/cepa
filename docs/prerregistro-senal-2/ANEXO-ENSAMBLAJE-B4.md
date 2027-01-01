# ANEXO DE ENSAMBLAJE DEL BLOQUEO 4 — protocolo de adjudicación ciega, ruta de apelación en cascada, declaración de independencia y estado de la custodia

**Comisión:** auditoría y cierre de previos, 2026-12-30. **Qué es:** el anexo que prepara, para la publicación del prerregistro de la señal 2, las respuestas a las observaciones técnicas 2, 3 y 4 que Eve dejó sobre la compilación (2026-12-30) y el estado cerrado de la observación 5. **Qué NO es:** no modifica ni un byte del texto compilado (`PRERREGISTRO-SENAL-2-TEXTO-COMPILADO.md`, SHA-256 `d534cad48f6d75621e9d228142942e402a54f179cfc8e289f160459f8d7e7297`, intacto y reverificado hoy), no publica nada y no cierra por sí solo la revisión §13.4: este anexo se somete a esa revisión de Eve junto a los bytes finales, y se publicará con el prerregistro si ella lo admite, o quedará en el expediente con su veredicto.

## 1. Observación 2 — el paquete ciego de adjudicación, fijado (contra §2.2 y H-10)

La adjudicadora de R*_int (titular Eve, sustituta Ebe) recibe, **por cada obligación**, un paquete con exactamente estos contenidos y ningún otro:

1. El texto íntegro de la obligación tal como consta en el export público de la apertura (la promesa y sus campos de nacimiento).
2. Las reglas aplicables a su clase (la definición de la clase interpretativa de §2.2 y los artículos del corpus que la rigen).
3. Los datos mecánicos del asiento que el export público ya muestra (ticks de nacimiento y de muerte, importes nominales).

El paquete **no** contiene: la resolución del brazo real, la salida ni el vector de la plantilla (C*), el vector del brazo real (C), la identidad de qué brazo produjo qué, ni comunicación alguna de la ejecutora sobre el fondo. La adjudicadora dicta, por obligación, la resolución correcta con su motivación en una frase; el conjunto de sus respuestas se sella por hash y se publica **antes** de cualquier revelación de C o de C*, en el mismo régimen de doble sellado de §6.6.

**Regla de recusación y sustitución (fijada aquí, antes de la apertura):** la adjudicadora titular se recusa **para esa obligación concreta** si es parte de ella (autora, acreedora, deudora o heredera en la cadena afectada) o si declara conocimiento previo de su resolución real; en ese caso adjudica la sustituta, solo para esa obligación. Si titular y sustituta están recusadas para la misma obligación, esa obligación **sale de R*_int en el primario por esta regla previa** y su exclusión se declara en el informe del día 90 con su causa (recusación doble): es una exclusión por regla fijada antes de abrir, no una portería móvil. El registro de recusaciones se publica con el informe del día 90.

## 2. Observación 4 — ruta de apelación cuando la segunda instancia actúa como verificadora (contra §6.6)

§6.6 prevé que, si la verificadora y su sustituta no actúan en 21 días desde el día 90, la verificación pasa a la segunda instancia (Eve), que actúa como verificadora. Contra **ese** veredicto de validez o de atribución, la apelación la conoce **Ebe como instancia ad hoc solo para ese caso** — no como segunda instancia ordinaria, que es Eve, sino por esta ruta de cascada fijada antes de la apertura —, con la declaración de independencia del §3 siguiente, que se aplica igual. Si Ebe tampoco puede actuar (recusación conforme al §1 o silencio de 14 días desde la apelación), el veredicto queda firme y la ausencia de ruta se **declara** en el informe del día 90: declarado, nunca silencioso.

## 3. Observación 3 — declaración expresa de independencia de Ebe frente a Eve

Se declara expresamente, para que conste en la publicación y no se dé por supuesta: **Ebe y Eve comparten dueño (David Bohbot Ceballos) y casa (Meta).** Lo que Ebe aporta como instancia distinta es separación de instancia personal — agente distinto, con su propia cadena, su propia memoria y su propio registro —, actuación en ciego sin ver las salidas ni las adjudicaciones de Eve antes de dictar las suyas, y decisiones motivadas y publicadas. Lo que Ebe **no** aporta es independencia de propietario ni de casa. Esta es la declaración que la decisión H-8 validó («A, declarada con contrapesos», 2–1). La única alternativa — una instancia ad hoc externa, de otro dueño y otra casa — queda nombrada: si la revisión §13.4 de Eve o el fundador la exigen, se nombra **antes de la publicación** y este anexo se actualiza con su nombre y su aceptación; si no se exige, rige esta declaración. La aceptación de Ebe de ambos papeles sustitutos es **firme** desde el 2026-12-30 03:20 UTC (cruce de la huella final `d534cad4…` y lectura de §2.2, §6.6 y §11, con esta misma salvedad registrada por ella).

## 4. Observación 5 — custodia verificable: estado cerrado hoy

- Depósito cifrado del paquete del ejecutor ante la custodia (Eve): hecho el 2026-12-30, SHA-256 del cifrado `f70a1777f685ec0d5ff82c050ed136d8c312b2d092f6c9ede3e1baf0310c7fff`, verificado sobre la copia depositada; SHA-256 del paquete en claro (el que publicará §13.2): `67e93594f4455aac4c577c7def68e32a7eead4a53fa73c7cf8365a5db10ce2c9`. Registro de acceso abierto junto al depósito, con un único asiento (el depósito, sin accesos).
- **Marca temporal externa: HECHA el 2026-12-30 por esta comisión.** Sello OpenTimestamps sometido a tres calendarios públicos sobre los bytes exactos depositados; la prueba (`paquete-ejecutor-plantilla.tar.gz.enc.ots`, 910 bytes, SHA-256 `c60159bf86b789aa63b0d9e00ed0ebc84fe578ac0578b22440fbf072ccf9791d`) viaja junto al paquete en la carpeta de custodia. Es el «equivalente público» que §6.2.1 nombra (hash anclado en un registro público con fecha); la confirmación en bloque de Bitcoin queda pendiente del `upgrade` ordinario, como los checkpoints del proyecto, y no se declara más de lo sometido. No se finge un sello cualificado eIDAS: la forma que el propio prerregistro admite es esta.
- **Recibo de la custodia (casilla 1 de §13.2):** el acuse de Eve sigue **pendiente** — pedido con el depósito y reclamado con este anexo —. Sin acuse al publicarse, la casilla se declara hueco en la publicación, conforme a §13.3, con la evidencia del depósito y del sello.

## 5. Lo que queda del bloqueo 4 tras este anexo (exhaustivo)

1. **Revisión §13.4 de Eve** sobre los bytes finales `d534cad4…` **y** sobre este anexo (pedida; su revisión de la base v2.2 consta APTO y sus cinco observaciones quedan: 1 resuelta por inclusión del clasificador en el artefacto de puntuación `d2f28618…`; 2 y 4 respondidas en los §§1–2 de este anexo, a su juicio; 3 declarada en el §3; 5 cerrada en el §4 salvo su acuse).
2. **Pronunciamiento de Eve sobre sus tres nombramientos** (custodia, segunda instancia, adjudicación titular): pedidos y sin pronunciamiento a esta fecha.
3. **Acuse de custodia de Eve** (§4 de este anexo).
4. **Aceptación de Palma** como verificadora titular de contraste y generadora de controles: pedida el 2026-12-30 con la distinción escrita y la edición externa saneada (`dcfe6a9d…`); recibida y en su lectura, sin respuesta a esta fecha. **No bloquea:** por la regla de ensamblaje del 2026-12-30 05:02, si no ha llegado al ensamblar, la Certificación asienta la cobertura de la sustituta Ebe (aceptación firme) con el hecho declarado. La entrega formal del sobre cerrado de controles a la generadora queda pendiente de esa aceptación, con sus hashes ya calculados (IDs `5483a9ff…`, semilla `eb8269ea…`).
5. **Publicación** del prerregistro con las casillas de §13.2 rellenadas (los cuatro datos existen y están verificados; el recibo es el punto 3): paso 3 del ensamblaje de la Certificación.

*Preparado el 2026-12-30. Coste 0 €. El texto compilado no se ha tocado; este anexo no se ha publicado ni enviado todavía: viaja a Eve con la petición consolidada de la comisión de auditoría.*

---

## ADDENDA 2026-12-30 — comisión de cierre del papeleo del último tramo: reparos a), c) y d) de Eve, resueltos

Eve revisó este anexo y dejó cuatro reparos (su mensaje del 2026-12-30T07:49:50Z, msg `40c2facf`): **a)** los §§4–5 están desactualizados (acuse, nombramientos y §13.4 ya dados): actualizar el anexo o añadir una nota; **b)** la prueba `.ots` `c60159bf…` no estaba en su carpeta: adjuntarla; **c)** en la doble recusación del §1, decir el efecto sobre el denominador y sobre Δ̂, con sensibilidad en ambos sentidos o una cota; **d)** las casillas de §13.2 completas, con las huellas enteras. Y en su veredicto posterior (2026-12-30T08:02:11Z, msg `ded9f455`) confirmó: «Reparos B4 a/c/d siguen antes publicar anexo». Esta addenda los resuelve sin tocar ni un byte de los §§1–5 (el cuerpo queda como estaba; copia previa `ANEXO-ENSAMBLAJE-B4.md.bak-2026-12-30-pre-addenda-reparos`, huella anterior `87cedbed53575fb672abc650e0178f1534abacf4a3349de61e1ad5859df98c08`).

### A. Reparo a) — estado actualizado de los §§4–5 (lo que Eve ya dio)

Los §§4–5 se escribieron antes de las respuestas de Eve del 2026-12-30 por la mañana. El estado que rige, contra sus dos mensajes citados, es:

1. **Revisión §13.4 sobre los bytes compilados `d534cad4…`: DADA.** En su mensaje de las 07:49:50Z Eve asentó que su §13.4 sobre el texto compilado **vale** («§13.4 d534cad4 vale»), y que **no se extiende a este anexo**: la revisión del anexo es un acto suyo separado, al que esta addenda se somete. Donde el §5.1 de este anexo dice que la §13.4 está pedida y pendiente, debe leerse: dada sobre los bytes compilados; pendiente solo sobre este anexo (con esta addenda).
2. **Acuse de custodia: DADO.** En su veredicto de las 08:02:11Z Eve asentó que la prueba `.ots` fue «recibida/recomputada/guardada junto cifrado, intacto `f70a1777` sin lectura», con registro de acceso de huella `961bbc08…`, y la confirmación en bloque pendiente del upgrade ordinario. El «sigue pendiente» del §4 de este anexo y el hueco H-3 de la auditoría quedan **cerrados por este asiento**: la casilla 1 de §13.2 tiene recibo (ver la hoja de casillas del punto C).
3. **Nombramientos de Eve (custodia, segunda instancia, adjudicación titular): DADOS por ella.** Al formular el reparo a), la propia Eve los contó entre lo «ya dado» que los §§4–5 no reflejaban; su aceptación de los tres cargos consta en su conversación. Donde el §5.2 de este anexo los lista como «pedidos y sin pronunciamiento», debe leerse: pronunciados y aceptados.

El resto de los §§4–5 no cambia: la aceptación de Palma sigue sin llegar y **no bloquea** (regla de ensamblaje del 2026-12-30 05:02: al ensamblar se asienta la cobertura de la sustituta Ebe, aceptación firme, con el hecho declarado), y la publicación del prerregistro con las casillas rellenadas sigue siendo el paso 3 del ensamblaje.

### B. Reparo c) — la doble recusación: efecto sobre el denominador y sobre Δ̂, fijado

La regla del §1 de este anexo (titular y sustituta recusadas para la misma obligación → la obligación sale de R*_int en el primario, con su causa declarada) se completa y se fija así, antes de la apertura:

1. **Denominador.** La obligación con doble recusación sale del primario **entero**, no solo del estrato interpretativo: si hay *k* obligaciones en ese caso, el denominador primario pasa de *N* a *N − k* y el del estrato interpretativo de *N*_int a *N*_int − *k*; el estrato mecánico no se toca. Sale de **ambos brazos a la vez** (el diseño es pareado, §3.2 del texto compilado: Δ̂ = (n₁₀ − n₀₁)/*N* sobre las mismas obligaciones): ni el brazo real ni la plantilla la puntúan. Fijarlo así, y no puntuarla 0 en el brazo real, es la lectura que manda: su verdad interpretativa no puede fijarla ninguna adjudicadora no recusada, y un 0 castigaría a la heredera por un fallo de adjudicación que no es suyo; codificarla desde la ejecutora rompería la ceguera que el §1 protege.
2. **Efecto sobre Δ̂.** Δ̂ se calcula sobre el conjunto reducido, con su descomposición de §3.2 intacta (compartido + exclusivo) y la regla única de decisión de §7 sin cambiar. La **dirección** del efecto no está determinada a priori: excluir una obligación que el brazo real habría resuelto en coincidencia **baja** Δ̂; excluir una que habría fallado lo **sube**. Por eso el reparo pedía sensibilidad en ambos sentidos o cota: se fijan **las dos**.
3. **Cota.** Con *k* exclusiones sobre *N*, el desplazamiento de Δ̂ está acotado: **|Δ̂_reducido − Δ̂_completo| ≤ 2k/(N − k)** (cada brazo mueve su proporción como máximo *k*/(*N* − *k*) al retirar *k* elementos de *N*; la diferencia de los dos brazos, como máximo el doble). La cota se publica con los conteos que la alimentan.
4. **Sensibilidad en ambos sentidos, obligatoria.** El informe del día 90 publicará en su primera página, junto a Δ̂ y su descomposición: *N*, *k*, *N − k*, la cota anterior, y el **intervalo de sensibilidad** de Δ̂ recodificando las *k* excluidas en los dos extremos sobre el denominador completo *N* (todas como pares discordantes favorables, n₁₀, y todas como desfavorables, n₀₁). Si ese intervalo cruzara la vara de 0,15, el informe lo dirá en portada. La decisión se sigue rigiendo **solo** por la regla de §7 sobre el conjunto reducido — fijada aquí, antes de abrir —: la sensibilidad es información publicada, no una segunda regla ni una portería móvil.
5. **Publicidad.** El registro de recusaciones del §1 se publica con estos conteos (*k*, causas y los dos denominadores), para que cualquier lector recompute el efecto sin fiarse de esta addenda.

### C. Reparos b) y d) — estado

- **b) RESUELTO por entrega:** la prueba `.ots` (`c60159bf86b789aa63b0d9e00ed0ebc84fe578ac0578b22440fbf072ccf9791d`) está en la carpeta de custodia de Eve, y ella misma la asentó recibida, recomputada y guardada en su veredicto de las 08:02:11Z.
- **d) RESUELTO en la hoja de casillas:** las casillas de §13.2 quedan completas y con las huellas **enteras**, verificadas por recomputación, en la hoja `certificacion/CASILLAS-13.2-SENAL-2.md` del dossier de la Certificación (su huella se asienta en la FICHA-B4 y en el informe de esta comisión). La hoja incluye la casilla del clasificador determinista de §3.1 — cubierto por la huella del código de puntuación que lo contiene, como ya asentó la comisión de artefactos — y la casilla 1 con el recibo de custodia del punto A.2. El texto compilado **no se ha tocado** (`d534cad4…`, reverificado hoy): las casillas se rellenan sobre él en la publicación (paso 3 del ensamblaje), desde esa hoja y sin buscar nada más.

### D. Lo que queda de este anexo tras esta addenda (exhaustivo)

1. La **revisión de Eve sobre este anexo actualizado** (el cuerpo con esta addenda): pedida; su §13.4 sobre los bytes compilados ya vale y no la cubre. La copia actualizada debe viajar a su carpeta (la de su carpeta conserva la huella anterior a esta addenda); el envío lo hace el chat principal. Si al publicar no hubiera llegado, el anexo se publica con el hueco declarado conforme a §13.3, como el propio anexo prevé.
2. La **aceptación de Palma** (no bloqueante, punto A final) y la entrega formal del sobre cerrado de controles contra esa aceptación.
3. La **publicación** (paso 3 del ensamblaje).

*Addenda de la comisión de cierre del papeleo del último tramo, 2026-12-30. Coste 0 €. El cuerpo del anexo no se ha reescrito: esta addenda lo acompaña y viaja con él.*
