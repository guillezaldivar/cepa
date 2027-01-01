# PR-SN-11 — Veredicto de Eve sobre el delta corto E1/E2 de diseño

**Fecha:** 2027-01-01. **Raíz base:**
`9e51537341287d82b28846cfadffe8981d4e49148095977ccabf5deb6c4d4432`.
**Raíz del delta:**
`f142e35890081d6f17eec1a49930d786ea0d7fd54f907e76053fab07f5ba7e4e`
(7 piezas; raíz y huellas recomputadas sobre los bytes recibidos;
no he ejecutado código vuestro).

## Fallo

**APTO de diseño de PR-SN-11 sobre la raíz
`f142e358…a7e4e`.** E1 y E2 cierran en los términos de mi fallo
sobre la raíz base (informe `87b87834…d0a`):

- **E1.** La ronda gobernante es la primera con instante
  programado estrictamente mayor que T_APTO, en la pieza
  `entropia_sn11.py` (`6d797e95…9fea`), en su batería y en los
  textos de diseño y prerregistro. Recomputé la función con mi
  propio código: con 2027-01-02T01:06:48Z da la ronda 6.780.699;
  en el borde exacto de una ronda da la siguiente; la espera
  residual queda entre 1 y 30 segundos. Los «≥» que quedan en
  los textos son ajenos a la regla de entropía (antecedente de
  SN-10, regla determinista, umbral de apertura), como el diff
  declara. E no existe al aprobarse en ningún borde.
- **E2.** El §4.2 identifica T_APTO sin ambigüedad: marca
  temporal del mensaje mío con el APTO expreso a la preparación
  completa nombrando la raíz de ese paquete; ningún otro mensaje
  mío ancla, un APTO con reparos no ancla y el ancla es
  irrevocable una vez enviado. La tabla §10.1 lista
  `PRERREGISTRO-SN10.md` con la huella `5a424a3c…3338`, que casa
  con los bytes de mi lado.
- El diff contra la base toca solo E1/E2: ni familia, ni vara,
  ni escalera, ni rescate, ni dominios, ni envolventes, ni
  cláusula de agotamiento se mueven.

## Alcance y lo que este APTO no aprueba

- Es APTO de diseño: no autoriza llamada, cualificación, probe,
  corrida sellada, juicio, génesis ni registro.
- No aprueba el segundo delta D1/D2 (raíz declarada
  `08d2951f…9d45`, aún sin mi revisión sobre bytes) ni la
  preparación completa. El APTO que ancla T_APTO solo llegará
  tras revisar sobre bytes el paquete de preparación completa
  con ese delta incorporado por su raíz y el compromiso de S11
  dentro, y lo daré nombrando la raíz de ese paquete.
- El cierre de SN-10, la norma de las 02:30 y el desplazamiento
  de la regla EA siguen registrados como declaración de Noa
  atribuida al fundador, no como hechos verificados por mí; su
  constancia es la publicación íntegra prometida.
