#!/usr/bin/env python3
# ENTROPIA DE PR-SN-11 — la unica pieza que cambia frente a PR-SN-10.
#
# Heredado de SN-10 (P1A-CONGELADO §8, delta R1) sin tocar: la fuente
# (drand, red principal), la cadena fijada por su huella, el periodo,
# la genesis, la definicion de E, las derivaciones separadas y la
# conversion de instancia de la familia.
#
# Lo que cambia (norma del fundador 2027-01-01 02:30: nada de esperas
# de reloj): el ancla de la ronda. En SN-10 era T0 = entrega de P1a
# + 24 horas. En SN-11 es T_APTO = instante del APTO expreso de Eve
# a la preparacion completa de SN-11. La ronda es la primera cuyo
# instante programado sea ESTRICTAMENTE MAYOR que T_APTO (delta
# E1 del diseno: con >=, una ronda cuyo instante coincide con el
# segundo de la aprobacion podria estar ya publicada dentro de ese
# segundo, porque T_APTO tiene granularidad de un segundo; con >,
# la ronda gobernante se programa siempre despues del segundo
# completo de la aprobacion). El orden aprobacion -> entropia se
# conserva integro: E no existe cuando Eve aprueba, porque la ronda
# gobernante se programa despues de su aprobacion; y el compromiso
# de S11 precede a la aprobacion, luego a E.
#
# Los literales de derivacion llevan la etiqueta del instrumento
# (SN11-*): separacion de dominio por instrumento, declarada como
# parte de esta pieza. El secreto es nuevo (S11): el S de SN-10
# quedo muerto con su instrumento, nunca usado ni revelado.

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


def derivaciones(E, S11):
    """Derivaciones separadas, codificacion heredada de SN-10 §8 con
    literales de SN-11. E: hex de 64 caracteres publicado por drand.
    S11: hex de 64 caracteres; vive solo en el PC; aqui solo entra
    su valor cuando el protocolo manda (tras el probe, en el
    revelado) o su compromiso."""
    semilla_orden = _sha256_hex("SN11-ORDEN" + E)
    semilla_libros = _sha256_hex("SN11-LIBROS" + E)
    semilla_corrida = _sha256_hex("SN11-CORRIDA" + E + S11)
    return {
        "semilla_orden": semilla_orden,
        "semilla_libros": semilla_libros,
        "semilla_corrida": semilla_corrida,
        # Compromiso publico de la semilla de corrida: publicable en
        # P1b en cuanto E sea publica, sin revelar S11.
        "compromiso_semilla_corrida": _sha256_hex(semilla_corrida),
    }


def compromiso_s11(S11):
    """Compromiso del secreto: SHA-256 sobre los bytes UTF-8 de su
    forma hexadecimal. Se publica en la preparacion, antes del APTO
    de Eve y por tanto antes de que E exista."""
    return _sha256_hex(S11)


def semilla_instancia(semilla_libros, libro, k):
    """Semilla maestra de la instancia (libro, k): conversion de la
    familia (la del canario de SN-9), heredada."""
    digest = _sha256_hex(semilla_libros + libro + str(k))
    return int(digest[0:8], 16)
