# Envolvente económica de PR-SN-9 (fijada en la preparación)

Coste máximo del protocolo completo, asentado ANTES del probe,
como manda el prerregistro §2: la envolvente se computa con la
TERNA COMPLETA como caso (las tres muertes puntuables, el material
máximo) y la política heredada de reintentos. Si el peor caso no
cupiera en el tope del juicio con el suelo intacto, la preparación
no se confirmaría; prohibido resolverlo recortando libros,
señuelos ni jueces tras ver la corrida.

| Fase | Tope | Base del tope |
|---|---|---|
| Panel de prueba | ≤ 0,25 $ | 2 rondas × 3 modelos sobre el material de la sombra |
| Cualificación del panel (set ampliado) | ≤ 0,55 $ | 10 candidatos × 2 pasadas (una por set: sombra y canario de presentación), con guarda de margen previa y de tope acumulado en la propia pieza |
| Juicio (único) | ≤ 3,00 $ | tope 0,50 $/llamada; reserva preventiva del peor coste antes de cada llamada contra el tope, con margen = saldo real de la cuenta menos el suelo (combinado con el límite de la clave si fuera más restrictivo) |
| Resto del protocolo (sombra, canarios, probe, corrida) | 0 $ | modelos locales (Ollama en el PC) o transporte guionizado, sin coste de API |
| **Total del protocolo** | **≤ 3,80 $** | |

- **Suelo reservado a juicios: 2,00 $**, intacto: ninguna fase de
  la preparación puede consumirlo; el margen del juicio se computa
  sobre el saldo real menos ese suelo.
- **Referencia medida**: el juicio de PR-SN-8 costó 0,05637085 $
  con la terna completa puntuada por el panel; la de SN-9, con el
  material máximo, queda muy por debajo del tope de 3,00 $ por la
  misma estructura de costes por llamada observada en la
  cualificación de esta preparación.
- **Declaración de fondos** (sin saldos exactos, por la regla de
  la casa): verificado en el PC durante la preparación, con la
  misma función de margen que usa el lanzador de jueces, que el
  margen sobre el suelo de 2,00 $ cubre el coste máximo del
  protocolo completo (3,80 $): la preparación y el juicio a su
  tope caben sin tocar el suelo y sin recarga previa. El lanzador
  recomputará el margen en ejecución, antes de cada llamada, como
  manda el presupuesto preventivo.
- **Gasto real de la preparación**: asentado por llamada en
  `resultados/calificacion/gasto-sn9.jsonl` y resumido en
  `gasto-preparacion.json`; el detalle va en
  `ASIENTO-PREPARACION-SN9.md`.
