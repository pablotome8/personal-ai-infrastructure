"""Convierte datos acotados en un parte local. No llama a modelos ni usa la red."""

import json
import sys
from pathlib import Path

SERVICIOS = {"backup": "Copia", "server": "Servidor", "updates": "Actualizaciones"}
ESTADOS = {"failed": "fallo", "unknown": "sin verificar", "ok": "correcto"}


def resumen(datos):
    if not isinstance(datos, dict):
        datos = {}
    lineas = []
    for estado, texto in ESTADOS.items():
        for clave, nombre in SERVICIOS.items():
            valor = datos.get(clave)
            if not isinstance(valor, str) or valor not in ESTADOS:
                valor = "unknown"
            if valor == estado:
                lineas.append(f"{nombre} · {texto}")
    return "\n".join(lineas)


def leer(ruta):
    try:
        with ruta.open("rb") as archivo:
            contenido = archivo.read(8193)
        if len(contenido) <= 8192:
            return json.loads(contenido.decode("utf-8"))
    except (OSError, ValueError, RecursionError):
        pass
    return {}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Indica un archivo JSON local de confianza.")
    print(resumen(leer(Path(sys.argv[1]))))
