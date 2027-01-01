# -*- coding: utf-8 -*-
"""
VERIFICADOR DEL PAQUETE DE REVELADO DE PR-SN-12 (seccion 4.5 del
prerregistro gobernante). Recomputa sobre bytes, sin ejecutar
ninguna otra pieza del paquete:

1. La huella SHA-256 de cada pieza listada en
   MANIFIESTO-SN12-REVELADO.json y la raiz del paquete (SHA-256 de
   la concatenacion de las lineas «nombre:huella\\n» ordenadas por
   nombre).
2. El revelado: SHA-256(S12) contra el compromiso publicado en la
   preparacion; semilla_corrida = SHA-256("SN12-CORRIDA" + E +
   S12) y su SHA-256 contra el compromiso publico publicado en
   P1b; semilla_orden y semilla_libros por sus literales; la
   conversion de la familia int(semilla_corrida[0:8], 16) contra
   la semilla maestra declarada.
3. El probe: totales F y D recomputados escena a escena desde
   resultado-probe.json contra su puerta (F >= 8/12, D <= 2/12,
   verificador a 0: violaciones_sn9_estricto = 0 en las 12
   escenas y violaciones_total = 0), veredicto SUPERA_PUERTA y la
   linea de fin-probe.txt.
4. La raiz del despliegue gobernado recomputada desde la lista
   de manifiesto-preparacion.json con el algoritmo del cerrojo
   (SHA-256 de las lineas «nombre=huella» unidas por LF, sin LF
   final) contra la raiz declarada y contra la que el propio
   probe registro al arrancar.

Uso: python verificar_revelado_sn12.py [carpeta_del_paquete]
Imprime un JSON con los chequeos y sale con codigo 0 si todo casa.
"""
import hashlib
import json
import os
import sys

COMPROMISO_S12 = (
    "ee29930a333450223de92f7833f4953820b880180adb5959f1f06bc299925ea9"
)
COMPROMISO_CORRIDA = (
    "d4514e92b7f5aeedc671f4a3125ae529dd2205e0d4672553893b2e8110b53481"
)
RAIZ_DESPLIEGUE = (
    "ba2ea0b40c9e9bce61afc5142b8455910b2a3c4943d4ddfcc952a5cb013513a1"
)


def sha256_fichero(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def sha256_texto(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def main():
    base = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(
        os.path.abspath(__file__))
    chequeos = []

    def ok(nombre, condicion, detalle=""):
        chequeos.append({"chequeo": nombre, "ok": bool(condicion),
                         "detalle": detalle})
        return condicion

    with open(os.path.join(base, "MANIFIESTO-SN12-REVELADO.json"),
              encoding="utf-8") as f:
        man = json.load(f)
    piezas = man["piezas"]
    for nombre in sorted(piezas):
        ruta = os.path.join(base, nombre)
        if not ok("existe %s" % nombre, os.path.isfile(ruta)):
            continue
        ok("huella %s" % nombre,
           sha256_fichero(ruta) == piezas[nombre])
    raiz = sha256_texto("".join(
        "%s:%s\n" % (n, piezas[n]) for n in sorted(piezas)))
    ok("raiz del paquete", raiz == man["raiz"], raiz)

    with open(os.path.join(base, "revelado-derivacion-sn12.json"),
              encoding="utf-8") as f:
        rev = json.load(f)
    s12 = rev["S12"]
    E = rev["E"]
    ok("formato de S12 (64 hex)", len(s12) == 64 and all(
        c in "0123456789abcdef" for c in s12))
    ok("SHA-256(S12) = compromiso de la preparacion",
       sha256_texto(s12) == COMPROMISO_S12)
    sc = sha256_texto("SN12-CORRIDA" + E + s12)
    ok("semilla_corrida recomputada desde E y S12",
       sc == rev["semilla_corrida"])
    ok("SHA-256(semilla_corrida) = compromiso publico de P1b",
       sha256_texto(sc) == COMPROMISO_CORRIDA)
    ok("semilla_orden recomputada",
       sha256_texto("SN12-ORDEN" + E) == rev["semilla_orden"])
    ok("semilla_libros recomputada",
       sha256_texto("SN12-LIBROS" + E) == rev["semilla_libros"])
    ok("conversion de la familia: int(semilla_corrida[0:8], 16)",
       int(sc[0:8], 16) == rev["semilla_maestra_motor"],
       str(rev["semilla_maestra_motor"]))

    with open(os.path.join(base, "resultado-probe.json"),
              encoding="utf-8") as f:
        probe = json.load(f)
    escenas = probe["escenas"]
    ok("12 escenas", len(escenas) == 12)
    ok("12 escenas VALIDAS al primer intento", all(
        e["estado"] == "VALIDA" and e["intentos"] == 1
        for e in escenas.values()))
    f_tot = sum(e["medidas"]["F"] for e in escenas.values())
    d_tot = sum(e["medidas"]["D"] for e in escenas.values())
    ok("F recomputado = F_total declarado", f_tot == probe["F_total"],
       "%d" % f_tot)
    ok("D recomputado = D_total declarado", d_tot == probe["D_total"],
       "%d" % d_tot)
    ok("puerta F >= 8/12", f_tot >= probe["umbral_F"] == 8)
    ok("puerta D <= 2/12", d_tot <= probe["umbral_D"] == 2)
    ok("verificador a 0 en las 12 escenas", all(
        e["violaciones_sn9_estricto"] == 0 for e in escenas.values()))
    ok("violaciones_total = 0", probe["violaciones_total"] == 0)
    ok("veredicto del probe", probe["veredicto_probe"]
       == "SUPERA_PUERTA")
    ok("raiz del despliegue registrada por el probe",
       probe["manifiesto_preparacion_sha256"] == RAIZ_DESPLIEGUE)
    with open(os.path.join(base, "fin-probe.txt"),
              encoding="utf-8") as f:
        fin = f.read()
    ok("fin-probe.txt declara SUPERA_PUERTA", "SUPERA_PUERTA" in fin)
    with open(os.path.join(base, "progreso-probe.txt"),
              encoding="utf-8") as f:
        prog = f.read()
    ok("progreso-probe.txt: 12 escenas VALIDA",
       prog.count("VALIDA") == 12)
    n_lineas = 0
    with open(os.path.join(base, "datos-probe.jsonl"),
              encoding="utf-8") as f:
        for linea in f:
            if linea.strip():
                json.loads(linea)
                n_lineas += 1
    ok("datos-probe.jsonl: lineas JSON validas", n_lineas > 0,
       "%d lineas" % n_lineas)

    with open(os.path.join(base, "manifiesto-preparacion.json"),
              encoding="utf-8") as f:
        mand = json.load(f)
    ficheros = mand["ficheros"]
    raiz_d = sha256_texto("\n".join(
        "%s=%s" % (k, ficheros[k]) for k in sorted(ficheros)))
    ok("raiz del despliegue recomputada desde su manifiesto",
       raiz_d == mand["raiz"] == RAIZ_DESPLIEGUE, raiz_d)
    ok("72 piezas en el manifiesto del despliegue",
       len(ficheros) == 72)

    total = len(chequeos)
    buenos = sum(1 for c in chequeos if c["ok"])
    salida = {"instrumento": "PR-SN-12",
              "paquete": "revelado (seccion 4.5)",
              "chequeos": chequeos,
              "total": total, "ok": buenos,
              "todo_ok": buenos == total}
    print(json.dumps(salida, ensure_ascii=False, indent=1))
    return 0 if buenos == total else 1


if __name__ == "__main__":
    raise SystemExit(main())
