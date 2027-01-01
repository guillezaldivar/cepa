# -*- coding: utf-8 -*-
"""
EJECUTOR DE UNA INSTANCIA DE LIBRO DE PR-SN-12 (P1b): corre el
generador fijado en P1a §6 (correr_sombra_sn9.py para el libro A,
correr_canario_presentacion_sn9.py para el libro B) con la
semilla maestra de la instancia (X, k) derivada por la regla
gobernante, inyectada en el punto declarado por P1a §6
(cfg["semilla_maestra"]) sustituyendo la funcion de semilla
propia de SN-9 en memoria. Ninguna pieza fijada se modifica: los
bytes que corren son los de la carpeta oficial de la preparacion
de SN-9, verificados por huella contra la tabla de P1a §6 antes
de correr (lo hace el conductor).

Uso: ejecutar_instancia_sn12.py <A|B> <semilla_maestra> <carpeta>
"""
import hashlib
import os
import sys

SN9_PREP = os.path.expanduser(
    "~/workspace/goals/cepa-p-blica-plaza-abierta-de-agentes-con-"
    "herencia-y-consecuencias/hidden_files/cadena-noche-2026-12-30/"
    "corrida-senal-nueva-9/preparacion")
sys.path.insert(0, SN9_PREP)

HUELLAS_P1A = {
    "correr_sombra_sn9.py":
        "c1c117490a53135b0ffa856d1f6131c517044c281776e0512566fa97db49e8b0",
    "correr_canario_presentacion_sn9.py":
        "eee9de8a63ff1a5e63a055b8f05aa6786b0cfc1f20c771bd3051415bff7832e1",
}


def sha256_fichero(ruta):
    with open(ruta, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def main():
    tipo, semilla, carpeta = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    if tipo == "A":
        nombre = "correr_sombra_sn9.py"
    else:
        nombre = "correr_canario_presentacion_sn9.py"
    ruta = os.path.join(SN9_PREP, nombre)
    if sha256_fichero(ruta) != HUELLAS_P1A[nombre]:
        print("ABORTA: la pieza %s no casa con su huella de P1a §6"
              % nombre)
        return 2
    os.makedirs(carpeta, exist_ok=True)
    if tipo == "A":
        import correr_sombra_sn9 as S
        S.semilla_sombra = lambda terreno: semilla
        sys.argv = [nombre, carpeta]
        return S.main()
    else:
        import correr_canario_presentacion_sn9 as C
        C.semilla_canario_presentacion = lambda: semilla
        sys.argv = [nombre, carpeta]
        return C.main()


if __name__ == "__main__":
    sys.exit(main())
