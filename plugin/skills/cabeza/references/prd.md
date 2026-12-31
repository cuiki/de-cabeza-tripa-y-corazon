<!-- Copia de content/plantillas/prd.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# PRD

*Plantilla de Producto · fase D1*

El PRD (Product Requirements Document, o documento de requerimientos de producto) define **el problema y qué debe lograr la solución**. Es la sub-página D1 de la [Especificación de Iniciativa](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/especificacion-de-iniciativa/). Sin PRD aprobado no se compromete ningún diseño.

| | |
| --- | --- |
| Quién lo aprueba | PM, que también es su autor principal |
| Quién aporta | Data y Analítica ayuda a redactarlo · PD y Customer Success llevan evidencia · EM informa límites técnicos · un agente puede preparar el borrador |
| Cuándo se escribe | Al aprobarse la iniciativa, en el [Mapeo de Oportunidades](opportunity-solution-tree.md) o a medio camino |
| Qué dispara | El [Resumen de Diseño](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/resumen-de-diseno/), o el [RFC](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/rfc/) y la [Especificación de Diseño](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/especificacion-de-diseno/) si la incertidumbre es baja |

> **Regla:** el PRD describe el problema, y la solución se queda fuera. Si menciona componentes de UI, pantallas o tecnologías, está invadiendo el dominio de PD o de EM. Revísalo con más cuidado si lo escribió un agente, que suele llegar a la solución en el segundo párrafo.

| Campo | Valor |
| --- | --- |
| Preparó el borrador | [Persona o agente] |
| Aprueba (PM) | [Nombre] · [AAAA-MM-DD] |

## Contexto

[1 o 2 párrafos: qué está pasando, desde cuándo, a quién le pasa y por qué atenderlo ahora.]

## Por qué ahora

_Para quien decide sin haber estado en la investigación. Cómo se prepara está en la [guía para presentar una decisión](explicar-una-decision.md)._

- **Por qué le importa a quien decide:** [qué cambia en lo que esa persona tiene que lograr este trimestre]
- **Cuánto cuesta no hacer nada:** [cuántas veces pasa × cuánto cuesta cada vez] · **qué tan confiable es:** [Confirmado / Respaldado / Direccional / Supuesto / No se sabe]
- **El primer paso con lo que ya tenemos:** [algo que se puede empezar esta semana, con la gente y las herramientas de hoy]

## JTBD

_El trabajo que el usuario intenta resolver, en el formato de Alan Klement._

**Cuando** [situación], **quiero** [motivación], **así puedo** [resultado].

## Evidencia

_Cada fuente es una persona, un registro o una medición. Lo que genera una IA no va en esta tabla. Las etiquetas que dicen qué tan confiable es un dato están en [Análisis](https://cuiki.github.io/de-cabeza-tripa-y-corazon/evidencia/analisis/#que-tan-confiable-es-lo-que-sabemos)._

| Fuente | Tipo | Dato concreto | Fecha | Qué tan confiable es |
| --- | --- | --- | --- | --- |
| [De dónde sale, con enlace] | [Cuantitativa / Cualitativa] | [El dato, sin conclusiones] | [AAAA-MM-DD] | [Confirmado / Respaldado / Direccional / Supuesto] |

**A quién oímos:** [quién del equipo habló con alguien que vive este problema, y cuándo.]

**Lo que estos datos no prueban:** [límites de la evidencia: muestra, método, lo que todavía es suposición.]

## Hipótesis de valor

Si [el usuario puede hacer algo que hoy no puede], entonces [qué cambia para él], resultando en [qué observaremos].

## Hipótesis causal

_Conecta el problema con el resultado del trimestre. Sin ella, la iniciativa no entra al árbol._

"Creemos que [problema del usuario] impide [comportamiento que el resultado busca mover] porque [evidencia concreta]. Si resolvemos este problema, [comportamiento] mejorará, lo que moverá el resultado del trimestre."

## Requerimientos de producto

_Qué debe hacer el sistema, nunca cómo se ve ni cómo se construye. Las seis categorías, con ejemplos, están en [Tipos de requerimientos](https://cuiki.github.io/de-cabeza-tripa-y-corazon/desarrollo/tipos-de-requerimientos/). La que no aplique se marca "No aplica"._

| ID | Categoría | Requerimiento |
| --- | --- | --- |
| RF1 | Funcional | [Qué capacidad debe tener el sistema] |
| RN1 | Regla de negocio | [La lógica comercial específica] |
| UX1 | Objetivo de experiencia | [Qué debe lograr el usuario, sin decir cómo] |
| RD1 | De datos | [Qué información se captura, persiste y muestra] |
| RC1 | De cumplimiento | [Marco legal o regulatorio que aplica] |
| RI1 | De integración | [Qué sistema externo participa y qué se intercambia] |

## Alcance

**Dentro:** [lo que esta iniciativa se compromete a resolver.]

**Fuera:** [lo que alguien podría esperar y no se hará, con su razón.]

_Después del arranque, todo cambio de alcance pasa por el Registro de cambios de alcance de la [Especificación de Iniciativa](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/especificacion-de-iniciativa/)._

## Supuestos críticos

_Lo que damos por cierto sin haberlo comprobado. Es crítico si, al ser falso, tumba la iniciativa._

| Supuesto o dato que falta | ¿Crítico? | Quién lo tiene | Cómo lo validamos |
| --- | --- | --- | --- |
| [Supuesto] | [Sí / No] | [Nombre, área o "no se sabe"] | [Método y momento] |

## Criterios de éxito comprometidos

| Criterio | Métrica asociada | Evento de analítica | Línea base | Meta |
| --- | --- | --- | --- | --- |
| [Qué tiene que pasar] | [Cómo se mide] | `[nombre_del_evento]` | [Valor y fecha] | [Valor y fecha] |

> **Regla:** estos criterios se copian tal cual al [Reporte de Impacto](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/reporte-de-impacto/). No se redefinen después de ver los datos.

### Contramétrica

_Lo que no debe empeorar mientras mejora lo demás._

- **Métrica:** [qué vigilamos y su valor de hoy]
- **Evento de analítica:** `[nombre_del_evento]`
- **Umbral de alerta:** [valor en el que nos detenemos a revisar]

### Cuándo paramos

_Se escribe antes de empezar. Después, siempre hay una razón para seguir un poco más._

- **Señal:** [qué tendríamos que ver, con número]
- **Fecha para revisarla:** [AAAA-MM-DD]
- **Quién decide parar:** [Nombre]

### Enfoque de medición

- [ ] **Continuo:** la adopción se puede medir semana a semana
- [ ] **Periódico:** el impacto tarda más; se mide al mes 1 y al mes 3

**Justificación:** [por qué este enfoque.]

## Definición de listo · compuerta D1 → D2

- [ ] Hipótesis causal redactada y anclada al resultado del trimestre
- [ ] Evidencia confirmada con al menos dos fuentes independientes, y ninguna es la respuesta de una IA
- [ ] Quien aprueba ya oyó a alguien que vive el problema
- [ ] JTBD escrito
- [ ] Requerimientos de producto y alcance definidos
- [ ] Supuestos críticos identificados, con su forma de validarlos
- [ ] Criterios de éxito con línea base, meta y evento de analítica
- [ ] Contramétrica, regla para parar y enfoque de medición definidos
- [ ] Escrito cuánto cuesta no hacer nada, o que no se sabe
- [ ] Puntaje RICE calculado en la página raíz de la Especificación de Iniciativa
- [ ] PM define el carril y la ruta, y aprueba el paso a D2

---

**Fuentes:** [lista de documentos, tableros y sesiones, con fecha.]
