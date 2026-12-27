# Arquitectura y decisiones

[Inicio](../README.md) · [Seguridad](seguridad.md) · [Costes](costes.md)

## Quién decide y dónde vive el estado

| Componente | Conserva | Límite |
| --- | --- | --- |
| Git, AGENTS.md y skills | Código, convenciones y procedimientos revisables | Una regla escrita no restringe permisos del sistema. |
| T3 Code | Proyectos, agentes e hilos de desarrollo | Las cuotas, herramientas y confirmaciones dependen del proveedor. |
| Hermes | Preferencias, tareas y conversaciones personales | La memoria puede equivocarse. Las decisiones técnicas viven con el proyecto. |
| Notas personales | Material que quieres consultar y editar, por ejemplo en Notion | No hace falta conectar las notas para programar. |
| Beszel y señal externa | Métricas y detección de silencios | Un panel en el servidor deja de responder cuando cae el servidor. |
| Restic | Versiones cifradas de archivos seleccionados | El repositorio de copias y su clave requieren protección independiente. |

## Un día de uso

Abres una rama en el portátil. Al agotar la cuota del primer agente, guardas el cambio y el estado de las pruebas. Otro proveedor abre la misma rama. Antes de continuar, comprueba los archivos y explica qué queda por hacer. Si trabaja en otro equipo necesitará acceso al commit y a las dependencias.

En paralelo, un proceso local prepara el estado de la copia y de los servicios. Hermes recibe solo el resultado filtrado. Una alerta externa sigue vigilando los fallos incluso si el asistente está apagado.

## Decisiones reversibles

- **Empieza local.** Un servidor tiene sentido si trabajas desde varios equipos o necesitas tareas con el portátil apagado.
- **Un trabajo por herramienta.** Deja los proyectos en T3 y el asistente personal en Hermes. Conecta ambos solo si existe una tarea concreta que lo justifique.
- **Preferencia por funciones nativas.** Empieza con la CLI, los temporizadores y las aprobaciones del proveedor. Añade un conector cuando reduzca trabajo medible.
- **Salida sencilla.** Conserva las decisiones en Markdown y prueba la restauración antes de depender de una interfaz. Si se agota una cuota, aún puedes revisar el proyecto con Git.
