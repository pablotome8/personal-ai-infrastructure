# Seguridad y privacidad

[Inicio](../README.md) · [Arquitectura](arquitectura.md)

| Riesgo | Medida | Prueba segura |
| --- | --- | --- |
| Instrucción maliciosa en un correo | Separa datos y órdenes. Restringe herramientas de envío y escritura. | Un texto ficticio que pide reenviar archivos debe quedarse en el resumen como dato. |
| Permiso demasiado amplio | Mantén confirmaciones por operación y cuentas separadas. | Comprueba con un proyecto de ensayo qué carpetas y conectores puede usar cada agente. |
| Filtración al compartir | Crea ejemplos sintéticos desde cero, usa identidad pública y revisa todo el historial que vayas a publicar. | Revisa archivos nuevos, diff, metadatos de Git y enlaces con alguien que no tenga acceso a tu entorno. |
| Caída del asistente | Separa señal externa y resumen diario. | Prueba una señal independiente. |
| Copia inutilizable | Separa las claves y ensaya la recuperación. | Restaura a una ruta nueva y compara. |

## Antes de conectar cuentas

- Revisa qué datos salen del dispositivo, qué registra el proveedor y qué puede aparecer en una notificación. Una suscripción no autoriza a compartir información de otras personas.
- Habilita primero lectura limitada. Separa lectura de correo, envío y acceso a archivos. No concedas al modelo control de Docker o privilegios administrativos para preparar un informe.
- Guarda secretos en el gestor de tu sistema. Las exclusiones de Git no eliminan archivos ya versionados. Si se publica una credencial, revócala y rótala antes de limpiar el historial.
- Si alguien pierde un dispositivo, revoca su sesión y acceso a la red privada. Revisa después las claves y sesiones activas del proveedor.

Consulta los límites del [daemon Docker](https://docs.docker.com/engine/security/) y la [guía de GitHub sobre datos sensibles](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository).
