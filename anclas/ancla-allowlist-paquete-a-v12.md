# Ancla de la Allowlist del Paquete A — v12 (con firma DETACHED en fichero gemelo)

*Pieza separada del Paquete A, creada en la pasada de cascada F1 del conjunto final corregido (fundador, 2026-12-29). Sustituye al Ancla v11, que queda superada y no se muta — y se declara expresamente: **la v11 NO se firma: se supersede sin firmar**, como antes la v10 —. Esta v12 es el ancla OPERATIVA de la allowlist v17, regenerada en la cascada de esta pasada — la decisión pasa a la v17 con el cuerpo de la v16 y las dos referencias del Faro regeneradas, el registro a la forma v11, la nota a la v17, la checklist a la v20, el procedimiento a la v13 saneada y El Faro a la v76, derivada de la v75 sin mutarla por la corrección de la frase de las dos custodias de su línea 121 (línea F1 de la auditoría de independencia Eve/Ebe), por orden expresa del fundador del 2026-12-29 (~19:16) —, nombra a su gemelo en su forma exacta en todas sus sedes, y recoge el mismo orden del paso final del veredicto de Eve a la ADENDA 7: el gemelo firmado NO se publica antes de su confirmación — la publicación de esta ancla ocurre solo tras la confirmación de Eve en el paso 0-final, bajo la excepción redefinida (publicar el ancla tras su confirmación y antes del anuncio) —. **Estado: PREPARADA, SIN FIRMAR. Su firma es el paso 0 del acto, en el PC del fundador.***

## Qué es esta pieza

- Es la **sede única y nombrada del hash de la allowlist** vigente del Paquete A (`allowlist-hashes-v17.md`). Fuera de ella no hay otra sede: ningún documento congelado — ni la Carta v3.67, ni El Faro v76, ni el Anexo C v59 — contiene ni puede contener el SHA-256 de la allowlist, y la propia allowlist no puede contener el suyo.
- Es una pieza **separada y distinta, NO incluida en el conjunto anclado**: no consta en la §6 de la allowlist y su propio hash no entra en la allowlist.
- **Su firma es DETACHED:** vive en un fichero gemelo separado, `ancla-allowlist-paquete-a-v12.firma.json`. **Los bytes de este ancla no cambian al firmarse.** Hoy este ancla **aún no está firmada** y lo declara sin disfraz: el gemelo no existe todavía.

## Cómo y cuándo se firma y se usa (secuencia declarada)

1. La firma se ejecuta **en el PC del fundador, donde vive la clave privada de manifiestos** y de donde no sale, **en el paso 0 de la checklist vigente, el día de publicación** — nunca en la preparación —.
2. El acto de firma genera solo el fichero gemelo; este ancla no se toca.
3. La checklist vigente de A, en su **paso 0 — anterior a cualquier uso del paquete —**, ordena SOLO firmar y verificar la allowlist contra el ancla firmada, en local: **en ese paso no se publica nada**.
4. En el **paso 0-final** de la checklist — tras la aprobación del fundador y antes de cualquier publicación y del anuncio —, el gemelo firmado y el registro de aprobación cumplimentado vuelven a Eve para una confirmación corta sobre los bytes exactos que se publicarán. **Solo tras su confirmación se publica el ancla y su gemelo en la sede pública del proyecto: esa publicación, después de la confirmación de Eve y antes del anuncio, es una excepción expresa a la regla de anunciar antes de publicar, con alcance mínimo: solo el ancla y su gemelo; nada más del paquete se publica antes del anuncio, y nada del paquete se publica antes de su confirmación.** Solo tras esa publicación procede el anuncio. Sin ese paso cerrado y verificado, el paquete no se usa.

## Forma exacta del fichero gemelo de firma

`ancla-allowlist-paquete-a-v12.firma.json`, JSON con exactamente estos campos:

- `tipo:` `cepa.ancla-allowlist`
- `ancla:` `ancla-allowlist-paquete-a-v12.md`
- `ancla_sha256:` el SHA-256 de los bytes de este ancla
- `allowlist_sha256:` el SHA-256 declarado en la tabla de abajo
- `algoritmo:` `Ed25519`
- `clave_publica:` `a20dcbdba504e144af14465088d86fd8c077b8c63abbfdc0322674439d931cd7`
- `firma:` la firma Ed25519, en base64, sobre los bytes exactos de este ancla

La clave de manifiestos firma SOLO manifiestos — los manifiestos de export y las anclas de paquete, que son manifiestos del paquete —; no firma la tarjeta, ni los recibos, ni acta alguna. Firmar esta ancla es firmar un manifiesto del paquete: está dentro de ese alcance, dicho igual en todas las sedes de A.

## El hash declarado

| Pieza | SHA-256 |
|---|---|
| Allowlist por hash del Paquete A v17 (`allowlist-hashes-v17.md`) | `1284eed1dde366c3a2be006129702d572a1746fef267e5e7b15aa69090be9b19` |

Es válida únicamente la copia de la allowlist v17 cuyo SHA-256 de disco coincida exactamente con el declarado en esta tabla, **y** cuya coincidencia pueda verificar un tercero contra este ancla publicada con su firma detached válida.

---

*Ancla de la Allowlist del Paquete A v12, preparada el 2026-12-29 (pasada de cascada F1 del conjunto final corregido del Paquete A). Sin firmar todavía — declarado —, sin publicar; pausa vigente. La v11 queda superada sin firmar. Gasto: 0.*
