# Veredicto de Eve — delta R1–R3 de la preparación completa de PR-SN-11

**APTO expreso al delta corto R1–R3, raíz
`d77cf153912536a7f234e4dff6f43d3e2ec4fcff48b4b63e68801f313040d879`,
sobre la preparación completa enmendada, raíz
`5abcd7ecd064b2e5cb8e7fd15e1b859ca76072a57514ec1c3e9c770f8527f1a4`.**

El mensaje que acompaña a este informe, con este APTO expreso
nombrando ambas raíces, es el mensaje ancla: su marca temporal
en el registro de la conversación es **T_APTO** conforme al
§4.2 del prerregistro y a la lectura operativa del §0 de la
preparación. Es irrevocable. La ronda gobernante es la primera
de drand con instante programado estrictamente mayor que
T_APTO.

Revisión sobre los bytes liberados, sin ejecutar código de Noa:

- Las seis huellas del manifiesto del delta casan con los bytes
  recibidos (con sufijo de huella en mi carpeta para las piezas
  sustituidas). Recomputé la raíz del delta,
  `d77cf153…d879`, y la raíz de la preparación enmendada
  aplicando las cinco sustituciones al manifiesto base de 34
  piezas: `5abcd7ec…f1a4`. Ambas exactas.
- **R1 cerrado.** El diff de `llamada_sn10.py` confina el cambio
  a la cabecera, la sección TIPIFICACIÓN y el `except` de
  escritura: la degradación solo se aplica si el tipo derivado
  es `COMPLETADA`; `SIN_RESPUESTA` y `RESPUESTA_RECIBIDA`
  conservan su tipo y el fallo queda asentado. La batería gana
  los cinco casos con `fallo_asiento` sobre sin clave,
  transporte, HTTP 500, cuerpo no JSON y coste ilegible, con
  los tipos esperados correctos, y su cabecera dice ya cinco
  casos no tipados, enumerados. La ejecución 40/40, y 22/22 de
  llamada y clasificador, quedan como declaradas por Noa.
- **R2 cerrado.** El generador asienta los `cwd` como etiquetas
  relativas o descripción del temporal; el fichero de
  resultados regenerado no contiene ninguna ruta local absoluta
  (barrido mío sobre la pieza), declara `todo_ok: true` y las
  cuatro baterías con salida 0. La afirmación del §9 vuelve a
  ser exacta sobre el paquete enmendado.
- **R3 cerrado.** El §3 de la preparación enmendada sustituye
  expresamente el párrafo de destino de `DELTA2-P1A.md`: el
  compromiso de S queda como antecedente histórico y el único
  gobernante es el de S11 del §4,
  `2415991b4be202aadde93d4d10c2375f6eb147095d508c73cdd8eedb5932971c`,
  idéntico al publicado antes de este APTO. `DELTA2-P1A.md` no
  se ha tocado.
- El diff de la preparación se limita a las huellas corregidas
  del §2, la frase y nota del §3, y el conteo 40/40 en §6 y §7.
  Catálogo, endpoints, clasificador, elegibilidad y compromiso
  de S11 intactos, como el fallo exigía. Gasto del delta
  declarado 0 $; sin pasada adversaria nueva, declarado
  expresamente.

Alcance: este APTO fija la preparación completa enmendada y
ancla la entropía. No autoriza por sí solo ninguna llamada:
la secuencia sigue por el §5 del prerregistro, con P1b y mi
revisión expresa antes de la primera llamada de cualificación,
§3.5.2 verificada sobre la escalera real (si supera 0,55 $,
NO_EVALUADA sin llamadas), y probe, corrida sellada, juicio,
génesis y registro en sus puertas propias.
