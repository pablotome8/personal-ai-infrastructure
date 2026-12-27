# Validación al día siguiente

[Inicio](00-inicio.md) · [Seguridad](seguridad.md) · [Costes](costes.md)

Cierra las sesiones de prueba y vuelve a entrar desde el cliente. Espera un ciclo de ejecución real antes de confiar en el horario.

- **Acceso.** La huella SSH coincide y T3 abre la rama que esperabas. Si no, comprueba el equipo, el directorio y la cuenta del proveedor.
- **Beszel.** El agente tiene un dato reciente. Si solo ves el panel vacío, verifica la conexión por socket y el perfil metrics.
- **06:00.** La unidad de copia terminó hoy y hay una instantánea nueva con la etiqueta infra-lab. Si activaste la señal, comprueba también Healthchecks.
- **08:30.** Existe una salida de Hermes de hoy. Compara el resultado de la copia con el diario y comprueba el teléfono por separado si has activado la entrega.
- **Recuperación.** Puedes restaurar la nota en una carpeta nueva y comparar su contenido. Si no coincide, conserva origen y repositorio y diagnostica antes de eliminar nada.

## Consultas del servidor

En Debian con Bash, revisa la salida en privado. No se inician tareas ni envíos.

```bash
date -Is
loginctl show-user "$(whoami)" -p Linger
systemctl --user --failed
systemctl --user list-timers infra-copia.timer
journalctl --user -u infra-copia.service --since today --no-pager
bash "$HOME/.local/lib/infra-lab/copia.sh" lista
hermes gateway status
hermes cron list
t3 status
```

Si los servicios solo funcionan mientras estás conectado, revisa la persistencia del usuario y la suspensión. Ensaya cualquier reinicio con acceso a consola y sin trabajos activos.

## Cómo detener las pruebas

Pausa el cron de Hermes con el identificador de la guía 04, desactiva el temporizador de la guía 06 y detén los perfiles de Compose como en la guía 05. Cierra los túneles con Ctrl+C. Si instalaste T3 exclusivamente para esta prueba, consulta `t3 service uninstall --help` antes de retirarlo. Revoca únicamente los accesos del ensayo.

Con esto has probado coordinación, un parte local, métricas básicas, alertas y recuperación de una carpeta. Para datos reales todavía debes definir usuarios y permisos específicos, decidir la retención y comprobar la recuperación fuera del mismo equipo.
