# 12 · Protocolo de Urgencias

*Sección de [Marco de Desarrollo](#/desarrollo)*

Toda iniciativa entra por el Opportunity Mapping. La excepción son las urgencias, que se atienden de inmediato.

## ¿Qué califica como urgencia?

Es urgencia si cumple al menos uno de estos criterios:

- Afecta directamente la operación de cuentas activas (el sistema no funciona para una funcionalidad crítica)
- Genera riesgo financiero para los marchantes o administradores (cálculos incorrectos, cobros duplicados, errores en transacciones)
- Hay un riesgo legal o de seguridad de datos
- El sistema lleva caído más de 10 minutos

## ¿Qué no califica?

- Solicitudes de clientes o áreas que no cumplen los criterios anteriores, sin importar la presión comercial
- Features que "idealmente" deberían estar antes de una fecha
- Bugs de baja criticidad que no bloquean la operación del administrador

## Proceso de excepción

1. **EM evalúa** el impacto técnico y confirma si aplica alguno de los criterios de urgencia
2. **PM autoriza** la excepción. Es el único que puede declarar una urgencia; si no está disponible, autoriza Liderazgo. Nadie más.
3. **EM ejecuta** la solución con el nivel mínimo de documentación posible (al menos un registro del problema y la solución en la herramienta de gestión)
4. **[Post-mortem breve](#/plantillas/post-mortem)** (30 min) una vez resuelta la urgencia, para documentar la causa raíz y que no se repita

> **Regla:** si el problema no pone en riesgo la operación, los datos o la seguridad, entra al proceso normal en el siguiente Opportunity Mapping.
