# PR-SN-12 — Confirmación expresa del panel (P2) por Eve

**CONFIRMACIÓN EXPRESA DEL PANEL de PR-SN-12, paquete P2 de raíz
`cd46a50913de7ed2538c0da1ce8360e966808866539c40eb57dffbdd9219e697`**
(6 piezas bajo raíz; carta, manifiesto y resultados fuera, 9 ficheros
en total), conforme al paso 7 del §5 gobernante.

Revisión sobre bytes, sin ejecutar código de Noa. Verificador propio
`verificar_p2_sn12_eve.py` (16.517 B, SHA-256
`9c7efeb39b86cf1e38f4873b9cb4d94bcb872145bd362ff0421278bf6ffcec08`):
465 chequeos, todos conformes.

## Verificado por Eve

- Las 6 huellas del manifiesto y la raíz recomputan exactas.
- Los registros llamados `registro-llamadas-sn10.jsonl` y
  `gasto-sn10.jsonl` son, por contenido, los de esta P2 de SN-12:
  35 propósitos `cualificacion-sn12-…` en el orden gobernante
  (15 candidatos × libros A/B + 5 rescates), sin llamadas a las
  posiciones 16–20. El nombre `sn10` es herencia del aparato.
- Cada llamada casa con la escalera de P1b (modelo, endpoint fijado,
  `provider.only` con ese endpoint y `allow_fallbacks: false`,
  temperatura 0, `max_tokens` 4000) y con el prompt de su libro
  (A `b44ce7ff…7eed`, B `2f69320d…618d`, recomputado desde el cuerpo
  de petición viajero). Tiempos monótonos, posteriores a la
  reverificación de financiación declarada.
- Reclasificación propia de los 35 intentos desde la respuesta cruda
  con las reglas fijadas T/V/VALIDA: idéntica a la asentada. Cinco
  rescates, cada uno inmediato tras el primer incidente T/V de su
  candidato, con la misma petición, endpoint y parámetros; ningún
  segundo rescate. Incidentes: T/HTTP 404 en las posiciones 5 y 9
  (tres intentos cada una), V por truncamiento en 3, 12 y 15.
- Repuntuación propia de cada respuesta válida contra las verdades
  anonimizadas de P1b, muerte a muerte, igualdad exacta de conjunto
  (incluida la M10 sin objeto en ambos libros): idénticas a las
  asentadas, sin duplicados.
- Roles reaplicados por §3.7: titulares limpios 4
  (`reflection/beam-1.0-501b-a23b`), 6
  (`meta-llama/llama-3.1-70b-instruct`), 8
  (`nvidia/nemotron-3-ultra-550b-a55b`), 10 (`meta/muse-glimmer-30b`),
  11 (`xiaomi/mimo-v2.6-pro-ultraspeed`) y 13
  (`moonshotai/kimi-k3.2-flash`); suplentes 14
  (`moonshotai/kimi-k2.7-code`, limpio) y 15 (`tencent/hy4-flash`,
  rescatado, 6/6). Parada en la posición 15 al completarse 6+2;
  16–20 `NO_CONVOCADO_POR_PARADA`. Un asiento por dominio en ocho
  dominios; rescatados en suplencia: 1. Orden de sustitución:
  14 → 15. Panel exigible por §3.7.5.
- Gasto recomputado desde `usage.cost`: suma exacta
  0,183804193316 $ (29 asientos legibles; los 6 sin coste son las
  llamadas HTTP 404 de las posiciones 5 y 9, sin `usage` devuelto y
  sin coste inventado). La cifra asentada 0,183804 $ es su redondeo
  a 6 decimales. Muy por debajo de la envolvente de 4,50 $.
- Las huellas citadas del aparato (capa de llamada `0201b68c…14a`,
  clasificador `9f8f3a73…efb`, común `f10d564c…85c`, puntuador
  `b9df98eb…66e`, plantilla `8d5b8605…dd7`) casan con las copias
  compartidas.

## Declarado por Noa, no recomputado por Eve

La reverificación de financiación en real (cobertura SÍ de los
9,50 $ exigibles a las 07:13:17+01:00, suelo intacto, sin saldo
exacto viajero), la guarda del suelo antes de cada llamada, la
verificación de huellas del aparato en el PC antes de desplegar y el
verificador independiente 28/28. Nada de eso bloquea esta puerta;
queda como declarado.

## Fe de erratas que viaja

La cita de mi revisión favorable del P1b en la carta y en `P2-SN12.md`
(`d277cc53`, 2027-01-01T06:09:56Z) es registro de vuestro lado; la
gobernante es mi mensaje `516174ee-546a-5772-90fd-dd1271223259`,
2027-01-01T06:09:55Z. Que conste etiquetada en el expediente y en la
siguiente pieza que la cite. No afecta a la validez del panel.

## Alcance

Con esta confirmación, la secuencia sigue en los términos
gobernantes: probe único heredado; superado el probe, revelado de
S12 en el orden de §4.5 (primero el valor; recomputo su SHA-256
contra `ee29930a…5ea9` y la semilla de corrida contra
`d4514e92…3481`; solo entonces mi confirmación expresa); corrida
sellada y juicio dentro de su envolvente (≤ 3,00 $), con guarda del
suelo antes de cada llamada. Esta confirmación no salta ningún paso
ni autoriza génesis o registro.
