# Hermes y el parte diario

[Inicio](00-inicio.md) · [Siguiente · Monitorización](05-monitorizacion.md)

## Comprueba primero los datos locales

En el servidor Debian con Bash usa la misma cuenta normal del ensayo. La web que estás leyendo no ejecuta estos comandos. Solo se ejecutarán cuando tú los instales.

```bash
cd "$HOME/personal-ai-infrastructure"
python3 servidor/parte.py
```

- **Copia** lee el resultado del último intento del paso 06. Antes de configurar la copia, o si han pasado más de 26 horas, debe indicar «sin verificar».
- **Sistema** consulta `systemctl is-system-running`. Si está degradado, revisa `systemctl --failed`. Esto no comprueba cada contenedor.
- **APT local** cuenta instalaciones previstas en `apt-get -s upgrade`. Usa el índice disponible en el equipo, que puede estar desactualizado. No instala nada ni califica la gravedad de cada cambio.

## Configura un perfil

Sigue la [instalación oficial](https://hermesagent.com/docs/getting-started/installation). Los comandos suponen una instalación de prueba con el perfil predeterminado. Si ya usas Hermes, comprueba el perfil activo y sus rutas antes de copiar archivos. Revisa las importaciones y configura el proveedor con `hermes setup` si quieres conversar. Ejecuta `hermes doctor` en privado. Lee la plantilla de [SOUL.md](../ejemplo/SOUL.md) antes de incorporar preferencias. Conserva revisión humana para las nuevas habilidades.

Comprueba `hermes gateway status`. Si aún no tienes un servicio y quieres ejecución continua, revisa la [guía del gateway](https://hermesagent.com/docs/user-guide/messaging) y usa `hermes gateway install` y `hermes gateway start`. Confirma la zona horaria con `date -Is`.

## Una sola tarea, sin llamadas al modelo

Revisa `hermes cron list` y `hermes cron create --help`. Si no ves `--no-agent`, consulta la [guía del planificador](https://hermesagent.com/docs/guides/cron-script-only). En el perfil predeterminado, desde la raíz de la copia en el servidor y si están libres tanto el nombre de la tarea como el archivo de destino, ejecuta el bloque una sola vez.

```bash
mkdir -p "$HOME/.hermes/scripts"
install -m 700 servidor/parte.py "$HOME/.hermes/scripts/infra-parte.py"
hermes cron create "30 8 * * *" --name "Parte de infraestructura" --script infra-parte.py --no-agent --deliver local
hermes cron list
```

Anota el identificador de la tarea de las 08:30. El destino local guarda el resultado sin enviarlo a otra persona. Para probarla ahora ejecuta lo siguiente y espera al siguiente ciclo del gateway.

```bash
read -r -p 'Identificador del parte: ' tarea
hermes cron run "$tarea"
hermes cron list
```

Comprueba fecha, resultado y tres señales en la carpeta de salidas del perfil, normalmente `~/.hermes/cron/output/`. Si falta la salida, revisa el gateway y el directorio de scripts del perfil. Tras el paso 06 repite la prueba y contrasta el estado con el diario de systemd.

## Cómo interpretar un aviso de actualización

La línea «Actualizaciones» del paso 00 procede del JSON ficticio. En este paso, «APT local» se refiere a paquetes de Debian. Las versiones de las herramientas de IA se consultan aparte en mi instalación personal.

En una ejecución real, la comprobación local detectó una versión nueva de Hermes y el resumen conservó el aviso. Una consulta manual posterior devolvió «sin verificar». Al repetirla, volvió a detectar la actualización. Esa secuencia muestra por qué conviene separar tres resultados.

**Disponible.** La consulta encontró una versión más reciente. El aviso no instala nada.

**Sin verificar.** Faltan datos fiables. Conserva el aviso y revisa la fuente antes de concluir que todo está al día.

**Sin aviso.** Si solo se publican excepciones, revisa la salida local y los errores de esa ejecución. Una consulta manual demuestra el estado actual, pero no reconstruye una comprobación anterior.

## Entrega opcional

Vincula un canal privado según la guía de mensajería. Revisa antes el destinatario, los remitentes autorizados y la vista de pantalla bloqueada. Para un chat personal de Telegram ya configurado y verificado, `hermes cron edit "$tarea" --deliver telegram` cambia la entrega. Para volver usa `hermes cron edit "$tarea" --deliver local`. Puedes detener el trabajo con `hermes cron pause "$tarea"`. Si cambias de terminal, vuelve a definir la variable con el identificador correcto.

Evita incluir correos o códigos en el parte. El ejemplo cubre solo las tres señales anteriores. El correo, los calendarios y las consultas de versiones específicas de proveedores requieren integraciones independientes y permisos acotados.
