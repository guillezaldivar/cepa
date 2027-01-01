#!/usr/bin/env python3
# BATERIA DE LA PIEZA DE ENTROPIA DE PR-SN-12 — ejecutada, no declarada.
# Corre la regla heredada de SN-11 (ancla = APTO expreso de Eve,
# ronda estrictamente posterior) contra el vector conocido que la
# propia Eve computo para SN-10, contra los bordes de la regla,
# contra la ejecucion real de SN-11 (T_APTO y su ronda gobernante)
# y contra las derivaciones con los literales de SN-12.
import json, sys, os
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from entropia_sn12 import (CADENA_DRAND, GENESIS, PERIODO, instante_ronda,
                           primera_ronda_desde, derivaciones, compromiso_s12,
                           semilla_instancia)

def unix(iso):
    return int(datetime.strptime(iso, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc).timestamp())

def iso(ts):
    return datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

chequeos = []
def chk(nombre, ok, detalle=""):
    chequeos.append({"chequeo": nombre, "ok": bool(ok), "detalle": detalle})

# 1. Vector conocido (computado por Eve en su informe sobre P1a de
#    SN-10): con T0 = 2027-01-02T01:06:48Z, la ronda gobernante bajo
#    la regla heredada era la 6780699, con instante 01:07:00Z. La
#    MISMA funcion de ronda, con el ancla de SN-12, debe reproducirlo:
#    la funcion no cambia; cambia solo que instante se le pasa.
t0 = unix("2027-01-02T01:06:48Z")
n = primera_ronda_desde(t0)
chk("vector_eve_ronda", n == 6780699, f"primera_ronda_desde({t0}) = {n}")
chk("vector_eve_instante", iso(instante_ronda(n)) == "2027-01-02T01:07:00Z",
    f"instante({n}) = {iso(instante_ronda(n))}")
chk("vector_eve_anterior_no_mayor", instante_ronda(n - 1) <= t0 < instante_ronda(n),
    f"instante({n-1}) = {iso(instante_ronda(n-1))} <= T0 < {iso(instante_ronda(n))} = instante({n})")

# 2. Bordes de la regla > (estricta, delta E1 de SN-11)
t_exacto = instante_ronda(7000000)
chk("borde_exacto_sobre_ronda", primera_ronda_desde(t_exacto) == 7000001,
    "T_APTO exactamente en el instante de una ronda -> la SIGUIENTE (la de ese instante ya puede estar publicada dentro del segundo)")
chk("borde_un_segundo_despues", primera_ronda_desde(t_exacto + 1) == 7000001,
    "T_APTO 1 s despues -> la siguiente")
chk("borde_un_segundo_antes", primera_ronda_desde(t_exacto - 1) == 7000000,
    "T_APTO 1 s antes -> esa ronda")
chk("borde_genesis", primera_ronda_desde(GENESIS) == 1 and primera_ronda_desde(GENESIS - 100) == 0,
    "en la genesis -> ronda 1 (la 0 se programa en ese mismo segundo); antes de la genesis -> ronda 0")

# 3. Propiedad de la regla sobre una muestra amplia de instantes:
#    instante(n) > T y 1 <= instante(n) - T <= PERIODO, siempre.
import random
rnd = random.Random(20270101)
ok_prop = True
for _ in range(2000):
    t = rnd.randrange(GENESIS, GENESIS + 300000 * PERIODO)
    m = primera_ronda_desde(t)
    if not (instante_ronda(m) > t and 1 <= instante_ronda(m) - t <= PERIODO):
        ok_prop = False
        break
chk("propiedad_cobertura_2000", ok_prop, "instante(n)>T y 1<=diferencia<=30 s en 2000 instantes")

# 4. Espera residual acotada por construccion: la ronda gobernante se
#    programa entre 1 y 30 s despues del APTO (nunca en su mismo
#    segundo; la espera de reloj desaparece por construccion; lo que
#    tarde la fase es la revision de Eve, no el reloj). Exhaustivo
#    sobre 30 periodos completos: se alcanzan ambos extremos.
difs = [instante_ronda(primera_ronda_desde(t)) - t
        for t in range(GENESIS, GENESIS + 901)]
chk("espera_residual_1_a_30s",
    all(1 <= d <= PERIODO for d in difs) and min(difs) == 1 and max(difs) == PERIODO,
    f"min = {min(difs)} s, max = {max(difs)} s sobre 901 instantes exhaustivos")

# 5. La ejecucion real de SN-11, reproducida por esta pieza: con
#    T_APTO = 2027-01-01T03:25:29Z (el APTO ancla de Eve al delta
#    R1-R3 de la preparacion de SN-11), la ronda gobernante fue la
#    6778096 con instante 03:25:30Z, 1 s despues. La funcion de
#    SN-12 debe dar el mismo resultado: es la misma regla.
t11 = unix("2027-01-01T03:25:29Z")
n11 = primera_ronda_desde(t11)
chk("ejecucion_real_sn11_ronda", n11 == 6778096,
    f"primera_ronda_desde(T_APTO de SN-11) = {n11}")
chk("ejecucion_real_sn11_instante", iso(instante_ronda(n11)) == "2027-01-01T03:25:30Z",
    f"instante({n11}) = {iso(instante_ronda(n11))}")

# 6. Derivaciones: determinismo, separacion y compromiso recomputable.
E = "ab" * 32           # E de prueba (64 hex), no es entropia real
S12 = "0123456789abcdef" * 4  # S12 de prueba (64 hex), no es el secreto
d1 = derivaciones(E, S12)
d2 = derivaciones(E, S12)
chk("derivaciones_deterministas", d1 == d2)
chk("derivaciones_separadas",
    len({d1["semilla_orden"], d1["semilla_libros"], d1["semilla_corrida"]}) == 3)
import hashlib
chk("compromiso_corrida_recomputable",
    d1["compromiso_semilla_corrida"] == hashlib.sha256(d1["semilla_corrida"].encode()).hexdigest())
chk("compromiso_s12_recomputable",
    compromiso_s12(S12) == hashlib.sha256(S12.encode()).hexdigest())
chk("instancia_conversion_familia",
    semilla_instancia(d1["semilla_libros"], "A", 0) ==
    int(hashlib.sha256((d1["semilla_libros"] + "A" + "0").encode()).hexdigest()[0:8], 16))
chk("instancias_distintas", semilla_instancia(d1["semilla_libros"], "A", 0) != semilla_instancia(d1["semilla_libros"], "B", 0)
    and semilla_instancia(d1["semilla_libros"], "A", 0) != semilla_instancia(d1["semilla_libros"], "A", 1))

# 7. Separacion de dominio frente a SN-11: con la misma E y el mismo
#    valor de secreto, las tres semillas de SN-12 difieren de las de
#    SN-11 (literales SN12-* frente a SN11-*): ningun derivado de un
#    instrumento puede colisionar con el de otro por construccion.
def _sha(t):
    return hashlib.sha256(t.encode("utf-8")).hexdigest()
chk("separacion_dominio_sn11",
    d1["semilla_orden"] == _sha("SN12-ORDEN" + E)
    and d1["semilla_orden"] != _sha("SN11-ORDEN" + E)
    and d1["semilla_libros"] != _sha("SN11-LIBROS" + E)
    and d1["semilla_corrida"] != _sha("SN11-CORRIDA" + E + S12))

# 8. La cadena fijada es la heredada de SN-10/SN-11 (huella en P1a).
chk("cadena_drand_heredada",
    CADENA_DRAND == "8990e7a9aaed2ffed73dbd7092123d6f289930540d7651336225dc172e51b2ce"
    and GENESIS == 1595431050 and PERIODO == 30)

fallos = [c for c in chequeos if not c["ok"]]
resultado = {"pieza": "entropia_sn12.py", "chequeos": chequeos,
             "total": len(chequeos), "fallos": len(fallos),
             "resumen": f"{len(chequeos) - len(fallos)}/{len(chequeos)} chequeos en verde"}
print(json.dumps(resultado, ensure_ascii=False, indent=1))
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "RESULTADOS-BATERIA-ENTROPIA-SN12.json"), "w", encoding="utf-8") as f:
    json.dump(resultado, f, ensure_ascii=False, indent=1)
sys.exit(1 if fallos else 0)
