# 05 · Observar el servidor

[Inicio](../README.md) · [Siguiente · Copias](06-copias.md)

## Probar el panel local

Necesitas [Docker Compose](https://docs.docker.com/compose/install/) con contenedores Linux. Desde la raíz en Bash o PowerShell 7 ejecuta lo siguiente.

```sh
docker compose --profile monitor config -q
docker compose up -d panel
docker compose ps
```

Abre [el panel local](http://127.0.0.1:18090). Debe cargar la pantalla de configuración de Beszel. El panel está vacío porque aún no hay agente. Usa una credencial exclusiva si decides crear una cuenta. Si el puerto está ocupado, copia `.env.example` a `.env` y cambia `PANEL_PORT` por un puerto local libre. No sustituyas la dirección de bucle local por una escucha pública.

Detén el laboratorio con `docker compose --profile monitor down`. El volumen del panel se conserva. Este ejemplo no monta el socket de Docker ni comparte archivos personales.

## Pasar a métricas reales

1. Sigue la [guía del agente Beszel](https://beszel.dev/guide/agent-installation) y empareja únicamente el host elegido. Usa la clave del panel que acabas de crear. Mantenla fuera del repo.
2. Comprueba la conectividad del agente y del panel según el transporte elegido. Dentro del contenedor, la dirección local señala al propio contenedor. No des por accesible el host a través de ella.
3. Comprueba el estado, la antigüedad del último dato y una métrica conocida. Si quieres observar Docker, revisa primero los privilegios de acceso. Un montaje de solo lectura del socket no limita por sí mismo las operaciones de la API.
4. En [Healthchecks](https://healthchecks.io/docs/) crea una comprobación de ensayo con su periodo y margen de retraso. Guarda la URL como secreto. Envía éxito solo después de comprobar el resultado del trabajo. Usa un canal independiente del servidor.
5. Deja vencer únicamente la señal de ensayo y confirma que recibes la alerta y la recuperación. Mantén las alertas de producción activas durante las pruebas.
