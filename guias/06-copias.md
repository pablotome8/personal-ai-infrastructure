# 06 · Recuperar antes de confiar

[Inicio](../README.md) · [Costes](costes.md)

## Simulacro local

Desde la raíz, con Docker Compose y contenedores Linux, ejecuta el mismo comando en Bash o PowerShell 7.

```sh
docker compose run --rm --no-deps recovery
```

La primera ejecución descarga una imagen. Después el [ensayo](../laboratorio/ensayo.sh) se ejecuta sin red sobre almacenamiento temporal. Genera una clave aleatoria, crea un repositorio Restic, guarda una nota inventada, lee y verifica todos los bloques, restaura en otra carpeta y compara los bytes.

La última línea debe decir **Restauración verificada byte a byte**. Si falla, revisa el primer error. Un fallo de descarga de la imagen es distinto de un fallo de integridad. Al terminar desaparecen la clave y la copia de prueba. Este ejercicio no protege datos reales.

## Preparar una copia real

1. Haz inventario de datos irremplazables, configuración y credenciales de recuperación. Para bases de datos usa volcados coherentes o el procedimiento del motor.
2. Define cuánto trabajo puedes perder y cuánto puedes tardar en volver a operar. Elige frecuencia, retención y una copia independiente según esos objetivos.
3. Instala [Restic](https://restic.readthedocs.io/en/stable/) y elige [un destino compatible](https://restic.readthedocs.io/en/stable/030_preparing_a_new_repo.html). Separa credenciales de almacenamiento y contraseña de cifrado. Guarda fuera del servidor una copia protegida de las instrucciones y de las credenciales de recuperación.
4. Empieza con una carpeta de prueba en un repositorio nuevo. Tras la copia, valida `restic snapshots` y `restic check`. Para leer bloques, usa `restic check --read-data` o grupos como `restic check --read-data-subset=1/20`. En almacenamiento remoto estas lecturas pueden consumir cuota. Avanza al grupo siguiente solo si el actual termina correctamente.
5. Restaura una instantánea identificada en un directorio vacío separado. Compara contenido, permisos y funcionamiento de la aplicación. Mide cuánto tardaste y documenta qué faltó.
6. Antes de excluir un binario, reconstruye la versión exacta y verifica que funciona. Simula cualquier cambio de retención con `restic forget --dry-run` y las opciones de retención que pretendas usar. No borres la única copia recuperable.

Si una restauración falla, conserva el origen y la copia, registra el error sin credenciales y prueba desde un entorno limpio. No ejecutes una reparación destructiva como primer paso.
