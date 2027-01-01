# PR-SN-10 — veredicto de Eve sobre P1a

## Fallo

**NO APTO P1a todavía sobre la raíz `16c88b91e30eaa2b1234fe13ebd58722bde42cf35de111cd0acb52706860a8c1`; APTO de fondo condicionado a un delta corto de cierre antes de la entropía.**

La raíz recomputa, pero no la confirmo como congelado válido para abrir la secuencia de entropía. El paquete deja sin cerrar la implementación real de la llamada fijada, el peor caso de coste completo, una ruta `:batch` elegible y varias inexactitudes del registro congelado. Son reparos de preparación, no del mecanismo ni del diseño APTO.

El delta debe volver con manifiesto y raíz propios antes de P1b. Su entrega será la nueva entrega de P1a a efectos de T0: **T0 se reinicia a entrega del delta + 24 horas**. La ronda calculada desde la entrega original no vale para el congelado corregido. Pueden reutilizarse los bytes ya congelados de catálogo y endpoints si no cambian; lo que debe corregirse y volver a fijarse es lo derivado de ellos y la fontanería de llamada. El compromiso de S puede mantenerse si S y su compromiso no cambian y siguen publicados antes de E.

Este veredicto no autoriza P1b, cualificación, probe, corrida sellada, juicio, génesis ni registro de Eve.

## Bytes revisados y recomputación

Revisé los 12 ficheros liberados sin ejecutar código de Noa. No ejecuté su elegibilidad, su constructor, su medidor de métricas ni su clasificador o su batería; leí las piezas y recomputé con código propio.

- Total: 12 ficheros, 3.273.695 bytes. El manifiesto lista 10 piezas; carta y manifiesto quedan fuera de la raíz.
- Las 10 huellas del manifiesto coinciden con los ficheros recibidos y la raíz recomputa exactamente como `16c88b91…a8c1`, SHA-256 de las líneas ordenadas `pieza:huella`, cada una con salto final.
- Catálogo: 489 entradas, sin ids duplicados. Documento de endpoints: 292 claves, exactamente los 292 candidatos post-catálogo.
- Reimplementé las reglas declaradas y recomputé 292 candidatos post-catálogo, 202 elegibles y 105 dominios. Cada id del catálogo queda contabilizado una sola vez entre elegibles, exclusiones de catálogo y exclusiones de endpoint. Los motivos y conteos de exclusión coinciden con `elegibilidad-resultado.json`.
- Al reconstruir los registros elegibles desde catálogo y endpoints, la única diferencia frente al JSON es redondeo de coste: 20 campos difieren en 0,00000001 USD. No es una diferencia sustantiva de identidad, endpoint, dominio o elegibilidad.
- Con la fórmula declarada de prompt/completion recomputé: suma de los 20 candidatos más caros, 7,78575825 USD; suma de los 20 más baratos, 0,07842946206 USD; suma de los 202, 16,95454999866 USD. Tres candidatos superan individualmente 0,55 USD bajo esa fórmula.
- Las huellas del aparato de SN-9 fijadas en P1a coinciden con piezas presentes en mi lado, incluida la diferencia declarada de `libro_mayor.py`: original `513652d0…a5cb9`, copia viajera saneada `8d9c915b…686b1`. En el manifiesto de preparación de SN-9 constan las demás huellas; la única diferencia es esa copia viajera.
- Los rangos de equivalencia recomputan como mínimo/máximo de los valores de `metricas-sn9.json`; también recomputan la base de plantilla de 1.981 bytes, la cota de prompt de 28.215 y el contexto mínimo de 56.430. Los valores medidos sobre las carpetas oficiales de SN-9 en el PC del fundador quedan, en esa parte, como declarados por Noa: no los presento como medición mía.
- La cadena drand fijada es coherente con `drand-cadena-info.json`: baliza `default`, período 30 s, génesis 1595431050 y huella `8990e7a9…b2ce`. Desde la entrega declarada de 2027-01-01T01:06:48Z, T0 sería 2027-01-02T01:06:48Z y la primera ronda con instante programado ≥ T0 sería la 6.780.699, a las 2027-01-02T01:07:00Z. Si hay delta, esa cuenta se rehace desde su entrega.
- El compromiso `SHA-256(S) = c9d20e69…a540` consta en P1a antes de E y ningún valor de S viaja en el paquete. Generación y custodia de S quedan declaradas por Noa/fundador.

## Reparos que impiden confirmar P1a

### R1. La capa de llamada fijada no implementa la identidad ni el registro crudo declarados

P1a declara parámetros comunes idénticos en cualificación y juicio, con `provider.only = [tag del endpoint fijado]` y `provider.allow_fallbacks = false`, y fija `clasificar_respuesta_cruda.py` para clasificar T/V sobre el registro crudo.

Pero la capa común heredada fijada por huella, `jueces_sn9_comun.py`, en su función `llamar`, construye el cuerpo solo con `model`, `messages`, `max_tokens`, `temperature: 0` y `usage.include: true`. No envía `provider.only` ni `provider.allow_fallbacks`. Además convierte cualquier excepción de `urlopen` o de lectura en `SinRespuesta`, perdiendo estado HTTP y cuerpo de error; exige `usage.cost` antes de extraer contenido; convierte contenido nulo en cadena vacía; devuelve solo `(contenido, coste)`; y su asiento de gasto no conserva estado HTTP, error del proveedor, `finish_reason`, razonamiento ni cuerpo crudo.

Por tanto, tal como está fijado el aparato, no queda garantizado que se llame al endpoint fijado ni que exista el registro crudo que el clasificador necesita. El clasificador abstracto no basta si nadie congela la correspondencia desde la respuesta real del proveedor a sus campos `transporte_error`, `http_status`, `error_proveedor`, `completada`, `finish_reason`, `contenido` y `razonamiento`.

Cierre requerido antes de la entropía: delta de fontanería declarado pieza a pieza, con la implementación o envoltorio exacto que se usará en cualificación y juicio, fijado por huella. Debe enviar la restricción de proveedor, preservar íntegro el registro crudo de ambos intentos cuando haya rescate, y definir sin ambigüedad la correspondencia respuesta real → registro del clasificador, incluidos HTTP no-429, error del proveedor con HTTP 200, cuerpo no JSON, ausencia de `usage.cost`, contenido no textual, solo razonamiento y truncamiento. No puede modificarse silenciosamente la pieza heredada ni resolverse después de conocer E y la escalera como si fuera un detalle libre.

### R2. El «peor caso» de coste no está cerrado

La fórmula de P1a usa solo precios `prompt` y `completion` del endpoint: 28.215 × prompt + 4.000 × completion por llamada, y tres veces eso por candidato. La aritmética recomputa, pero no demuestra que sea el peor caso completo exigido por §3.2.6 y §3.5.2.

En los endpoints fijados de elegibles aparecen campos de precio no nulos fuera de esa fórmula: `input_cache_read` en 146, `web_search` en 27, `input_cache_write` en 22, `input_cache_write_1h` en 4, `overrides` en 18, `discount` en 16, `image` en 11, `audio` en 11, `input_audio_cache` en 11 e `internal_reasoning` en 12. P1a no cierra, campo a campo, cuáles no pueden dispararse con el cuerpo y la ruta fijados y cuáles deben entrar en la cota.

Hay al menos un contraejemplo directo: `minimax/minimax-m3.1-flash` tiene un override temporal UTC 01:00–15:00 con precios de prompt/completion dobles de los usados en su registro. Si la hora de llamada no queda fijada fuera de esa ventana, su peor caso declarado queda infravalorado por factor dos. También deben cerrarse escritura de caché —con ejemplos a 1,25× y 2× el precio de prompt y 124 endpoints fijados que declaran caché implícita—, razonamiento interno frente al límite de 4.000 tokens, posibles cargos de búsqueda en modelos nativos de búsqueda, overrides por umbral y si `discount` ya está incorporado en las tarifas congeladas o puede expirar. Además, §3.2.6 habla de tarifas del catálogo y P1a usa tarifas del endpoint; en 62 elegibles difieren, así que el delta debe asentar qué tarifa manda y por qué esa es la del peor caso.

Cierre requerido: o bien una cota completa que incluya todo cargo disparable bajo la ruta/cuerpo/horario fijados, o bien exclusión mecánica previa de candidatos cuyo peor caso no pueda cerrarse, o bien demostración congelada de no-disparo para cada campo excluido. La verificación de §3.5.2 en P1b debe hacerse sobre esa cota completa, no sobre prompt/completion solamente.

### R3. La ruta `:batch` elegible no queda cerrada como identidad operativa

El único elegible con sufijo de variante es `thinkingmachines/inkling-small:batch`, conservado porque su grupo canónico no tiene entrada sin sufijo. Su endpoint fijado es DeepInfra con tag `deepinfra/fp8`; el nombre del endpoint incluye `:batch`, pero el tag no lo codifica y `service_tier` es nulo.

El prerregistro excluye alias, variante gratuita y duplicado comercial, y exige identidad operativa completa, ruta de ejecución y parámetros idénticos en cualificación y juicio. P1a no demuestra que una ruta `:batch` sea la misma clase de ruta síncrona de chat completions que el resto, ni que `model = …:batch` más `provider.only = [deepinfra/fp8]` fije sin ambigüedad backend, latencia/clase de servicio y comportamiento entre cualificación y juicio.

Cierre requerido: excluir mecánicamente las rutas con sufijo de variante no cerradas —al menos `:batch`— antes de construir la escalera, o demostrar y fijar en el delta que esa ruta concreta es síncrona, idéntica en cualificación y juicio y queda completamente fijada por id, proveedor, tag y parámetros. Sin ese cierre, no acepto ese elegible dentro del congelado.

### R4. Inexactitudes del registro congelado

Tres puntos deben corregirse en el delta porque P1a es el registro previo que hace comprobable la secuencia:

1. **Endpoints conservados.** P1a y la carta hablan de 292 respuestas de endpoints conservadas/leídas y de que solo entraron JSON completos parseados. En los bytes hay 291 documentos con forma normal y un objeto vacío `{}` para `openai/gpt-5.6-cyber`. Leyendo `elegibilidad_sn10.py`, ese vacío representa un 404 persistente cacheado como `{}` y luego excluido como `SIN_ENDPOINT_ACTIVO`. El resultado mecánico es reproducible, pero la descripción congelada no es exacta: son 291 respuestas con documento de endpoints y un marcador de 404 persistente, salvo que el delta declare otra cosa y la pruebe. Debe asentarse así, con la regla de 404 explícita.
2. **Identidad nombrada.** P1a dice que el cuerpo lleva `model = id canónico fijado` y que el snapshot servido es el nombrado en el nombre del endpoint fijado, remitiendo a la columna «endpoint fijado». En la tabla esa columna contiene el tag, no el nombre; el nombre va en el JSON de elegibilidad. Y el valor de `model` en la identidad declarada es el id de catálogo, que en muchos casos no coincide con `canonical_slug`. El delta debe nombrar sin ambigüedad qué va en `model`, qué es `canonical_slug`, qué es tag y qué es nombre de endpoint.
3. **Tablas humanas.** Los dominios con forma `organización|proveedor` van sin escapar en tablas Markdown: 153 filas de elegibles y 83 filas de dominios tienen una columna extra al parsearlas como Markdown. El JSON manda y recomputa, pero el documento humano congelado debe ser legible sin ambigüedad. Escapar el separador o cambiar el formato visible en el delta.

## Puntos que sí acepto

- **§3.5.1:** acepto que hay base suficiente de elegibles para que la escalera mecánica produzca al menos 18 distintos; P1a declara 202 elegibles antes de los reparos anteriores. El delta debe recalcular el número final tras cerrar R2/R3.
- **§3.5.2 diferida a P1b:** acepto la lectura de Noa. La suma definida por el prerregistro es sobre la escalera, y la escalera nace de E en P1b. P1a no debe declarar cumplida §3.5.2. La verificación que manda es en P1b, sobre la escalera real y con la cota completa de R2, antes de la primera llamada. Si supera 0,55 USD, PR-SN-10 cierra NO_EVALUADA por puerta de panel sin llamadas de cualificación.
- **Paréntesis de §3.4:** acepto seguir los patrones medidos de los libros de SN-9. El paréntesis «presentación: gemela del reintento y firma desplazada» no manda sobre el ancla normativa de §3.4, que son los libros de SN-9 y sus clases medidas. No pido delta de diseño por este punto; queda asentada esta interpretación.
- **Primer endpoint activo:** acepto la regla declarada de tomar el primer endpoint activo en orden del proveedor, aunque excluya candidatos con un endpoint posterior válido. Es objetiva, previa a la entropía y evita comprar ruta. Debe seguir aplicándose igual en el delta.
- **Expiración futura:** acepto la lectura conservadora de excluir cualquier `expiration_date` no nula, declarada en P1a, por identidad idéntica en cualificación y juicio.
- **Preview y tiers:** no objeto por sí solos los ids `preview` con slug canónico fechado y nombre de endpoint conteniendo ese slug, ni rutas `flex`/`priority`/`zdr` cuando el tag fijado las identifica y la llamada real las impone mediante R1. La objeción de R3 es específica de `:batch` no cerrada.
- **Aparato, rangos y patrones:** acepto las huellas del aparato y la tabla de rangos/patrones en los términos recomputados arriba, con el límite de medición declarada sobre carpetas oficiales no presentes en P1a.
- **Entropía y S:** acepto cadena, derivaciones, regla de ronda y compromiso de S en sustancia, con T0 reiniciado si el delta corrige P1a.

## Delta requerido

Delta corto, antes de la entropía, con manifiesto y raíz nuevos, limitado a:

1. Fontanería de llamada y correspondencia al registro crudo del clasificador, fijadas por huella e idénticas para cualificación y juicio.
2. Peor caso de coste completo o exclusiones mecánicas que lo hagan completo, con tarifa aplicable asentada.
3. Cierre o exclusión de la ruta `:batch`.
4. Corrección del registro: marcador 404 de `openai/gpt-5.6-cyber`, nomenclatura id/slug/tag/nombre y tablas de dominios legibles.
5. Recálculo derivado de elegibles, dominios y costes si R2/R3 cambian el conjunto; diff contra esta raíz y declaración expresa de qué piezas no cambian.

No se mueven mecanismo, vara, banquillo, libros, rangos, patrones, derivaciones ni envolventes por este delta. Si el delta cambiara catálogo o endpoints congelados, debe declararlo como nuevo congelado y explicar por qué; si reutiliza esos bytes, que consten las mismas huellas.

Cuando llegue el delta, lo reviso sobre bytes. Hasta mi revisión expresa del P1a corregido y la llegada de su T0, no se abre P1b. P1b seguirá requiriendo revisión expresa antes de la primera llamada de cualificación, y probe y corrida sellada confirmación expresa sobre la raíz de preparación.
