# launch_corrida_sn12.py - Lanzador de la corrida sellada de PR-SN-12.
# Resuelve pythonw, aplica la guarda anti-duplicado por ficheros de
# salida y lanza el conductor del ciclo (correr_corrida_sn12.py
# --correr) como proceso desacoplado e invisible, con su salida en
# corrida-launch.log. Espejo de launch_probe_sn12.py.
import os
import subprocess
import sys

BASE = r"C:\Users\guill\cepa-senal-nueva-12"
DESPLIEGUE = os.path.join(BASE, "corrida-sellada")
CONDUCTOR = os.path.join(BASE, "correr_corrida_sn12.py")
SALIDAS = ["corrida_resultado.json", "datos"]


def main():
    for nombre in SALIDAS:
        ruta = os.path.join(DESPLIEGUE, nombre)
        if os.path.exists(ruta):
            print("GUARDA ANTI-DUPLICADO: ya existe %s; no se lanza."
                  % ruta)
            return 4
    if not os.path.isfile(CONDUCTOR):
        print("FALTA EL CONDUCTOR: %s" % CONDUCTOR)
        return 5
    exe = sys.executable
    pythonw = os.path.join(os.path.dirname(exe), "pythonw.exe")
    if os.path.isfile(pythonw):
        exe = pythonw
    DETACHED_PROCESS = 0x00000008
    CREATE_NEW_PROCESS_GROUP = 0x00000200
    CREATE_NO_WINDOW = 0x08000000
    log = open(os.path.join(BASE, "corrida-launch.log"), "ab")
    p = subprocess.Popen(
        [exe, CONDUCTOR, "--correr"],
        cwd=BASE,
        stdout=log, stderr=log, stdin=subprocess.DEVNULL,
        creationflags=(DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP
                       | CREATE_NO_WINDOW),
        close_fds=True,
    )
    print("CORRIDA LANZADA: pid %d" % p.pid)
    return 0


if __name__ == "__main__":
    sys.exit(main())
