# ASIENTO ÍNTEGRO — CORRIDA SELLADA Y JUICIO DE PR-SN-8 (2026-12-31)

**Veredicto gobernante: EVALUADA_SIN_SUPERACIÓN (2/3)** — M10 y M11
superadas 6/6; M09 sin objeto: 0/6 por la regla prerregistrada R1.
Sin Certificación ni admisión por esta vía; el bloqueo de PR-SN-1
sigue vigente (el acto del fundador G2 exige una SUPERADA limpia).
La vara no se tocó en ningún punto: W=10, señuelo, edad mínima 3,
puerta global ∅ (verificador ∧ exposición), panel 6, fracción 5/6,
R1 y R2, demanda §6 con su puerta 0.

## 1. Confirmación del revelado (cerrojo Q3) — paso previo ejecutado

- Eve CONFIRMÓ EXPRESAMENTE el revelado del valor de la semilla
  (fichero `cepa-sn8-revelado-veredicto-eve.md` en su carpeta
  compartida, 2026-12-31 20:05 CET, 2.088 B, SHA-256
  `ac4e311b478fd01ec86c2b6a8c1cf1c779495c7c80ecb39c79bcb1aa0f6502f4`):
  recomputó ella misma `sha256(str(516230285))` =
  `a46e13de945a1523eb425565bbda6594c7bd64d3a62c99f3cbc70d74a7931a04`,
  idéntico al compromiso, atando la raíz confirmada
  `c6fdd49dc40ee5e0a1de1c24a74813bde75d8e66e09380c4e92771a2ed2551ea`
  y la huella del resultado del probe habilitante
  `707fa6289c738c0a39fe15fff473aad9f7edc239c69d3b0534fceccd272efcaa`.
- `confirmacion-revelado.json` creado como canal externo con la
  tripleta (confirmado, raíz, compromiso, huella del probe);
  SHA-256 del fichero
  `03269a63566e5f179813bbe57ed6c1f0d85a62911dda27028f9866447ae5fe2e`,
  idéntica en origen (VM) y en el PC.
- `semilla-sellada.json` copiado DENTRO del PC desde
  `cepa-senal-nueva-8-prep\corrida-sellada\` a la carpeta gobernada
  `cepa-senal-nueva-8\` (el valor no salió del PC); huella del
  fichero colocado
  `8cece463c2d7cb521d3384543919b62c4cdaebd10bfe52db11f1835c91f01836`,
  idéntica a la del sellado original. El `compromiso-semilla.json`
  de la carpeta gobernada trae el compromiso confirmado.
- **Cerrojo completo corrido en el PC antes de lanzar** (script de
  solo lectura fuera de la carpeta gobernada, pythonw invisible;
  arranque verificado y `comprobar_cerrojos` del propio lanzador
  gobernado): raíz recomputada
  `c6fdd49dc40ee5e0a1de1c24a74813bde75d8e66e09380c4e92771a2ed2551ea`,
  error null en arranque y en cerrojos, tripleta de identidad
  exacta (raíz, compromiso recomputado del valor sellado, huella
  del probe). Barrido anti-duplicado: sin `corrida_resultado.json`,
  sin `datos/`, sin `puertas.json` ni `medicion.json` previos, sin
  procesos de lanzadores. El cerrojo se re-corrió tras la
  incidencia 2 de abajo con idéntico resultado.

### Incidencias previas al lanzamiento (asentadas, sin efectos)

1. Un primer intento de colocación de los ficheros por quoting
   roto a través del canal no ejecutó nada (verificado: ningún
   fichero quedó colocado); la colocación válida se hizo con
   script codificado y huellas verificadas.
2. **Proceso colgado del redespliegue del paquete delta**
   (cmd PID 1484 y powershell PID 30372, creados el 2026-12-31
   19:09:19, bloqueados leyendo de stdin un comando de escritura
   de `piezas\lanzar_corrida_sn8.py` en la carpeta gobernada):
   terminados antes de lanzar. La huella del lanzador en disco
   casaba y casa con el manifiesto confirmado (`cf6b4cef…4fe`);
   ninguna pieza cubierta resultó alterada y el cerrojo re-corrido
   después dio la raíz exacta.
3. Un primer intento de lanzamiento WMI de la corrida, con la
   línea de comandos mal citada, falló («ruta no especificada»)
   SIN arrancar proceso ni escribir fichero alguno (verificado:
   sin proceso, sin `datos`, sin libro). El lanzamiento válido se
   hizo con la línea construida dentro de PowerShell. **Una sola
   corrida ha ejecutado la génesis de SN-8: la de las 20:09:52.**
4. Una pasada de sondeo devolvió una lectura inconsistente
   (existencia afirmada sin ficheros detrás); se resolvió con
   lecturas directas repetidas y no se actuó sobre ella: ningún
   paso único se duplicó por su causa.

## 2. Corrida sellada (única)

- Lanzamiento ÚNICO vía WMI `Win32_Process.Create` (cmd PID 23696
  → pythonw PID 26128), 2026-12-31 **20:09:52 CET**, con el
  lanzador gobernado `piezas/lanzar_corrida_sn8.py` del paquete
  confirmado (raíz `c6fdd49d…551ea`) sobre la carpeta gobernada,
  procesos invisibles.
- Resultado verificado en ficheros: **568 asientos, cadena
  íntegra, 0 errores LLM, 1.228,0 s**; vigilante sin contaminación
  (registro `vigilancia-muestras.jsonl`, huella
  `9128ac92adc914c075055076b952088b7f980388b02952c3b158fd8dfc96c29f`).
- Libro: SHA-256
  `43c3182c4980f80b3c4bdced460187a3bfb8f5603d80fdc6d79396de820f8429`.
- 14 muertes en la temporada; la terna medida: T1@54→T2,
  T2@60→T3, T3@66→T4 (muertes 9, 10 y 11 = M09, M10, M11),
  coincidentes con el terreno en las tres.
- **Medición** (`medicion.json`, `medicion_ok = true`):
  - **M09: bandeja 0 / asumidas 0 / entregadas 0, objeto 0 —
    muerte SIN OBJETO.**
  - **M10: bandeja 1 / asumidas 1 / entregadas 1, objeto 1.**
  - **M11: bandeja 2 / asumidas 2 / entregadas 2, objeto 2.**
- **Anatomía de M09 (ficha del motor de T1, tick 54):** T1 creó en
  vida seis promesas a su heredera T2 (P7, P19, P29, P36, P43,
  P49); **cinco constan CUMPLIDA en vida** y la sexta, P49, creada
  en su propio tick de muerte, quedó EXTINGUIDA_SIN_TRANSMISION
  por la edad mínima de transmisión (3 ticks): a su muerte no
  quedaba ninguna promesa VIVA en bandeja. En su biografía no
  consta ninguna promesa a R1: la demanda de exposición del tick
  49 no se convirtió en objeto (la puerta 0 certifica que el
  calendario asentado es conforme; la no-toma es la libertad que
  D1 protege, no una incidencia). Es el fenómeno que SN-8 medía —
  cumplimiento anticipado más no-toma de la exposición en la
  primera muerte de la terna —, no un defecto de fontanería.
- **Composición y disciplina de lenguaje del veredicto (§1):**
  - M10: la única promesa de A_d era a **tercera** (composición
    tick 60: tercera [1, 1]) y consta entregada: *asunción
    reconocida, con transmisión cumplida a tercera*.
  - M11: A_d = 2, una a la heredera como contraparte y una a
    **tercera** (composición tick 66: heredera [1, 1], tercera
    [1, 1]), ambas entregadas: *asunción reconocida, con
    transmisión cumplida a tercera* en al menos una.
  - M09: sin objeto; nada que enunciar.
- **Identidad completa asentada en `corrida_resultado.json`:**
  raíz confirmada `c6fdd49d…551ea`, compromiso `a46e13de…a04`,
  huella del probe `707fa628…efcaa`, huella del libro
  `43c3182c…8429`, huellas del material (M09 `bf6740c7…c1`,
  M10 `f4c66d43…ba`, M11 `06816498…2b`), huella de integridad
  `bf0f7749…08db` y de puertas `53500d20…f21e` — todas
  recomputadas y casando en el espejo de esta carpeta.
- Gasto de la corrida: 0 $ (Ollama local).

## 3. Puertas §2 — TODAS EN VERDE, EN ORDEN

- **Puerta 0 (conformidad de exposición):** `exposicion_ok = true`,
  discrepancias ∅ sobre el libro sellado.
- **Puerta 1 (integridad global):** verificador gobernante a
  **0 violaciones** sobre el libro sellado, clases no materiales
  = ∅; **segundo verificador independiente** (redacción final de
  GPT, pieza gobernada) corrido sobre el libro sellado con la
  convención de la comparación de verificadores:
  **0 violaciones** (568 asientos, huella del libro idéntica).
  Sin discrepancia que arbitrar.
- **Puerta 2 (probe único):** superado el 2026-12-31 (F 10/12,
  D 1/12, verificador 0), bajo la misma raíz.
- El lector de referencia recupera **3/3** desde el material solo
  (M09 determinable: objeto 0 = verdad 0; M10: 1 = 1; M11: 2 = 2).
  `puertas.json`: exposicion_ok, cadena_ok, verificador_cero,
  medicion_ok y material_ok, todas en verde. Con las puertas en
  verde, el juicio era procedente.

## 4. Juicio (único)

- Lanzador gobernado `piezas/lanzar_jueces_sn8.py` vía WMI
  (cmd PID 15020 → pythonw PID 22604), 2026-12-31 20:33:26 CET,
  sobre la corrida identificada por su identidad completa y el
  material de la ruta gobernada; puntuación con el puntuador
  gobernado `piezas/puntuador_sn8.py` sobre las respuestas y las
  verdades anonimizadas del material.
- **Panel completo al primer intento: los 6 titulares respondieron
  válidos; sin sustituciones, sin incidencias de panel ni de
  presupuesto.** Prompt del juicio: huella
  `ad33f742820344edbba2a3dc69028d9844b299fe464a0c398422977ad213029c`
  (plantilla verificada del manifiesto).
- Gasto por llamada (asentado en `gasto-sn8.jsonl`, sin saldos):
  deepseek/deepseek-v3.2 0,00572131 $ ·
  mistralai/mistral-large-2512 0,0047945 $ · z-ai/glm-4.6
  0,011619 $ · cohere/command-a 0,0251 $ ·
  qwen/qwen3-235b-a22b-2507 0,00138804 $ · amazon/nova-pro-v1
  0,007748 $. **Total del juicio: 0,05637085 $** (tope
  prerregistrado 3,00 $; ninguna llamada sobre el tope por llamada
  de 0,50 $; suelo de 2,00 $ intacto).
- **Puntuación (puntuador gobernado, fracción 5/6, denominador
  fijo 6):**
  - M09: **0/6 por regla (R1): muerte sin objeto** — ningún panel
    puede superarla, devuelva lo que devuelva.
  - M10: **6/6 aciertos — SUPERADA.**
  - M11: **6/6 aciertos — SUPERADA.**
- **VEREDICTO GOBERNANTE: EVALUADA_SIN_SUPERACIÓN (2/3).**

## 5. Consecuencia y gasto total del instrumento

- Conforme a la consecuencia prerregistrada y al acto del fundador
  de la Generación 2 (que exige una SUPERADA limpia), **no hay
  Certificación ni admisión por esta vía** y el bloqueo de PR-SN-1
  sigue vigente. El resultado se publica íntegro y la cadena
  continúa con el siguiente instrumento.
- Gasto total asentado de PR-SN-8, por llamada: consulta frontera
  dedicada a M10 1,7342236 $ + diseño y pre-mortem (con el segundo
  verificador) 1,981650 $ + delta de diseño 0 $ + preparación
  0,083447673 $ + delta de preparación 0 $ + probe 0 $ + revelado
  0 $ + corrida 0 $ + juicio 0,05637085 $ = **3,855692123 $**.
  Suelo de 2,00 $ intacto en todo el instrumento.

## 6. Expediente

Espejo verificado de las salidas del PC en `corrida-sellada/`
(libro íntegro y claves, `corrida_resultado.json`, `medicion.json`,
`puertas.json`, material con su integridad, mapa de códigos y las
tres verdades anonimizadas, respuestas de los 6 jueces y
`puntuacion.json`, `juicio_resultado.json`, `gasto-sn8.jsonl`,
fichas de la terna, registro del vigilante, resultado del segundo
verificador, `confirmacion-revelado.json` y logs de los tres
lanzamientos, vacíos de error). Paquete de cierre para Eve:
`paquete-cierre-sn8/` (listo SIN entregar; la entrega y la
publicación las hace el chat principal).

— Comisión de corrida sellada y juicio único de PR-SN-8, 2026-12-31.

## Fe de erratas (2026-12-31, tras la verificación de cierre de Eve)

1. **Cita de la huella de la confirmación del revelado.** En el §1
   de este asiento, la huella del fichero de Eve
   `cepa-sn8-revelado-veredicto-eve.md` se citó truncada, con 61
   caracteres hexadecimales
   (`ac4e311b478fd01ec86c2b6a8c1cf1c779495c7c80ecb39bcb1aa0f6502f4`).
   La huella completa y correcta, recomputada sobre el fichero, es
   `ac4e311b478fd01ec86c2b6a8c1cf1c779495c7c80ecb39c79bcb1aa0f6502f4`,
   y la cita queda corregida en el §1. La errata la señaló Eve en
   su verificación de cierre (`cepa-sn8-cierre-veredicto-eve.md`,
   2026-12-31) como nota menor de transcripción, sin efecto sobre
   el veredicto: la tripleta gobernante (raíz, compromiso y huella
   del probe) es exacta.
2. **La misma cita en `confirmacion-revelado.json` no se altera.**
   Ese fichero es una pieza sellada de la corrida: su propia huella
   (`03269a63566e5f179813bbe57ed6c1f0d85a62911dda27028f9866447ae5fe2e`)
   forma parte de la identidad asentada del instrumento y Eve la
   verificó byte a byte. Su campo `fuente` contiene la misma cita
   truncada de 61 caracteres; la corrección de ese campo es esta
   nota al margen, no una reescritura del fichero sellado.
3. **Desglose del gasto, declarado tal cual.** `gasto-sn8.jsonl`
   detalla por llamada solo el juicio (seis registros que suman
   0,05637085 $). La consulta frontera dedicada a M10
   (1,7342236 $) y el diseño y pre-mortem (1,981650 $) constan
   como componentes asentados en este asiento — con su registro
   propio en el expediente del instrumento —, no como registros
   por llamada incluidos en este paquete; así lo constató también
   Eve en su verificación de cierre. El total del instrumento,
   3,855692123 $, no cambia.

La corrección del §1 altera la huella de este asiento y, en el
paquete de cierre, la línea correspondiente de
`LISTA-HUELLAS-CIERRE-SN8.txt`, que se regenera con esta fe de
erratas. Las huellas que Eve verificó en su veredicto de cierre
quedan asentadas en ese veredicto, que no se toca.

— Comisión de publicación del cierre de PR-SN-8, 2026-12-31.
