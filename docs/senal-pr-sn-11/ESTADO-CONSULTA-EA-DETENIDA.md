# ESTADO DE LA CONSULTA FRONTERA EA DE PR-SN-11 — DETENIDA POR CAMBIO DE MANDATO

**Fecha del asiento:** 2027-01-01 ~02:47 CET. **Causa de la detención:**
decisión expresa del fundador del 2027-01-01 02:44 CET — se detiene el
diseño EA de SN-11; SN-11 pasa a ser el mismo instrumento que SN-10 con
una sola pieza cambiada (el mecanismo de entropía). La candidata EA se
conserva preservada, sin editar, como candidata futura. Esta consulta
queda detenida tal como estaba al llegar la orden; su estado y su gasto
se asientan aquí sin maquillar.

## Qué se había hecho

- Prompt de la consulta escrito y cerrado: `PROMPT-CONSULTA-SN11.md`,
  20.293 B, SHA-256
  `512eff33b26c0b4c481532992b2f25bd6b986c95a6aec1b10f9413c23eb27d52`
  (recomputada idéntica en la VM y en el PC antes del lanzamiento).
  El prompt abría con las palabras del fundador y ponía el concepto EA
  como objeto, con diez preguntas (Q1–Q10).
- Lanzador `consultar_sn11.py` adaptado del de SN-10 (mismo panel de
  cuatro modelos, una llamada por modelo, temperatura 0, tope de
  salida 16.000, guarda del suelo de 2,00 $ por llamada y tope total
  de la consulta de 3,20 $ añadido, dentro de la envolvente histórica
  de las consultas de la serie: SN-9, 3,141140 $; SN-10, 1,216274 $).
- Copia del prompt y del lanzador al PC
  (`C:\Users\guill\cepa-senal-nueva-11\consulta-frontera\`), con la
  huella del prompt verificada en el PC antes de lanzar.

## Lanzamientos y gasto, tal cual

| Modelo | Lanzamientos | Respuesta | Coste asentable |
|---|---|---|---|
| anthropic/claude-opus-5.6 (índice 0) | 3 intentos de arranque: dos con `pythonw.exe` que murieron al arrancar sin dejar proceso ni fichero, y uno con proceso oculto (pid 5828) que quedó en curso y murió antes de completar la llamada | **ninguna** (0 ficheros en `respuestas/`, sin resumen interno escrito) | **0 $** — la API no devolvió ningún `usage.cost` que asentar; si la llamada llegó a salir, quedó en vuelo al morir el proceso, sin respuesta ni coste recibidos |
| openai/gpt-6.3-astra (índice 1) | 0 — nunca lanzado | — | 0 $ |
| google/gemini-4-argon (índice 2) | 0 — nunca lanzado | — | 0 $ |
| x-ai/grok-4.7 (índice 3) | 0 — nunca lanzado | — | 0 $ |

**Gasto total de la consulta detenida: 0 $ asentables** (0 respuestas
completadas, 0 costes devueltos por la API). Suelo de 2,00 $ intacto.

## Estado final de la vía

- Verificado en el PC tras la orden de detención: el proceso pid 5828
  **no está vivo**; no queda ningún proceso de esta consulta en curso
  y no se lanzará ningún modelo más por esta vía.
- El prompt y el lanzador se conservan en esta carpeta como antecedente
  del expediente de SN-11 (la información de Cepa no se pierde nunca).
  Si la candidata EA volviera a activarse en un ciclo futuro, su
  consulta se abriría de nuevo con prompt y gasto propios.
