# 02 · Preparar un servidor privado

[Inicio](../README.md) · [Siguiente · T3 Code](03-t3.md)

Un equipo Debian estable conectado a corriente y red es suficiente para empezar si los modelos se ejecutan fuera. Los modelos locales requieren su propio presupuesto de memoria y cómputo. Mantén acceso físico durante los cambios de red.

1. Instala [Debian](https://www.debian.org/distrib/) con un usuario de trabajo sin privilegios para los agentes. Aplica parches desde una sesión de administración. Conserva una vía de recuperación antes de cambiar el inicio de sesión.
2. Instala [Tailscale](https://tailscale.com/download) en servidor y cliente. Autoriza tus dispositivos, revisa las reglas de acceso y limita el servicio a los usuarios previstos. Comprueba `tailscale status` en ambos. Su salida contiene información personal.
3. En el servidor, instala Git y uv. Si necesitas el laboratorio Docker, sigue la [guía de Docker para Debian](https://docs.docker.com/engine/install/debian/). El acceso al daemon con privilegios equivale a control del host. Evita transferirlo al asistente.
4. Clona el proyecto desde el [inicio](../README.md) y repite las tres pruebas. Usa repositorios privados diferentes para tus proyectos y secretos fuera de Git.

### Verificación en Debian con Bash

```bash
git --version
uv --version
systemctl --failed
systemctl --user --failed
ss -lnt
```

Antes de usar un servicio desde el móvil comprueba a qué dirección escucha. Prefiere bucle local y un túnel privado con autenticación. No abras puertos del router para este recorrido. Un cliente de la red privada solo debería alcanzar los servicios previstos.

En un portátil verifica con corriente y batería qué sucede al cerrar la tapa. Prueba que puedes recuperar el acceso al salir de la sesión gráfica. Programa cualquier reinicio con los usuarios del equipo y confirma después los servicios. Nunca guardes el portátil encendido en una mochila.
