# Personal AI Infrastructure

[Abrir la guía interactiva](https://pablotome8.github.io/personal-ai-infrastructure/) · [Descargar el laboratorio en ZIP](https://github.com/pablotome8/personal-ai-infrastructure/archive/refs/heads/main.zip)

**Una guía en español para trabajar con varios asistentes, operar un servidor personal y comprobar que puedes recuperar tus datos.**

Empieza con un portátil. Cambia de agente sin perder el hilo de un proyecto, prueba un parte de estado con datos ficticios y restaura un archivo desde una copia cifrada. Cuando tenga sentido, añade acceso remoto y automatizaciones.

## Elige tu recorrido

| Quiero… | Empieza aquí | Resultado que puedes comprobar |
| --- | --- | --- |
| Programar con dos asistentes | [01 · Escritorio](guias/01-escritorio.md) | El segundo hilo retoma el trabajo del primero. |
| Acceder desde otro equipo | [02 · Servidor](guias/02-servidor.md) y [03 · T3 Code](guias/03-t3.md) | Puedes revisar y aprobar acciones desde otro dispositivo. |
| Recibir un parte diario | [04 · Hermes](guias/04-hermes.md) | El resumen distingue una caída de un dato ausente. |
| Saber si algo falla | [05 · Monitorización](guias/05-monitorizacion.md) | Distingues consumo de recursos y falta de señal. |
| Recuperar un archivo | [06 · Copias](guias/06-copias.md) | Compruebas que lo restaurado es idéntico al original. |

## Primera prueba sin cuenta de IA

Desde Bash o PowerShell 7, con [Git](https://git-scm.com/downloads) y [uv](https://docs.astral.sh/uv/getting-started/installation/). Si descargaste el ZIP, abre la carpeta extraída y salta los dos primeros comandos.

```sh
git clone https://github.com/pablotome8/personal-ai-infrastructure.git
cd personal-ai-infrastructure
uv run --no-project --python 3.12 python laboratorio/resumen.py laboratorio/estado.json
uv run --no-project --python 3.12 python -B -m unittest discover -s laboratorio
```

uv puede descargar Python la primera vez. El programa solo lee un archivo local. Deberías obtener tres líneas y tres pruebas correctas.

```text
Servidor · fallo
Actualizaciones · sin verificar
Copia · correcto
```

El fallo es ficticio. Cambia `server` a `ok` en una copia de [estado.json](laboratorio/estado.json) y pásala como último argumento al programa. Un valor desconocido debe aparecer como «sin verificar». Con Docker Compose v2 o posterior y contenedores Linux, prueba también `docker compose run --rm --no-deps recovery`.

## Cómo encaja todo

```mermaid
flowchart TD
    A[Escritorio o móvil] -->|Acceso privado| T[T3 Code]
    A -->|Consultas| H[Hermes]
    T --> P[CLI del proveedor]
    P --> G[Proyecto y reglas en Git]
    S[Estado local] -->|Datos filtrados| H
    S --> B[Beszel]
    D[Datos seleccionados] --> R[Restic]
    R -->|Copia cifrada| O[Destino externo]
    R -->|Resultado| C[Healthchecks]
```

El diagrama es una arquitectura de referencia. El laboratorio ejecutable cubre un resumen local, un panel vacío y una restauración efímera. Las guías explican qué debes conectar en tu propia cuenta. Puedes usar cada módulo por separado.

- [Arquitectura, decisiones y límites](guias/arquitectura.md)
- [Seguridad y privacidad](guias/seguridad.md)
- [Costes y mantenimiento](guias/costes.md)
- [Licencia MIT](LICENSE) para código, ejemplos, web y documentación. Las herramientas de terceros conservan sus propias licencias.

Al compartir mejoras, usa datos inventados. Revisa siempre el diff, los metadatos y los archivos nuevos antes de publicar.
