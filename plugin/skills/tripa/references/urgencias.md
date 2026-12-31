<!-- Copia de content/desarrollo/protocolo-de-urgencias.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# Protocolo de Urgencias

Una [iniciativa](iniciativas.md) entra cuando alguien con voto dice que sí, en el Mapeo de Oportunidades o a medio camino. Las urgencias son la excepción y se atienden de inmediato. Los ajustes chicos que caben en la [ruta Directo](https://cuiki.github.io/de-cabeza-tripa-y-corazon/desarrollo/la-bifurcacion/) tampoco esperan, porque son parte de una iniciativa que ya está aprobada.

## ¿Qué califica como urgencia?

*Gráfico: Una lista de cuatro criterios. Si cumple al menos uno, es urgencia: EM evalúa, PM autoriza, EM ejecuta y se hace un Post Mortem de 30 minutos. Si no cumple ninguno, quien tiene el voto decide si entra.*

Es urgencia si cumple al menos uno de estos criterios:

- Afecta directamente la operación de cuentas activas (el sistema no funciona para una funcionalidad crítica)
- Genera riesgo financiero para los comerciantes o administradores (cálculos incorrectos, cobros duplicados, errores en transacciones)
- Hay un riesgo legal o de seguridad de datos
- El sistema lleva caído más de 10 minutos

## ¿Qué no califica?

- Solicitudes de clientes o áreas que no cumplen los criterios anteriores, sin importar la presión comercial
- Funciones que "idealmente" deberían estar antes de una fecha
- Errores de baja criticidad que no bloquean la operación del administrador

## Proceso de excepción

1. **EM evalúa** el impacto técnico y confirma si aplica alguno de los criterios de urgencia
2. **PM autoriza** la excepción. Es el único que puede declarar una urgencia; si no está disponible, autoriza Liderazgo. Nadie más.
3. **EM ejecuta** la solución con el nivel mínimo de documentación posible (al menos un registro del problema y la solución en la herramienta de gestión)
4. **[Post Mortem breve](post-mortem.md)** (30 min) una vez resuelta la urgencia, para documentar la causa raíz y que no se repita

## Qué puede hacer un agente en una urgencia

Un agente que vigila el sistema suele enterarse antes que nadie. Puede hacer tres cosas sin esperar:

- **Avisar** a EM y a PM, con lo que ve y desde cuándo.
- **Regresar a la versión anterior**, si ese regreso está escrito en [La mesa](https://cuiki.github.io/de-cabeza-tripa-y-corazon/la-mesa/) como algo que hace solo.
- **Juntar la evidencia** para el Post Mortem mientras el equipo resuelve.

Declarar la urgencia, tocar datos y avisarle a los usuarios le toca a una persona.

> **Regla:** si el problema no pone en riesgo la operación, los datos o la seguridad, sigue el proceso normal: quien tiene el voto decide si entra ahora o en el siguiente Mapeo de Oportunidades.
