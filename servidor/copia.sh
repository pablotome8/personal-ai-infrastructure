#!/bin/bash
# Ensayo persistente de una carpeta. Ninguna operación elimina instantáneas.
set -eu
umask 077
cfg="$HOME/.config/infra-lab"
state="$HOME/.local/state/infra-lab"
mkdir -p "$state"
export RESTIC_PASSWORD_FILE="$cfg/clave"
export RESTIC_REPOSITORY_FILE="$cfg/destino"
if [ -f "$cfg/b2-id" ] || [ -f "$cfg/b2-key" ]; then
    AWS_ACCESS_KEY_ID=$(cat "$cfg/b2-id")
    AWS_SECRET_ACCESS_KEY=$(cat "$cfg/b2-key")
    export AWS_ACCESS_KEY_ID AWS_SECRET_ACCESS_KEY
fi
case "${1:-}" in
    init) exec restic init ;;
    lista) exec restic snapshots ;;
    verificar) exec restic check ;;
    recuperar)
        destino=$(mktemp -d "$HOME/recuperado.XXXXXXXX")
        restic restore latest --tag infra-lab --target "$destino"
        printf '%s\n' "$destino"
        ;;
    guardar)
        if restic backup --tag infra-lab "$HOME/datos-lab"; then
            resultado=ok
        else
            resultado=failed
        fi
        printf '%s %s\n' "$resultado" "$(date +%s)" > "$state/ultima.tmp"
        mv "$state/ultima.tmp" "$state/ultima"
        [ "$resultado" = ok ] || exit 1
        if [ -f "$cfg/aviso" ]; then
            url=$(cat "$cfg/aviso")
            [[ $url =~ ^https://hc-ping[.]com/[a-f0-9-]{36}$ ]] || exit 2
            printf 'url = "%s"\n' "$url" | curl -qfsS --proto '=https' --max-time 10 --retry 1 --output /dev/null --config -
        fi
        ;;
    *) echo 'Uso: copia.sh init|guardar|lista|verificar|recuperar' >&2; exit 2 ;;
esac
