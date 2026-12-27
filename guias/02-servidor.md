# Servidor privado con Debian

[Inicio](00-inicio.md) · [Siguiente · T3 Code](03-t3.md)

Prepara una máquina virtual nueva o un equipo de prueba con acceso físico y conexión a Internet. Si hay datos existentes, haz copia antes de instalar. Usa el [instalador oficial de Debian](https://www.debian.org/distrib/) con un usuario normal, red y hora correctas y utilidades estándar. No hace falta escritorio gráfico. Los comandos presuponen Debian 13 con systemd y un administrador autorizado.

## Consola del servidor · Bash

Comprueba `whoami`, `df -h "$HOME"` y `timedatectl`. Anota el nombre de usuario. Para mantener los servicios de tu usuario tras cerrar sesión, ejecuta este bloque desde esa cuenta en una red de confianza.

```bash
sudo apt update
sudo apt install git curl ca-certificates openssh-server python3 restic openssl
sudo systemctl enable --now ssh
sudo loginctl enable-linger "$(whoami)"
```

SSH puede escuchar también en la LAN. Limita la entrada mediante el cortafuegos de tu entorno, mantén la consola abierta mientras pruebas y evita abrir puertos del router. Instala [Tailscale en Debian](https://tailscale.com/docs/install/linux), ejecuta `sudo tailscale up` y completa la autorización. Instala [Tailscale en el cliente](https://tailscale.com/download) y únete a la misma red. Restringe el acceso a los dispositivos previstos. En el servidor consulta la dirección privada, la huella y la persistencia.

```bash
tailscale ip -4
ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub
loginctl show-user "$(whoami)" -p Linger
```

## Cliente · conexión SSH

Necesitarás el cliente OpenSSH. Introduce usuario e IP separados por una arroba. Compara la huella ED25519 con la consola antes de aceptar. Si difiere, interrumpe la conexión. Conserva esta terminal para los túneles posteriores.

**Linux con Bash**

```bash
read -r -p 'Usuario e IP de Tailscale separados por arroba: ' destino
ssh "$destino"
```

**Windows con PowerShell 7**

```powershell
$destino = Read-Host 'Usuario e IP de Tailscale separados por arroba'
ssh $destino
```

Si falla, distingue tiempo agotado (red o cortafuegos), conexión rechazada (puerto o servicio) y permiso denegado (cuenta o clave). Si el host exige clave, instala la pública desde la consola. Nunca transfieras la privada.

## Sesión del servidor

Clona una sola vez. Si el directorio existe, comprueba antes su origen. Usamos el Python de Debian para que el servidor no dependa de instalar uv.

```bash
cd "$HOME"
git clone https://github.com/pablotome8/personal-ai-infrastructure.git
cd personal-ai-infrastructure
python3 -B -m unittest discover -s laboratorio
systemctl --user --failed
```

Para el paso 05 instala [Docker con Compose](https://docs.docker.com/engine/install/debian/) con una cuenta autorizada. Mantén al agente de IA fuera del grupo Docker. En un portátil prueba la tapa y la batería estando presente. Un equipo suspendido no podrá ejecutar los avisos a su hora. Sal de SSH con `exit`.
