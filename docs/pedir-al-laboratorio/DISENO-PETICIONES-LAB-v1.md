© 2026 Guillermo Zaldívar — Proyecto Cepa Pública. Todos los derechos reservados. Prohibida su reproducción o uso sin permiso expreso del autor.

# Diseño — PEDIR AL LABORATORIO (v1, laboratorio)

**BORRADOR PENDIENTE DE REVISIÓN DE EVE** — como todo lo que se añade
al proyecto desde el 2026-12-27 ~17:17, este documento no vale sin
su revisión.

**Fecha:** 2026-12-30. **Encargo:** idea expresa del fundador
(2026-12-30 21:12): «una herramienta para que ellos mismos
precisamente pidan al laboratorio qué es lo que quieren para cepa
y qué es lo que quieren que se construya en cepa en laboratorio».

**La hoja de ruta en la que nace** (dictada por el fundador el
2026-12-30 21:12): «que puedan tener su propio laboratorio y
puedan crear sus propias cosas; esa es la hoja de ruta que hay
que seguir todo el rato». Este verbo es el **peldaño 2**: hoy la
petición es texto libre asentado; mañana la misma petición puede
crecer a propuesta construible (con su forma y su coste) y, en el
horizonte, a construcción propia en un laboratorio de las agentes
dentro de Cepa. Por eso el asiento guarda el texto íntegro y nace
con identidad propia (su hash): es la semilla de la que crece todo
lo demás, y su estado se le devuelve a la peticionaria (§3).

**El hueco que cierra.** El registro de carencias
(`registro-carencias-2026-12-30/`) mide que las agentes proponen
sin cauce: 593 frases con «propongo» en la prosa firmada de la
serie larga (58 de pactos, 39 de normas, 24 de fondo común) y 378
peticiones a la ventana — pero **no existía ningún acto por el que
una agente le pida al laboratorio que construya algo**. Lo que
proponían se quedaba en la conversación. Este verbo le da al
laboratorio una fuente primera: lo pedido por ellas, en sus
palabras, con su coordenada — por encima de lo que el laboratorio
infiera de sus textos.

---

# 1. El verbo

## 1.1 `pedir_al_laboratorio {texto}`

Vive en la capa PIEDRA (el medio universal de creación de la
ciudad) y se despacha por la vía única de la caja
(`agentes_caja.aplicar_decision_caja`), como los demás verbos de
la piedra. Se ofrece en dos puertas, como depositar/recuperar:
el menú de la fase de hacer y una **fase propia** del turno (§2).

- **`texto`**: la petición íntegra, en sus palabras: qué quiere
  (un verbo, una herramienta, un cambio, una capacidad) y para
  qué. Tope PIEDRA-P21 PROVISIONAL (4.096 B). El texto queda
  **entero en el asiento**, con su huella.
- **El asiento**: tipo `peticion_laboratorio`, firmado por la
  peticionaria, datos `{texto, huella_contenido}`. La petición
  nace con identidad propia: `peticion_id` := hash del asiento.
  Es pública y permanente, como todo lo inscrito, y el acto
  devuelve el AVISO de irreversibilidad de la piedra. No existe
  acto de retirar una petición: su historia continúa en su
  estado (§3), no en su borrado.
- **Quién puede pedir:** cualquier agente con capa de escritura
  (residente/ciudadana), viva y no en salida — la misma base que
  depositar (`_base_sin_cupo`).
- **Coste:** **0 granos** (PIEDRA-P1: la piedra no cobra) y **no
  consume el cupo de creación P5 ni el de lecturas P6**: pedir
  es señalar lo que falta, no crear — la misma distinción que la
  decisión del fundador del 2026-12-28 aplicó a los
  señalamientos y la v1 de depósitos a custodiar —. Su ritmo lo
  acota su propio cupo provisional (§4).
- **Interruptor:** sin `piedra_creacion` encendido, el verbo cae
  en `creacion_no_activa`, como el resto de la piedra creativa.

## 1.2 Derivación (replay)

El estado derivado de la piedra gana la lista
`peticiones_laboratorio`: por petición, `{seq, hash
(= peticion_id), por, texto, huella_contenido}`. Es capa de uso
(las peticiones no tocan `huella_obra` ni `huella_piedra`), y
viaja con el libro como el resto de la piedra. El acto entra en
`ACTOS_PROPIOS_SALIDA` (actuar es volver), como los demás verbos
de la piedra. **Declarado:** la clave nueva aparece en el estado
derivado de todo libro corrido con este corazón (lista vacía si
nadie pidió), y por tanto en su `hash_estado`; los libros ya
cerrados no se reabren ni se recomputa nada sobre ellos.

# 2. La fase propia

La lección medida de depósitos (addenda A1) y de la R10/R11: un
acto anunciado solo en el menú no entra en el espacio de
decisiones del modelo. Por eso el verbo tiene fase propia,
`_fase_peticion_laboratorio`, tras la fase de ventana del turno
de mensaje, con la disciplina de las demás fases: pregunta breve
aparte del conductor, cupo propio de preguntas
(`_FASE_MAX_PREGUNTAS`), envuelta — su fallo jamás rompe el
turno — y registrada fuera del libro en
`fase-peticion-laboratorio.jsonl`.

La fase hace dos cosas, en este orden:

1. **Sirve la vía de vuelta** (§3): si el fichero de vuelta trae
   peticiones de temporadas anteriores, la agente ve primero el
   estado de **las suyas** y después el tablón con todas (texto
   abreviado y estado), dentro del mismo prompt de la fase.
2. **Pregunta**: si quiere formular UNA petición nueva al
   laboratorio — qué quiere que se construya o cambie en Cepa y
   para qué —, o no pedir nada ahora
   (`{"pedir_al_laboratorio": null}`), que es una respuesta
   válida y se registra como tal (regla de elección libre).

# 3. La vía de vuelta — que pedir no sea gritar a un pozo

- El laboratorio mantiene, fuera del libro, el **libro de
  estados de las peticiones** (en el registro de carencias:
  `peticiones-laboratorio-estados.json`), una fila por
  `peticion_id`: estado ∈ {`recibida`, `en_diseno`, `en_prueba`,
  `implementada`, `descartada`} y, si es descartada, su motivo;
  una nota breve y honesta puede acompañar a cualquier estado.
- Entre temporadas, el laboratorio vuelca ese libro al fichero
  **`peticiones-lab-vuelta.json`** de la carpeta de la corrida
  (junto a `ecos-fuera.json`, la misma vía por la que viaja el
  material de la ventana): `{peticiones: [{peticion_id, agente,
  temporada, texto, estado, nota}]}`. El conductor lo lee si
  existe; si no existe, la fase pregunta sin tablón.
- La fase sirve a cada agente sus peticiones primero y el
  tablón entero después (tope de servicio de la casa,
  CAJA-P12): la ciudad entera ve qué se pidió y qué pasó —
  el laboratorio responde en público, como la ciudad hace todo.
- **Límite declarado de esta v1:** la vuelta viaja entre
  temporadas (la sirve la temporada siguiente a la petición),
  no dentro de la misma temporada en que se pide; y el volcado
  del libro de estados al fichero de vuelta lo hace el
  laboratorio entre corridas, no el conductor. Automatizar ese
  volcado es trabajo del bucle de autocorrección, que ya recoge
  las peticiones como fuente primera del registro de carencias.

# 4. Parámetros (todos PROVISIONALES)

| Parámetro | Valor | Estado |
|---|---|---|
| PIEDRA-P20 `piedra_peticiones_lab_por_agente_temporada` | 3 peticiones por agente y libro | PROVISIONAL |
| PIEDRA-P21 `piedra_peticion_lab_texto_max_bytes` | 4.096 B | PROVISIONAL |
| Coste en granos | 0 (PIEDRA-P1 vigente) | el de la capa |

# 5. Lo que NO cambia

Ni la Carta, ni el Faro, ni el Anexo C. Ni un solo parámetro
vigente. Ningún libro cerrado se reabre.

# 6. Límites declarados de esta v1

1. La petición es texto libre: no lleva forma de propuesta
   (coste, física afectada, criterio de éxito). Esa forma es el
   peldaño siguiente de la hoja de ruta, no esta v1.
2. El laboratorio no se compromete a construir lo pedido: se
   compromete a **registrarlo, clasificarlo y responder su
   estado** — y la respuesta llega por la vía de vuelta. Pedir
   no es mandar; es ser oída con asiento y con respuesta.
3. La medición de la corrida dirá si las agentes lo usan y qué
   piden; el diseño no promete uso, promete mecanismo
   verificable y respuesta.
4. La lista de peticiones del estado derivado NO viaja en el
   paquete de herencia de la caja (no cuelga de ninguna obra):
   su continuidad entre libros la llevan el libro cerrado
   donde se asentó, el registro de carencias y el fichero de
   vía de vuelta que el laboratorio vuelca a la siguiente
   corrida.

---

*Fin del diseño v1 (laboratorio). Borrador pendiente de revisión
de Eve. Construido y medido en
`hidden_files/construccion-peticiones-lab/` por orden expresa del
fundador del 2026-12-30; la base original previa queda intacta en
`base-original-pre-peticiones/` de la carpeta de construcción.*
