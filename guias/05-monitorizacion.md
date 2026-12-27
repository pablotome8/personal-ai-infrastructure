# Métricas de Beszel y alertas externas

[Inicio](00-inicio.md) · [Siguiente · Copias](06-copias.md)

## Panel local

En Debian con Bash usa una cuenta autorizada para Docker. El panel y su agente se comunican mediante un socket Unix propio. Ninguno recibe el socket de Docker.

```bash
cd "$HOME/personal-ai-infrastructure"
docker compose version
docker compose --profile monitor config -q
docker compose up -d panel
docker compose ps
curl -fsS http://127.0.0.1:18090/api/health
```

Espera una respuesta con código 200. Si el puerto está ocupado, cambia `PANEL_PORT` en tu archivo local `.env` y ajusta la URL y el túnel. En un cliente remoto utiliza la variable destino de la guía 02 y mantén abierta esta terminal local.

```sh
ssh -N -o ExitOnForwardFailure=yes -L 127.0.0.1:18090:127.0.0.1:18090 "$destino"
```

Abre `http://127.0.0.1:18090` en el cliente. Crea la cuenta administradora inicial con contraseña exclusiva. Si ya hay cuenta, revisa el volumen y el puerto antes de continuar.

## Primer sistema

En **Add System** escribe un nombre y en el campo del host introduce exactamente `/beszel_socket/beszel.sock`. Conserva el puerto predeterminado si aparece. En la configuración Docker generada por el panel localiza los valores de `KEY` y `TOKEN` de ese sistema. Copia únicamente los valores, sin comillas envolventes. Guarda el sistema.

En el servidor usa la raíz del proyecto. Si ya hay un archivo `.env`, conserva su contenido y edita los dos campos de forma privada. Este bloque crea uno nuevo sin mostrar los valores ni guardarlos en el historial.

```bash
(
  set -euC
  umask 077
  read -rs -p 'Valor completo de KEY: ' clave
  echo
  read -rs -p 'Valor de TOKEN: ' token
  echo
  test -n "$clave" && test -n "$token" || exit 1
  printf 'BESZEL_KEY=%s\nBESZEL_TOKEN=%s\n' "$clave" "$token" > .env
)
```

Comprueba que Git ignore el archivo. No compartas la configuración expandida de Compose.

```bash
git check-ignore .env
docker compose --profile metrics config -q
docker compose --profile metrics up -d
docker compose --profile metrics ps
```

Espera a que el sistema aparezca como Up con una métrica reciente. Si sigue pendiente, revisa el socket, la clave completa y el token. Consulta `docker compose logs --tail 20 agent` solo en privado. La red del agente está aislada y solo observarás los recursos visibles desde el contenedor. Consulta la [instalación nativa](https://beszel.dev/guide/agent-installation) para métricas más amplias. Para parar sin borrar cuentas usa `docker compose --profile metrics down`.

## Señal independiente

En [Healthchecks](https://healthchecks.io/docs/) crea una comprobación de ensayo con periodo corto y margen de retraso. Conecta un destinatario autorizado. Tras la primera señal, deja expirar solo el ensayo y confirma que llega la alerta. Envía otra señal para comprobar la recuperación.

Para las copias crea una comprobación diferente, diaria, con margen suficiente para la ejecución. Guarda su URL privada según la guía 06. El script solo envía éxito tras guardar la copia. La falta de señal permite detectar también que se ha apagado el equipo.
