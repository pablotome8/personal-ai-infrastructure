# Costes y mantenimiento

[Inicio](../README.md) · [Recuperación](06-copias.md)

El laboratorio local utiliza CPU, disco y descargas de herramientas e imágenes. No requiere contratar servicios de IA ni almacenamiento externo. El sistema permanente puede generar gastos.

| Partida | Qué medir |
| --- | --- |
| Equipo encendido | Potencia media real en vatios × horas al mes ÷ 1000 × precio del kWh. |
| Asistentes | Suscripciones activas, cuotas y llamadas a API facturadas aparte. |
| Automatización | Llamadas por ejecución × ejecuciones mensuales. Un parte determinista puede evitar llamadas al modelo. |
| Copias | Promedio almacenado, versiones, descargas, operaciones y posibles impuestos. |
| Mantenimiento | Tiempo dedicado a revisar fallos, aplicar actualizaciones y restaurar pruebas. |

Ejemplo hipotético con 12 W continuos durante 30 días y 0,20 euros por kWh. El equipo consumiría 8,64 kWh, unos 1,73 euros. Sustituye ambas cifras por tus mediciones.

## Rutina mínima

- **Cada día** revisa excepciones. Si faltan datos, conserva «sin verificar». Distingue el tamaño lógico de una copia de los bytes nuevos almacenados.
- **Al actualizar** confirma el canal estable, lee las notas de versión y comprueba los servicios activos. Las imágenes de Compose están fijadas por digest. Para renovarlas, valida el nuevo digest del proveedor y repite el ensayo y el arranque del panel.
- **Periódicamente** revisa la factura, los límites y la recuperación. En [Backblaze B2](https://www.backblaze.com/cloud-storage/pricing) contrasta almacenamiento, ancho de banda y operaciones en la cuenta. Un límite de descarga también puede interrumpir una restauración urgente.

Si dos verificaciones usan grupos distintos de datos, no presupongas que consumirán los mismos bytes. Un día con poca actividad tampoco predice el gasto mensual.
