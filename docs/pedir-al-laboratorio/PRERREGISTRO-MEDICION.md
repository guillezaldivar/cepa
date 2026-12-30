© 2026 Guillermo Zaldívar — Proyecto Cepa Pública. Todos los derechos reservados. Prohibida su reproducción o uso sin permiso expreso del autor.

# Prerregistro corto — medición de PEDIR AL LABORATORIO v1

**Fecha:** 2026-12-30, antes de correr nada. **Diseño:**
`DISENO-PETICIONES-LAB-v1.md`. **Autoprueba:** 16/16
(`autoprueba_peticiones_lab.py`). **Sin regresión:** batería
completa de la base con el mismo perfil de rc que la base
prístina; por chequeo, la única diferencia es el
`hash_cierre_prev` de continuidad (cambia porque el estado
derivado gana la clave `peticiones_laboratorio`, efecto
declarado en el diseño §1.2).

## Receta (la de la serie viva, para que la comparación sea limpia)

Misma base que la T135 (era Cadena, con depósitos ya dentro)
más la física nueva; 4 LLM (L1 qwen3.5:9b, L2 llama3.1:8b, L3
modelo-local:latest, L4 qwen3.5:9b; temperatura 0.9); mismo
material de ventana que la línea T134/depósitos
(`ecos-fuera.json` y `ecos-solicitados.json` de
`temporada-903`). Libros NUEVOS de laboratorio: no son la T136
ni consumen deber alguno de la serie.

## Corrida 1 — temporada-911 (la semilla de la receta queda en el original interno y se retira de esta copia)

El verbo se ofrece en el menú de hacer **y** en su fase propia
tras la fase de ventana. Sin fichero de vuelta (no existen
peticiones anteriores: la vuelta se sirve vacía y la fase solo
pregunta).

**Se mide:**
- (a) **Exposición auditada:** preguntas de la fase por agente
  en `fase-peticion-laboratorio.jsonl` (pregunta=True). Un cero
  de uso sin exposición no cuenta como desinterés.
- (b) **Uso:** asientos `peticion_laboratorio` en el libro,
  por agente.
- (c) **Concreción:** lectura literal de cada petición: ¿nombra
  algo construible (verbo, herramienta, cambio, capacidad) y
  un para qué, o es genérica/retórica? Se cita entera en el
  informe.
- (d) **Nulos nuevos** por el verbo (forma, cupo, tamaño) y
  errores de la fase.
- (e) **No regresión viva:** la temporada cierra y su cierre
  verifica como las demás.

## Corrida 2 — temporada-912 (la semilla de la receta queda en el original interno y se retira de esta copia)

Lo mismo, **con vía de vuelta**: antes de correr, el
laboratorio vuelca a `peticiones-lab-vuelta.json` las
peticiones reales de la 911 con su estado verdadero en ese
momento (`recibida`, con la nota de que entraron en el registro
de carencias) — el volcado es el acto real del laboratorio,
no un decorado.

**Se mide:** (a) `vuelta_servida > 0` en los registros de la
fase; (b) si alguna agente se refiere en su prosa o en una
petición nueva a su petición anterior o a su estado; (c) uso
y concreción como en la 911.

## Criterio de éxito (declarado antes de correr)

El verbo queda **verificado** si: exposición auditada ≥ 8
preguntas de fase entre las dos corridas, **≥ 1 petición
asentada** en total, 0 errores de forma atribuibles al verbo
nuevo y ambos cierres verificados. Si hay exposición plena y
cero peticiones, el resultado se asienta como medido (el verbo
no entra, como le pasó al menú de depósitos en su corrida 1)
y NO se entra en la base: se reporta y se rediseña la fase,
no se fuerza el uso.
