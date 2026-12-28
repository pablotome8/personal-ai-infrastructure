# Personal AI Infrastructure

[Abrir la guía en el portfolio](https://pablotome8.github.io/personal-ai-infrastructure/) · [Descargar los ejemplos en ZIP](https://github.com/pablotome8/personal-ai-infrastructure/archive/refs/heads/main.zip)

**Una guía en español para trabajar con varios asistentes, operar un servidor personal y comprobar que puedes recuperar tus datos.**

Empieza con un portátil. Cambia de agente sin perder el hilo de un proyecto, prueba un parte de estado con datos ficticios y restaura un archivo desde una copia cifrada. Cuando tenga sentido, añade acceso remoto y automatizaciones.

Las instrucciones están en [guias/](guias/) y los ejemplos en [ejemplo/](ejemplo/), [laboratorio/](laboratorio/) y [servidor/](servidor/). La [versión web](https://github.com/pablotome8/pablotome8.github.io/tree/main/personal-ai-infrastructure) se mantiene a mano en el portfolio. Si cambias un paso, actualiza también el apartado correspondiente de esa página.

## [Caso práctico del servidor personal](https://pablotome8.github.io/personal-ai-infrastructure/#caso)

Si el servidor se apaga, Hermes tampoco puede avisar. Por eso separé el resumen local de la señal externa de Healthchecks. El laboratorio permite revisar con datos ficticios [cómo se trata un dato ausente](servidor/test_parte.py) y [cómo se verifica una restauración](laboratorio/ensayo.sh) sin acceder al servidor privado.

### Qué puedes reproducir

| Entorno | Qué puedes comprobar | Alcance |
| --- | --- | --- |
| Portátil con uv | El parte muestra primero los fallos y marca los datos desconocidos. | JSON ficticio, sin cuenta de IA. |
| Docker local | Restic cifra una nota, la restaura y compara los bytes. | Los datos desaparecen al salir del contenedor. |
| Servidor Debian | Hermes prepara un parte sin modelo. Un temporizador guarda una carpeta de prueba. | La entrega al móvil, la señal externa y el almacenamiento remoto son opcionales. |

En mi instalación también consulto versiones de Hermes, T3 Code, Codex, OpenCode y Antigravity. El ejemplo público de [Hermes](guias/04-hermes.md) se limita a la copia, systemd y APT. La [validación](guias/07-validacion.md) explica cómo distinguir una ejecución programada, un envío aceptado y un mensaje recibido.

## [Empieza desde cero](guias/00-inicio.md)

Sigue los pasos 00 a 07 para el montaje de referencia. El cliente puede usar Windows o Linux y el servidor usa Debian 13. Los recursos de la web son estáticos. Ejecutar los ejemplos solo utiliza los equipos y cuentas que tú configures.

## Elige tu recorrido

| Quiero… | Empieza aquí | Resultado que puedes comprobar |
| --- | --- | --- |
| Programar con dos asistentes | [01 · Escritorio](guias/01-escritorio.md) | El segundo hilo retoma el trabajo del primero. |
| Acceder desde otro equipo | [02 · Servidor](guias/02-servidor.md) y [03 · T3 Code](guias/03-t3.md) | Puedes revisar y aprobar acciones desde otro dispositivo. |
| Recibir un parte diario | [04 · Hermes](guias/04-hermes.md) | El parte distingue un fallo de copia de un resultado ausente. |
| Saber si algo falla | [05 · Monitorización](guias/05-monitorizacion.md) | Distingues consumo de recursos y falta de señal. |
| Recuperar un archivo | [06 · Copias](guias/06-copias.md) | Compruebas que lo restaurado es idéntico al original. |

## Primera prueba sin cuenta de IA

Instala [uv](https://docs.astral.sh/uv/getting-started/installation/) y abre Bash o PowerShell 7. Para clonar el proyecto necesitas [Git](https://git-scm.com/downloads). Si descargaste el ZIP, abre la carpeta extraída y salta los dos primeros comandos.

```sh
git clone https://github.com/pablotome8/personal-ai-infrastructure.git
cd personal-ai-infrastructure
uv run --no-project --python 3.12 python laboratorio/resumen.py laboratorio/estado.json
uv run --no-project --python 3.12 python -B -m unittest discover -s laboratorio
uv run --no-project --python 3.12 python -B -m unittest discover -s servidor
```

uv puede descargar Python la primera vez. El primer comando de Python lee el JSON local y muestra estas tres líneas. Los dos siguientes deben terminar en `OK` con tres y dos pruebas respectivamente.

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

En Compose, `monitor` arranca el panel y `metrics` añade el agente de Beszel tras configurar las credenciales. El perfil `backup` ejecuta el simulacro aislado. Para conservar una copia entre ejecuciones, sigue el [paso 06](guias/06-copias.md) y comprueba el [primer ciclo programado](guias/07-validacion.md).

- [Arquitectura, decisiones y límites](guias/arquitectura.md)
- [Seguridad y privacidad](guias/seguridad.md)
- [Costes y mantenimiento](guias/costes.md)
- [Licencia MIT](LICENSE) para código, ejemplos, web y documentación. Las herramientas de terceros conservan sus propias licencias.

Al compartir mejoras, usa datos inventados. Revisa siempre el diff, los metadatos y los archivos nuevos antes de publicar.
