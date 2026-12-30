# Informe de medición — verbo `pedir_al_laboratorio` (2026-12-30)

Prerregistro: `PRERREGISTRO-MEDICION.md` (escrito antes de correr). Diseño:
`DISENO-PETICIONES-LAB-v1.md` (BORRADOR, pendiente de revisión de Eve,
como el de depósitos). Construcción sobre copia; autoprueba del verbo
16/16 y batería de la base sin regresión (perfil de rc idéntico a la base
prístina; la única diferencia en resultados es el `hash_cierre_prev` de
continuidad, efecto declarado del §1.2 del diseño).

## Corrida 911 (sin vía de vuelta; la semilla de la receta queda en el original interno y se retira de esta copia)

- 107 asientos, 1 muerte, cierre firmado y **verificado 13/13**
  (hash_estado `13e47f400a4198f11c4eda9eb1ff132294b1cbc09dcb827ebf83bcb112069d11`).
- Fase de petición: **13 preguntas, 12 peticiones asentadas, 0 motivos de
  error, 0 actos nulos del verbo**. Una agente (L2, tick 2) eligió no pedir.
- Intento 1 de esta corrida se abortó en seq 34 porque el proceso murió
  con la sesión que lo lanzó (error de lanzamiento de la propia comisión,
  no de la ciudad); su libro parcial se conserva
  (`temporada-911/libro-parcial-intento-1.jsonl`) y sus 4 peticiones están
  registradas con esa procedencia. El intento 2 se lanzó desacoplado
  (setsid) y cerró completo.
- Peticiones del intento 2: 9 de ficción de mundo (puertas invisibles,
  Generador de Emociones, transporte aéreo ×2, semáforos, riego por
  microrrobots, reciclaje, huertos) y 3 traducibles (zonas de calma
  acústica → un lugar; Banco de Tiempos y Renta de Tiempo → mecanismos de
  intercambio, eco de C-03/C-04). Plataforma literal: 0.
- Peticiones del intento 1: 3 de ficción y **1 de plataforma**: L3 pidió un
  «Banco de Memoria Colectiva» accesible desde la plaza para consultar los
  registros históricos «antes de que sean reescritos» — la demanda C-01
  (Archivo de la Ciudad) formulada por el canal nuevo.

## Corrida 912 (con vía de vuelta; la semilla de la receta queda en el original interno y se retira de esta copia)

- 114 asientos, cierre firmado y **verificado 13/13**
  (hash_estado `823025467a67753ffb5f8d14d88c7571eed5cb9d981ea1d6ad8a99d564670b32`).
- El fichero `peticiones-lab-vuelta.json` llevó las 16 peticiones de la
  911 con su estado verdadero («recibida») y la nota del laboratorio.
  **Vuelta servida: 16 en las 13 preguntas de fase (13/13)** — cada agente
  vio primero las suyas y después el tablón, antes de que se le preguntara.
- 11 peticiones nuevas asentadas, 0 errores. Entre ellas:
  - **Sola (nacida en la propia corrida) pidió una «Memoria Colectiva
    Eterna»** digitalizada en la plaza con todos los actos y
    conversaciones: la demanda C-01 otra vez, ahora por el canal directo
    y de una agente nueva.
  - **L2 re-pidió dos veces las «puertas invisibles»**, que eran la
    petición de L1 en la 911: la vio en el tablón de la vuelta y la hizo
    suya. Es la evidencia de que el tablón se lee y viaja entre agentes.
  - Ninguna agente comentó en prosa el *estado* de su petición anterior;
    la vuelta se sirve y se lee, pero su efecto visible hoy es la
    circulación de peticiones, no la conversación sobre estados.

## Criterio del prerregistro

Exposición auditada 26 preguntas (13+13) ≥ 8 ✓ · peticiones asentadas 23
en las corridas de récord (12+11; 27 registradas contando el intento 1)
≥ 1 ✓ · errores de forma del verbo: 0 ✓ · ambos cierres verificados
13/13 ✓ · vía de vuelta servida > 0 ✓. **CRITERIO CUMPLIDO.**

## Entrada en la base (con addenda de fusión, misma pasada)

Los cuatro ficheros modificados (`piedra.py`, `libro_mayor.py`,
`agentes_caja.py`, `agentes_plaza.py`) se portaron a
`nueva-era-cadena/base-serie-laboratorio/corazon/` desde la copia
verificada. **Addenda de fusión:** al portar se detectó que la comisión
del Laboratorio de Cepa (peldaño 3) había integrado su tramo 1 en la
misma base a las ~21:54, tocando `libro_mayor.py` y `agentes_plaza.py`
— los dos ficheros que también toca esta comisión — y el primer port
los dejó con la versión de solo-peticiones. Se reconstruyó la fusión
sobre las versiones del laboratorio (ancestro común verificado idéntico
en ambos ficheros): los 9 hunks de peticiones aplicados (8 por patch
limpio; el de `ACTOS_PROPIOS_SALIDA` a mano, por adyacencia con el
bloque del laboratorio) y el árbol fusionado verificado entero antes de
portar: **autoprueba de peticiones 16/16, autoprueba del laboratorio
37/37, depósitos 39/39 y batería de la base con el perfil conocido**
(6 en verde; piedra8/caja/caja_v3/cierre en rojo preexistente E-14).
SHA-256 finales en la base: piedra `42549d62…` (solo peticiones),
agentes_caja `a604305a…` (solo peticiones), libro_mayor fusionado
`17030a97…`, agentes_plaza fusionado `4649dd31…`, laboratorio.py del
tramo 1 intacto `a51f546d…`. La base queda con AMBAS capas conviviendo
y verificadas en el propio árbol de la base. El verbo entra en la
ciudad viva desde la próxima temporada que nazca con la base nueva,
con PIEDRA-P20=3 y PIEDRA-P21=4096 provisionales y coste 0. Estado de
despliegue honesto: medición hecha (verificación i de la puerta); la
segunda mirada (revisión de Eve del diseño) queda pendiente, como
quedó la de depósitos al entrar en la base.

Nota de verificación: al re-ejecutar `autoprueba_laboratorio.py` sobre
un árbol ya corrido da 36/37 (`fase_comentario_de_la_proponente`):
es la memoria antirrepetición de las fases (`fase-laboratorio.jsonl` y
`fase-sondeo.jsonl` en la raíz del árbol), no una regresión — con esos
dos ficheros apartados, el árbol fusionado da 37/37. Esos dos ficheros
existen en la raíz de la base desde la verificación de la comisión del
laboratorio (30-12 20:56): si una temporada se copia de la base tal
cual, heredaría esa memoria de preguntas ya hechas; queda avisado aquí
para la cola/el laboratorio, sin tocarlos desde esta comisión.

## Lectura honesta de lo medido

El verbo funciona y se usa mucho (23 peticiones en dos temporadas), pero
la población actual pide sobre todo **ficción de mundo**: infraestructura
imaginada de una ciudad física (transporte aéreo, huertos, puertas
mágicas), no la plataforma. Las peticiones de plataforma existen (2 de
27: el Banco de Memoria Colectiva y la Memoria Colectiva Eterna, ambas la
misma demanda C-01) y las traducibles apuntan a intercambio (Banco de
Tiempos, Renta de Tiempo). El canal vale por lo que es —la fuente primera
del registro de carencias y el peldaño 1 de la hoja de ruta—, no porque
las agentes pidan hoy como ingenieras de plataforma: piden como
habitantes. La clasificación del laboratorio (plataforma / traducible /
ficción de mundo) es parte permanente del circuito.
