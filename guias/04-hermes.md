# 04 · Un asistente personal con límites

[Inicio](../README.md) · [Siguiente · Monitorización](05-monitorizacion.md)

## Parte local sin modelo

Desde la raíz, ejecuta `uv run --no-project --python 3.12 python laboratorio/resumen.py laboratorio/estado.json`. El programa solo interpreta tres claves y tres estados. No conecta con el servidor ni consulta versiones. Si falta el archivo, las tres señales quedan sin verificar.

| Clave | Fuente real posible | Cuándo aceptar `ok` |
| --- | --- | --- |
| `backup` | Última ejecución del trabajo de copia | Resultado correcto dentro de la ventana prevista. |
| `server` | Estado y hora del último informe del agente | Estado operativo y dato reciente. |
| `updates` | Consultas de versión a fuentes oficiales | Todas las consultas esperadas se completaron. |

Genera esos campos mediante un proceso local de confianza. Para cada uno usa `failed` ante un fallo confirmado y `unknown` cuando falten datos. Comprueba antigüedad y zona horaria en el productor. El ejemplo no detecta por sí solo si un JSON está desfasado. Una actualización disponible no implica un servicio caído.

## De la simulación a un resumen real

1. Sigue la [instalación oficial de Hermes](https://hermesagent.com/docs/getting-started/installation) en un perfil de prueba. Revisa cualquier importación propuesta. Configura un proveedor con `hermes setup` y comprueba `hermes doctor`. Evita compartir la salida completa del diagnóstico.
2. Lee el [ejemplo de SOUL.md](../ejemplo/SOUL.md). Integra solo las preferencias que quieras conservar. Mantén la revisión de nuevas skills. Deja correo, calendario y terminal fuera del ensayo.
3. En una conversación sin herramientas pega solo las tres líneas del parte. Pide «Resume esta simulación, empieza por el fallo y distingue los datos ausentes». Debe mencionar el fallo del servidor sin afirmar que hay actualizaciones.
4. Si necesitas programación, consulta `hermes cron create --help`. Usa una única tarea con hora local explícita, un script fijo y un destino privado verificado. Si solo quieres reenviar la salida, revisa el modo `--no-agent` disponible en tu versión. Para pasar datos reales al modelo, limita los conectores desde la configuración del trabajo.
5. Comprueba el siguiente disparo con `hermes cron list`. Compara hora, resultado local, mensaje preparado, estado del envío y recepción en el dispositivo. Para detenerlo, pausa la tarea en Hermes y verifica que no haya otro planificador duplicado.

No automatices una entrada fija de demostración. Antes de habilitar envíos reales, sustituye el ejemplo por mediciones actuales, decide quién las recibirá y revisa cómo se verán en la pantalla bloqueada.

### Ampliación para cinco herramientas

Consulta Hermes mediante `hermes update --check`. Para T3 compara `t3 --version` con su publicación estable. Para Codex, OpenCode y Antigravity compara cada CLI con el canal usado para instalarla. Acepta solo nombres fijos y versiones validadas. Si una fuente cambia de formato o no responde, registra «sin verificar». Conserva localmente la fecha y el resultado de cada consulta. Así puedes omitir los resultados rutinarios del mensaje sin perder la prueba de ejecución.
