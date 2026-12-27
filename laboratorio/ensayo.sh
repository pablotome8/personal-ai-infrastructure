#!/bin/sh
# Ejecutar únicamente con el perfil backup de Compose.
set -eu
umask 077
cd "$(mktemp -d /tmp/ensayo.XXXXXXXX)"
export RESTIC_REPOSITORY="$PWD/repo" RESTIC_PASSWORD_FILE="$PWD/clave"
export RESTIC_CACHE_DIR="$PWD/cache"
head -c 32 /dev/urandom | base64 > "$RESTIC_PASSWORD_FILE"
mkdir origen
printf '%s\n' 'Registro de prueba' > origen/nota.txt
restic init >/dev/null
restic backup --quiet origen
restic check --read-data
restic restore latest --target recuperado --quiet
cmp origen/nota.txt recuperado/origen/nota.txt
echo 'Restauración verificada byte a byte'
