# Recuperación y copia diaria

[Inicio](00-inicio.md) · [Siguiente · Validación](07-validacion.md)

## Simulacro opcional sin datos reales

Desde la raíz del proyecto con Docker Compose y contenedores Linux, ejecuta `docker compose run --rm --no-deps recovery`. La primera vez se descarga una imagen. El ensayo usa una clave aleatoria y almacenamiento temporal sin red. La última línea debe decir «Restauración verificada byte a byte». Al salir no queda copia. El resto de esta guía usa Restic instalado en Debian.

## Prepara una carpeta de prueba

**Servidor Debian, Bash, usuario normal.** El ejemplo solo respalda `~/datos-lab`. No protege bases de datos ni el resto del servidor. Para esta demostración usa la misma cuenta del parte de Hermes y solo archivos inventados. Antes de usar datos sensibles separa el usuario de copias del de los agentes y comparte únicamente el estado agregado.

Empieza sin configuración previa de infra-lab ni carpeta datos-lab. Si ya existen, detente antes de escribir. Usa la misma sesión Bash para conservar las variables.

```bash
cd "$HOME/personal-ai-infrastructure"
restic version
umask 077
mkdir "$HOME/datos-lab"
( set -C; printf 'Ensayo de recuperación\n' > "$HOME/datos-lab/nota.txt" )
mkdir -p "$HOME/.config/infra-lab" "$HOME/.local/lib/infra-lab" "$HOME/.config/systemd/user"
install -m 700 servidor/copia.sh "$HOME/.local/lib/infra-lab/copia.sh"
cfg="$HOME/.config/infra-lab"
( set -C; openssl rand -hex 32 > "$cfg/clave" )
```

Guarda una copia protegida de la clave y la información del destino fuera del servidor. Si pierdes la contraseña del repositorio, el proveedor no podrá recuperar su contenido.

## Elige un único destino

**Local para aprender.** Esta opción comparte disco con el origen y no cubre la pérdida del equipo.

```bash
( set -C; printf '%s\n' "$HOME/repositorio-lab" > "$cfg/destino" )
```

**Alternativa con Backblaze B2.** Omite el bloque local. Crea un bucket privado exclusivo y una [clave de aplicación S3](https://www.backblaze.com/docs/cloud-storage-s3-compatible-app-keys) limitada a ese bucket, con acceso suficiente para listar, leer, escribir y gestionar los bloqueos del repositorio. Revisa costes y límites de descarga. En la ficha del bucket copia el endpoint S3 de la región. Se utilizará el formato de [Restic para S3](https://restic.readthedocs.io/en/stable/030_preparing_a_new_repo.html).

```bash
(
  set -euC
  umask 077
  read -r -p 'Host S3 de B2 sin https ni barra final: ' host
  read -r -p 'Nombre del bucket privado: ' bucket
  [[ $host =~ ^s3[.][a-z0-9-]+[.]backblazeb2[.]com$ ]] || exit 1
  [[ $bucket =~ ^[A-Za-z0-9-]+$ ]] || exit 1
  read -rs -p 'Identificador de la clave de aplicación: ' id
  echo
  read -rs -p 'Clave de aplicación: ' secreto
  echo
  test -n "$id" && test -n "$secreto" || exit 1
  printf 's3:https://%s/%s/infra-lab\n' "$host" "$bucket" > "$cfg/destino"
  printf '%s\n' "$id" > "$cfg/b2-id"
  printf '%s\n' "$secreto" > "$cfg/b2-key"
)
```

## Guarda y restaura antes de programar

Usa `init` únicamente para un destino nuevo. Para recuperar un repositorio existente, repón la configuración y comienza por `lista`. Para el ensayo nuevo ejecuta en orden y detente en el primer error.

```bash
copia="$HOME/.local/lib/infra-lab/copia.sh"
bash "$copia" init
bash "$copia" guardar
bash "$copia" lista
bash "$copia" verificar
bash "$copia" recuperar
```

El último comando imprime una carpeta nueva. Introduce su ruta completa. Una ruta absoluta se recupera con su jerarquía original dentro de esa carpeta.

```bash
read -r -p 'Carpeta recuperada: ' recuperado
cmp "$HOME/datos-lab/nota.txt" "$recuperado$HOME/datos-lab/nota.txt" && echo 'Contenido idéntico'
python3 servidor/parte.py
```

El script recupera la última instantánea etiquetada infra-lab en un repositorio dedicado. Si el usuario o equipo ha cambiado, localiza la nota con `find "$recuperado" -name nota.txt`.

## Qué demuestra cada comprobación

**Inventario.** `lista` permite comprobar la fecha y la etiqueta de la instantánea. Una entrada en el inventario no demuestra que puedas abrir un archivo.

**Integridad.** `verificar` ejecuta `restic check` sin leer todos los datos de las copias. El simulacro temporal sí usa `--read-data` sobre su pequeño repositorio local. Antes de repetir una lectura completa en un destino remoto, revisa los límites de descarga.

**Recuperación.** `cmp` compara la nota restaurada con la original. Si coinciden, has comprobado ese archivo. Para ensayar la pérdida del servidor, repite la restauración en otro equipo con la clave y la información del destino guardadas por separado.

## Señal de éxito opcional

Si has preparado una comprobación diaria en la guía 05, guarda su URL estándar de Healthchecks. Omite este bloque si no deseas envíos. Solo se admite el dominio hc-ping.com y un UUID. Al guardar una copia se enviará una señal HTTPS sin adjuntar los archivos.

```bash
(
  set -euC
  umask 077
  read -rs -p 'URL privada de señal de éxito: ' aviso
  echo
  printf '%s\n' "$aviso" > "$cfg/aviso"
)
```

## Calendario del servidor

Revisa los archivos de systemd antes de instalarlos. La prueba del servicio hace otra copia real. Habilita el temporizador únicamente si el resultado fue success. Se ejecuta a las 06:00 locales y puede recuperar una ejecución perdida al activarse.

```bash
install -m 600 servidor/infra-copia.service servidor/infra-copia.timer "$HOME/.config/systemd/user/"
systemctl --user daemon-reload
systemctl --user start infra-copia.service
systemctl --user show infra-copia.service -p Result
```

```bash
systemctl --user enable --now infra-copia.timer
systemctl --user list-timers infra-copia.timer
```

Si falla, revisa `journalctl --user -u infra-copia.service -n 25` en privado. Una copia correcta con fallo posterior de señal puede aparecer como correcta en el parte. Contrasta también la unidad y Healthchecks. Para parar las siguientes ejecuciones usa `systemctl --user disable --now infra-copia.timer`.

El ejemplo conserva todas las instantáneas. Mide el crecimiento y define retención antes de dejarlo funcionando indefinidamente. Simula cualquier cambio con `restic forget --dry-run` sobre el destino correcto. Leer bloques completos consume descargas. Conserva una copia independiente y valida desde otra máquina. Para bases de datos usa volcados coherentes del motor.
