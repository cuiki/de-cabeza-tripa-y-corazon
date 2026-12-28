# La jerarquía de métricas

*Sección de [Marco de Desarrollo](#/desarrollo)*

La jerarquía va de la NSM al Outcome y del Outcome a la Oportunidad. Todo el equipo tiene que entenderla antes de trabajar con el [Opportunity Solution Tree](#/plantillas/opportunity-solution-tree). Si no, los *Outcomes* se confunden con la *NSM* y las *Oportunidades* con los *Outcomes*.

Son tres niveles:

| Nivel | Qué mide | Quién lo define | Frecuencia de revisión |
| --- | --- | --- | --- |
| North Star Metric (NSM) | El resultado de negocio principal de la compañía | Liderazgo + PM. Ningún área puede redefinirla | Mensual / trimestral |
| Outcome del trimestre | Un comportamiento específico del usuario que Producto puede mover directamente y que contribuye a la NSM | Trío de producto (PM, PD, EM) con Data & Analytics | Trimestral, con checkpoint al tercer ciclo |
| Oportunidad | Un problema concreto del usuario que, si se resuelve, mueve el Outcome | Cualquier área que aporta evidencia; el PM prioriza | Se actualiza durante el trimestre |

![Tres niveles: la North Star Metric, que mide el resultado de negocio; debajo, el Outcome del trimestre, que es un comportamiento del usuario; y debajo, las oportunidades, que son problemas del usuario.](assets/graficos/jerarquia-de-metricas.svg)

## La North Star Metric (NSM)

En una plataforma B2B2C, la NSM puede ser el **número de cuentas activas**. En un producto que conecta administradores de tianguis con sus comerciantes, serían los administradores que usan la plataforma con regularidad y le entregan valor a su comunidad de comerciantes.

Es un indicador **rezagado (lagging)**: confirma el resultado acumulado de todo el funnel, que funciona así:

| Etapa | Qué ocurre | Actor principal |
| --- | --- | --- |
| TOFU · Awareness | Un administrador descubre el producto, generalmente por recomendación de otro administrador o por búsqueda directa | El administrador actual (boca a boca) + el producto como evidencia de valor |
| MOFU · Consideración | El administrador evalúa si la plataforma resuelve su problema de gestión | El producto. La propuesta de valor se tiene que entender sola |
| BOFU · Activación | El administrador completa su configuración inicial y genera su primer reporte | El producto. La conversión real está en el onboarding y el AHA Moment |
| Retención | El administrador sigue usando la plataforma porque le genera valor continuo | El producto + Customer Success cuando hay fricción activa |
| Expansión | El administrador incorpora más tianguis, usa más módulos, o recomienda a otros | El producto. Quien lo usa a fondo lo recomienda |
| Prevención | Se evita el churn de cuentas en riesgo | Customer Success en coordinación con el producto |

En un modelo Product-Led, **el producto es el principal motor de adquisición, activación, retención y expansión**. Las demás áreas amplifican lo que el producto genera.

> La NSM la definen **Liderazgo y PM** al inicio de cada año. Ningún área la puede mover sola ni redefinir sin esa autorización.

## El Outcome del trimestre

El Outcome es el **indicador adelantado (leading indicator)** que el equipo de Producto se compromete a mover cada trimestre. Es un cambio observable y medible en el comportamiento del usuario que el producto puede causar directamente.

Un indicador adelantado predice el resultado. Uno rezagado lo confirma cuando ya pasó.

![Una línea de tiempo con tres puntos. La oportunidad es lo que se resuelve. El Outcome avisa antes. La NSM confirma después. Cada uno lleva su ejemplo.](assets/graficos/antes-y-despues.svg)

**Ejemplo de la cadena:**

- **NSM (lagging):** número de cuentas activas. Confirma si el negocio creció.
- **Outcome (leading):** % de administradores nuevos que completan la activación en los primeros 14 días. Predice si habrá más cuentas activas.
- **Oportunidad:** el administrador nuevo no entiende qué pasos le faltan para tener la plataforma lista. Si se resuelve, más administradores completan la activación.

## Qué pasa si no existe

Sin esta jerarquía aparecen tres problemas:

1. **Nadie sabe de quién es el resultado.** Si el Outcome del trimestre es la NSM, Producto no puede demostrar su impacto, porque la NSM la mueven muchos factores.
2. **Se prioriza sin dirección.** Sin un Outcome claro, cualquier iniciativa se puede justificar. El [RICE Score](#/guias/rice) sin un Outcome de referencia optimiza reach y esfuerzo, y deja fuera el impacto estratégico.
3. **Las oportunidades quedan sueltas.** Sin la cadena causal, el equipo puede resolver problemas reales que no mueven nada del trimestre.
