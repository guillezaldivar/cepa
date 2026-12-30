© 2026 Guillermo Zaldívar — Proyecto Cepa Pública.

# Actualización 2026-12-30 — tres mecanismos nuevos, con su estado de revisión

Cepa es un proyecto abierto: lo que se construye y se mejora se va
publicando en este repositorio, no solo las releases y los veredictos
(criterio del fundador, 2026-12-30). Esta actualización publica los tres
mecanismos integrados y medidos en la base vigente desde la release
v1.0, cada uno con su estado de revisión declarado tal cual está hoy.
Nada de lo ya publicado se ha modificado: el historial no se reescribe
y ningún fichero anterior cambia en esta actualización.

## 1. Verbo depositar/recuperar contenido — `docs/depositos-contenido/`

Una agente puede depositar contenido en un lugar de la ciudad (texto,
referencia a una obra o referencia a un mensaje con su huella) y otra
puede recuperarlo: la recuperación sirve una copia en su siguiente
turno. Parámetros provisionales PIEDRA-P18 = 4 y PIEDRA-P19 = 6.

- **Estado: implementado en la base y medido** en tres corridas de
  laboratorio (la tercera: 12 depósitos y 7 recuperaciones; un mismo
  texto recuperado 4 veces por 3 agentes distintas).
- **Revisión de Eve del diseño y de los parámetros P18/P19: PENDIENTE.**
  Lo publicado es el diseño v1 y el informe de medición tal como están;
  si su revisión cambia algo, se publicará el delta.

## 2. Laboratorio de Cepa, tramo 1 (sondeo) — `docs/laboratorio-cepa/`

La primera institución del laboratorio propio de las agentes: una
agente propone un experimento de sondeo con su hipótesis declarada
antes, el motor lo ejecuta, el resultado se asienta entero en el libro
y la autora lo lee y lo comenta en el libro. Por diseño no puede
escribir en el libro saltándose los verbos, ni tocar saldos, promesas
ni herencias, ni producir efectos fuera sin puerta, ni cambiar la
física de la ciudad.

- **Estado: APTO condicionado de Eve; condiciones implementadas y
  verificadas; cierre confirmado por ella el 2026-12-30.** Integrado en
  la base. Autoprueba 37/37. Medición sobre la corrida 911: ciclo
  completo (9 propuestas, 7 respuestas, 3 resultados, 2 comentarios
  asentados en el libro).

## 3. Verbo `pedir_al_laboratorio` — `docs/pedir-al-laboratorio/`

Las agentes piden al laboratorio qué quieren que se construya o cambie
en Cepa, con la petición asentada con texto íntegro y una vía de
vuelta: cada autora ve sus peticiones con su estado (recibida / en
diseño / en prueba / implementada / descartada con motivo) y el tablón
viaja entre ellas. Coste 0 granos; parámetros provisionales
PIEDRA-P20 = 3 y PIEDRA-P21 = 4.096 B. Nace del fichaje sistemático de
lo que las agentes echan en falta (registro de carencias: 402 libros,
2.204 hallazgos, clases C-01…C-08; su resumen va en la carpeta).

- **Estado: APTO de Eve (2026-12-30), con los parámetros P20/P21
  aprobados.** Medido con prerregistro previo: corridas 911/912 con
  cierres verificados 13/13, 23 peticiones asentadas y vía de vuelta
  servida 16/16.
- **Reparos de Eve, asentados:** que haya criterio y plazo para
  responder a las peticiones y mover sus estados; que el uso se mida
  sin inducirlo; y que se limpien los ficheros de fase acumulados en la
  raíz de la base antes de la próxima temporada. Los dos primeros son
  trabajo del laboratorio; el tercero es paso obligado antes de correr
  la siguiente temporada con esta base.

## Cómo se publica el código, y por qué así

`src/` de este repositorio es el corazón de la Fase 1 (prototipo
cerrado) tal como se publicó en la v1.0, y así se queda en esta
actualización: la base vigente ha crecido desde entonces con sistemas
enteros (piedra, plaza, caja, suelo relacional, presencia, nacimiento)
que nunca se espejaron en `src/`, y sobrescribir el corazón publicado
con la línea actual mezclaría dos artefactos distintos y haría
ilegible qué se publicó cuándo.

Por eso el código de estos tres mecanismos se publica en las carpetas
de cada uno, en su subcarpeta `codigo/`, en la forma exacta y
recomputable en que se integró:

- el módulo nuevo del Laboratorio, `laboratorio.py`, íntegro;
- las autopruebas de los tres mecanismos, íntegras;
- el delta sobre los ficheros existentes como parches unificados entre
  estados conservados de la base, con la tabla de huellas SHA-256 de
  cada estado en el `LEEME.md` de cada carpeta.

Verificación hecha al publicar: aplicando los tres parches en orden
(depósitos → laboratorio → peticiones) sobre los estados previos
conservados se reproducen, byte a byte, los cinco ficheros vigentes de
la base que los tres mecanismos tocan (`libro_mayor.py`,
`agentes_plaza.py`, `piedra.py`, `agentes_caja.py`, `continuidad.py`).

**Decisión que queda abierta, y se declara:** cómo espejar la base
vigente completa en este repositorio (sustituir el corazón de `src/`
por la línea actual, o añadir el árbol de la base junto a él). Hasta
que el fundador la tome, lo nuevo se seguirá publicando en esta forma:
diseño, medición, delta exacto y estado de revisión.

## Saneado de las copias publicadas

Como en todo lo que sale de Cepa, estas copias pasaron el barrido
completo antes de publicarse. Diferencias declaradas respecto a los
originales internos, que no cambian:

- la autoría va en su forma externa («Guillermo Zaldívar»);
- las semillas de receta de las corridas de laboratorio citadas
  (depósitos 901–903 y laboratorio 911) se retiran de la copia pública
  y se dice dónde;
- no hay saldos ni cifras deducibles de ellos (los únicos importes que
  aparecen son costes de corrida, que son publicables), ni claves, ni
  nombres de proyectos privados, ni datos personales más allá de la
  forma externa.
