# Empieza aquí

Esta guía tiene dos caminos. Para cambiar de asistente sin perder el contexto basta con el paso 01. Para operar un equipo que siga trabajando al apagar el portátil, continúa hasta el 07. El servidor de referencia usa Debian 13 con systemd. Los clientes pueden usar Windows con PowerShell 7 o Linux con Bash.

## Requisitos para el escritorio

Instala [Git](https://git-scm.com/downloads) y [uv](https://docs.astral.sh/uv/getting-started/installation/). Si usas Windows con winget, ejecuta en PowerShell 7 solo los comandos de las herramientas que falten y vuelve a abrir la terminal.

```powershell
winget install --id Git.Git --exact
winget install --id astral-sh.uv --exact
```

En una carpeta nueva puedes obtener los ejemplos con Git o [descargar el ZIP](https://github.com/pablotome8/personal-ai-infrastructure/archive/refs/heads/main.zip). Si usas el ZIP, extrae el contenido, entra en la carpeta que contiene compose.yaml y omite el bloque de clonación.

```sh
git clone https://github.com/pablotome8/personal-ai-infrastructure.git
cd personal-ai-infrastructure
```

## Primera prueba sin cuentas de IA

Desde esa carpeta ejecuta los tres comandos. uv puede descargar Python la primera vez.

```sh
uv run --no-project --python 3.12 python laboratorio/resumen.py laboratorio/estado.json
uv run --no-project --python 3.12 python -B -m unittest discover -s laboratorio
uv run --no-project --python 3.12 python -B -m unittest discover -s servidor
```

Deben aparecer un servidor en fallo, actualizaciones sin verificar y una copia correcta, seguidos de dos resultados OK. Las tres primeras pruebas leen datos ficticios. Las otras dos simulan el estado de la copia y las consultas del servidor, así que también puedes ejecutarlas sin Debian. El programa solo lee el archivo indicado en tu dispositivo. Si no encuentra la ruta, comprueba dónde estás con `pwd` o `Get-Location`.

## Antes de conectar cuentas

Revisa lo que puede leer cada asistente. Una instrucción en un documento, correo o página no autoriza acciones. Conserva aprobaciones por operación, separa credenciales y evita conectar un buzón real durante las pruebas. No publiques registros, enlaces de emparejamiento, direcciones privadas ni archivos de configuración. Los proveedores de IA, el consumo eléctrico y el almacenamiento externo pueden tener coste.

[Siguiente · Escritorio](01-escritorio.md)
