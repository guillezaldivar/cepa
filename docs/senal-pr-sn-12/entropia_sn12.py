#!/usr/bin/env python3
# ENTROPIA DE PR-SN-12 — pieza heredada de PR-SN-11 sin cambio de
# mecanismo; solo cambian la etiqueta del instrumento en los
# literales de derivacion y el secreto.
#
# Heredado de SN-11 (pieza entropia_sn11.py del paquete de diseno
# con el delta E1/E2, huella
# 6d797e951fea05d13219275aee55a585ae16aec88bb55aff8e36dfa77c2a9fea,
# APTO de diseno de Eve sobre la raiz f142e358...a7e4e) sin tocar:
# la fuente (drand, red principal), la cadena fijada por su huella,
# el periodo, la genesis, la definicion de E, la regla del ancla
# (primera ronda con instante programado ESTRICTAMENTE MAYOR que
# T_APTO, delta E1 de SN-11), las derivaciones separadas y la
# conversion de instancia de la familia.
#
# Lo que cambia frente a SN-11, y solo esto: los literales de
# derivacion llevan la etiqueta de este instrumento (SN12-*):
# separacion de dominio por instrumento, la misma operacion que
# SN-11 hizo frente a SN-10 (SN11-* por SN10-*). El secreto es
# nuevo (S12): el S11 de SN-11 quedo muerto con su instrumento,
# nunca usado ni revelado, y su compromiso queda como antecedente
# historico, no como pieza de SN-12. El S de SN-10 y la semilla
# sellada de SN-9 siguen muertos y no se reusan para nada.
#
# Sin esperas de reloj (norma del fundador 2027-01-01 02:30,
# cumplida por SN-11 en real: T_APTO 03:25:29Z, ronda gobernante
# 1 s despues): la ronda gobernante se programa entre 1 y 30 s
# despues del APTO expreso de Eve a la preparacion completa de
# SN-12, y E no existe en el instante de la aprobacion.

import hashlib

CADENA_DRAND = "8990e7a9aaed2ffed73dbd7092123d6f289930540d7651336225dc172e51b2ce"
GENESIS = 1595431050  # instante programado de la ronda 0 (unix, UTC)
PERIODO = 30          # segundos entre rondas


def instante_ronda(n):
    """Instante programado (unix UTC) de la ronda n: genesis + n x periodo."""
    if n < 0:
        raise ValueError("ronda negativa")
    return GENESIS + n * PERIODO


def primera_ronda_desde(t_unix):
    """Primera ronda cuyo instante programado sea > t_unix (estricto).

    Sin esperas: es una funcion pura del instante de aprobacion.
    Si t_unix cae exactamente sobre el instante de una ronda, la
    gobernante es la SIGUIENTE: T_APTO se registra con granularidad
    de un segundo y un mensaje marcado en el segundo exacto de una
    ronda puede ser posterior a su publicacion dentro de ese
    segundo, asi que con >= esa ronda ya podria existir y ser
    conocible al aprobarse. Con > la ronda gobernante se programa
    siempre despues del segundo completo de la aprobacion, y la
    espera residual queda entre 1 y 30 segundos.
    """
    if t_unix < GENESIS:
        return 0
    return (t_unix - GENESIS) // PERIODO + 1


def _sha256_hex(texto):
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()


def derivaciones(E, S12):
    """Derivaciones separadas, codificacion heredada de SN-11 con
    literales de SN-12. E: hex de 64 caracteres publicado por drand.
    S12: hex de 64 caracteres; vive solo en el PC; aqui solo entra
    su valor cuando el protocolo manda (tras el probe, en el
    revelado) o su compromiso."""
    semilla_orden = _sha256_hex("SN12-ORDEN" + E)
    semilla_libros = _sha256_hex("SN12-LIBROS" + E)
    semilla_corrida = _sha256_hex("SN12-CORRIDA" + E + S12)
    return {
        "semilla_orden": semilla_orden,
        "semilla_libros": semilla_libros,
        "semilla_corrida": semilla_corrida,
        # Compromiso publico de la semilla de corrida: publicable en
        # P1b en cuanto E sea publica, sin revelar S12.
        "compromiso_semilla_corrida": _sha256_hex(semilla_corrida),
    }


def compromiso_s12(S12):
    """Compromiso del secreto: SHA-256 sobre los bytes UTF-8 de su
    forma hexadecimal. Se publica en la preparacion, antes del APTO
    de Eve y por tanto antes de que E exista."""
    return _sha256_hex(S12)


def semilla_instancia(semilla_libros, libro, k):
    """Semilla maestra de la instancia (libro, k): conversion de la
    familia (la del canario de SN-9), heredada."""
    digest = _sha256_hex(semilla_libros + libro + str(k))
    return int(digest[0:8], 16)
