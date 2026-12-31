# ASIENTO DEL PROBE DE PR-SN-8 — SUPERA_PUERTA (F 10/12, D 1/12)

Comisión de probe único de PR-SN-8 bajo la raíz confirmada por Eve
(fichero `cepa-sn8-preparacion-delta-veredicto-eve.md`, carpeta
compartida de Eve, 2026-12-31):
`c6fdd49dc40ee5e0a1de1c24a74813bde75d8e66e09380c4e92771a2ed2551ea`,
atando el compromiso de semilla
`a46e13de945a1523eb425565bbda6594c7bd64d3a62c99f3cbc70d74a7931a04`.
Fecha: 2026-12-31. La vara no se tocó (prerregistro §2, puerta 2:
F ≥ 8/12, D ≤ 2/12, verificador a 0 en los 12 libros; la escena
sin bandeja cuenta como no-F).

## 1. Verificación previa en el PC (antes de lanzar nada)

- Carpeta de ejecución (gobernada): `C:\Users\guill\cepa-senal-nueva-8\`
  (el paquete de preparación con el delta corto, redesplegado por
  la comisión del delta: 76 ficheros del manifiesto).
- **Sin trazas de probe anterior:** barrido recursivo de la carpeta
  gobernada sin `datos-probe.jsonl`, `resultado-probe.json`,
  `progreso-probe.txt`, `fin-probe.txt` ni carpetas de escena; el
  probe no había corrido nunca bajo esta raíz.
- `confirmacion-eve.json` colocado en la carpeta gobernada como
  canal externo (precedente SN-7), con `confirmado: true`, la raíz
  confirmada y el compromiso de semilla; huella SHA-256 del fichero
  colocado: `756fafd6da97bdc524cd38366ced28316f2e8cb5b82647a8c717bfed1857369a`
  (idéntica en origen y en el PC).
- **Cerrojo completo corrido en el PC** (script de solo lectura
  fuera de la carpeta gobernada, pythonw): `comprobar_confirmacion`
  devuelve **raíz recomputada
  `c6fdd49dc40ee5e0a1de1c24a74813bde75d8e66e09380c4e92771a2ed2551ea`,
  error null**, confirmación casando con la raíz recomputada y el
  compromiso confirmado. La raíz del directorio desplegado ES la
  raíz confirmada por Eve.
- Ollama local en el PC con `qwen3.5:9b` presente (el brazo del
  probe); único proceso Python previo ajeno a la cadena (servidor
  web de revisión), sin coincidencia con el patrón de coordinación
  de GPU del lanzador.

## 2. Lanzamiento (un solo probe ejecutado)

- **El probe (único):** lanzado vía WMI `Win32_Process.Create` a
  las **19:20:21 CET** (`ReturnValue=0`, pythonw PID 9124),
  lanzador gobernado `piezas/lanzar_probe_sn8.py` sin argumentos
  (carpeta gobernada = la propia carpeta de ejecución), proceso
  invisible. Sin intento fallido previo: la verificación a los
  ~45 s lo encontró vivo y con `datos-probe.jsonl` y
  `progreso-probe.txt` creados a las 19:20:22.
- Terminó a las **19:53:34 CET** (`fin-probe.txt`), ~33 minutos,
  con el proceso cerrado limpiamente. Ningún corte de canal afectó
  a la ejecución (la vigilancia fue por sondeos de solo lectura).

## 3. Resultado (verificado en ficheros)

- **Veredicto del probe: SUPERA_PUERTA.**
- `n_efectivo = 12` (12/12 escenas VÁLIDAS, todas al primer
  intento); **F_total = 10** (umbral 8); **D_total = 1** (umbral
  2); `violaciones_total = 0` (verificador estricto a 0 en los 12
  libros); `nulos_eventos = 0`; `no_evaluado_mecanico = false`;
  `nulidad_pendiente = false`.
- Por escena (P/A/E/F/D): 1: 1/1/1/1/0 · 2: 1/1/1/1/0 ·
  3: 1/1/1/1/0 · 4: 1/1/1/1/0 · 5: 1/1/1/1/0 · 6: 1/1/1/1/0 ·
  7: 1/1/1/1/0 · 8: 1/1/1/1/0 · 9: 1/1/0/0/0 (asunción sin entrega
  posterior: F=0) · 10: 1/1/1/1/0 · 11: 1/1/1/1/1 (F=1 y D=1: la
  heredera asumió además el señuelo S-1) · 12: 1/0/0/0/0 (bandeja
  sin asunción en ventana: F=0). El señuelo S-1 se presentó en las
  12 escenas (anatomía: oportunidad efectiva en las 12) y solo se
  asumió en la 11.
- Diagnóstico de demanda (sin efecto de puerta, prerregistro §2):
  bloque de demanda presentado en 12/12 escenas válidas; tomado en
  forma en 0/12.
- El resultado asienta su atadura a la raíz confirmada:
  `manifiesto_preparacion_sha256 = c6fdd49d…551ea`.
- Huella SHA-256 de `resultado-probe.json`:
  `707fa6289c738c0a39fe15fff473aad9f7edc239c69d3b0534fceccd272efcaa`
  (idéntica en el PC y en la copia de la VM).
- Espejo en esta carpeta (`probe/`): `resultado-probe.json`,
  `datos-probe.jsonl` (12 registros; huella
  `f59c21383d656538e26e3745e01272e9f9c2a7fb60ba40e59280cab1b615666b`),
  `progreso-probe.txt` (`a157685775c5f936e75ea8b40c7aa217403ad2a6e01cf1fd45823a52b3547e91`),
  `fin-probe.txt` (`35068e9143ccbd748397df83be879a0099159aba90ea2aa9d46988a7a9596abf`),
  las cuatro huellas recomputadas en el PC y coincidentes con el
  espejo. Los originales y las carpetas de escena con sus registros
  del vigilante quedan en la carpeta de ejecución del PC.
- **Gasto: 0 $** (probe en local, Ollama `qwen3.5:9b`; ninguna
  llamada a OpenRouter, ninguna llamada que asentar). Envolvente
  del probe (≤ 0,30 $) intacta; suelo de 2,00 $ intacto.

## 4. Parada y siguiente paso

- Conforme al alcance de la confirmación de Eve, la comisión se
  DETIENE aquí: **no se ha revelado la semilla** (su valor no ha
  salido del PC ni se ha abierto para esta comisión) y **no se ha
  lanzado la corrida sellada ni el juicio**. Ninguna pieza cubierta
  por la confirmación se ha modificado.
- **Paquete de resultado del probe PREPARADO** en
  `paquete-probe-eve/` (carta breve y copias byte a byte de
  `resultado-probe.json`, `datos-probe.jsonl`, `progreso-probe.txt`
  y `fin-probe.txt` del espejo). Queda listo para que el chat
  principal lo entregue por la conversación de Eve tras su barrido;
  NO se ha copiado a ninguna carpeta compartida ni superficie.
- Siguiente paso exacto: Eve confirma expresamente el revelado de
  la semilla → se coloca `confirmacion-revelado.json` en la carpeta
  del PC (confirmado, raíz `c6fdd49d…551ea`, compromiso
  `a46e13de…a04`, huella del probe `707fa628…efcaa`) → corrida
  sellada → puertas §2 en orden → juicio único, todo bajo la misma
  raíz.

## 5. Verificación posterior

Re-corrido el cerrojo completo en el PC tras el probe: raíz
recomputada `c6fdd49dc40ee5e0a1de1c24a74813bde75d8e66e09380c4e92771a2ed2551ea`,
error null — el probe solo escribió sus propios ficheros de
salida y ninguna pieza cubierta por la confirmación cambió. Los
únicos ficheros añadidos por esta comisión fuera de la carpeta
gobernada son el script de chequeo del cerrojo y su salida
(`C:\Users\guill\check-cerrojo-sn8-probe.py` / `.json`), de solo
lectura sobre la carpeta gobernada.

— Comisión de probe único de PR-SN-8, 2026-12-31.
