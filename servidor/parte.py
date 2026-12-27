"""Resumen local de solo lectura para Debian. Emite estados y cifras."""

import subprocess
import time
from pathlib import Path


def copia(ruta, ahora):
    try:
        estado, fecha = ruta.read_text(encoding="ascii").split()
        if 0 <= ahora - int(fecha) <= 26 * 3600 and estado in ("ok", "failed"):
            return {"ok": "correcta", "failed": "fallo"}[estado]
    except (OSError, ValueError):
        pass
    return "sin verificar"


def consulta(*args):
    try:
        salida = subprocess.run(
            args, capture_output=True, timeout=10, text=True, check=False
        )
        return salida.returncode, salida.stdout.strip()
    except (OSError, subprocess.TimeoutExpired, UnicodeError):
        return None, ""


def parte():
    estado = copia(Path.home() / ".local/state/infra-lab/ultima", time.time())
    codigo, sistema = consulta("/usr/bin/systemctl", "is-system-running")
    salud = (
        "operativo"
        if codigo == 0 and sistema == "running"
        else ("degradado" if sistema == "degraded" else "sin verificar")
    )
    codigo, paquetes = consulta("/usr/bin/apt-get", "-s", "upgrade")
    cantidad = sum(l.startswith("Inst ") for l in paquetes.splitlines())
    version = (
        f"{cantidad} instalaciones previstas"
        if codigo == 0 and paquetes
        else "sin verificar"
    )
    return f"Copia de datos-lab · {estado}\nSistema · {salud}\nAPT local · {version}"


if __name__ == "__main__":
    print(parte())
