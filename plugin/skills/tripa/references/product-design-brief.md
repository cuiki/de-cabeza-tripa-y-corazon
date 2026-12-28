<!-- Copia de content/plantillas/product-design-brief.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# Resumen de Diseño

*Plantilla de Diseño · fase D2*

Abre la fase D2. Aquí Diseño dice cómo va a abordar el problema del [PRD](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/plantillas/prd) y qué apuestas tiene que validar la investigación. Lo escribe PD y lo firma PM.

## [Nombre y versión de la iniciativa]

| Campo | Valor |
| --- | --- |
| Autor | [PD · Nombre] |
| Preparó el borrador | [Persona o agente] |
| Revisión metodológica | [Consultor de método · Nombre] |
| Visto bueno | PM (R/A) |
| Fecha | [Mes Año] |
| Versión | [1.0] |
| Estado | [Borrador · Aprobado] |
| Basado en | [PRD · sub-página D1] (enlace al documento) |
| Audiencia | Diseño, PM, EM, Data y Analítica |

### Contexto en una página

[2 a 3 párrafos. Qué resuelve el PRD, qué arista vamos a abordar primero, por qué ahora. No copies y pegues el PRD; haz tu propia síntesis.]

### Aristas del problema

[Las 3 a 5 aristas centrales del problema, en lenguaje de diseño. Cada arista nombra una fricción concreta del usuario. Si nombra una funcionalidad, no es una arista.]

| # | Arista | Manifestación en el usuario |
| --- | --- | --- |
| 1 | [Nombre corto] | [Cómo la vive el usuario] |
| 2 | [...] | [...] |
| 3 | [...] | [...] |

### Objetivos UX

[Qué cambio de comportamiento queremos provocar. El resultado del OST es de negocio; estos son de uso. Máximo 3.]

| # | Objetivo UX | Cómo lo observamos |
| --- | --- | --- |
| 1 | [Objetivo] | [Observable conductual] |
| 2 | [...] | [...] |
| 3 | [...] | [...] |

### Hipótesis de diseño

Si el diseño [postura conceptual general], entonces el usuario [cambio observable], lo que se traduce en [efecto medible].

_Es más específica que la hipótesis de valor del PRD. Se conecta con las apuestas de diseño, que van enseguida._

### Apuestas de diseño

[Es la sección más importante del Resumen. Cada apuesta es una postura sobre cómo el diseño puede atacar una arista del problema. Describe el mecanismo, todavía sin solución. Mínimo 3, máximo 7.]

| Código | Apuesta | Arista que ataca | Hipótesis verificable |
| --- | --- | --- | --- |
| A1 | [Mecanismo conceptual en 1 línea] | [# de arista] | Creemos que [postura] resuelve [arista] porque [razonamiento]. Lo sabremos si [observable]. |
| A2 | [...] | [...] | [...] |
| A3 | [...] | [...] | [...] |

> **Regla de oro.**
> Una apuesta dice **qué** se busca lograr. El **cómo** se ve en pantalla viene después. "Entrega sin app de personal" es una apuesta. "QR que abre vista web" es una solución.

### Principios de diseño

[Reglas de decisión que el diseñador aplicará durante D2. Cada principio se traduce en decisiones concretas en la Especificación. Máximo 7.]

| # | Principio | Cómo se aplicará |
| --- | --- | --- |
| P1 | [Nombre] | [Decisión concreta que dispara] |
| P2 | [...] | [...] |

### Tensiones y costos y beneficios conocidos

[Tensiones entre apuestas, principios o restricciones del PRD. Decisiones que el diseñador va a tener que tomar.]

| Tensión | Opciones | Inclinación inicial |
| --- | --- | --- |
| [Tensión 1] | [A vs B] | [Inclinación + razón] |
| [Tensión 2] | [...] | [...] |

### Riesgos UX

[Qué podría salir mal con el enfoque, antes de probarlo. Por cada riesgo, plan B si la investigación lo confirma.]

| Riesgo | Plan B si se materializa |
| --- | --- |
| [Riesgo 1] | [Acción concreta] |
| [Riesgo 2] | [...] |

### Aprendizajes de investigación previa

[Qué sabemos ya: hallazgos de D1, tickets de Customer Success, entrevistas previas. Sin esto, las apuestas son adivinanzas.]

- [Aprendizaje 1] · [fuente] · [confirmado / respaldado / direccional]
- [Aprendizaje 2] · [fuente] · [...]
- [Aprendizaje 3] · [fuente] · [...]

### Restricciones de diseño

[Las que la Especificación tendrá que respetar y que salen del diseño: componentes existentes, accesibilidad mínima, plataformas soportadas. Las del PRD ya están en el PRD.]

- [Restricción 1]
- [Restricción 2]

### Criterios de éxito desde UX

[Cómo sabremos en investigación que el diseño funciona. Conectado a las apuestas: umbrales y observables. El detalle metodológico va en el Plan.]

| Apuesta | Umbral de éxito | Observable |
| --- | --- | --- |
| A1 | [Umbral] | [Cómo se mide] |
| A2 | [...] | [...] |

### Decisiones abiertas

[Lo que el Resumen deja sin decidir. Se cierra en la Especificación o en la investigación.]

- [Decisión abierta 1]: se cierra cuando [evento]
- [Decisión abierta 2]: se cierra cuando [evento]

### Changelog

- v1.0 · [Fecha] · Versión inicial.

### Notas de uso del Resumen

- **Máximo 2 páginas.** Si no cabe, el problema no está bien acotado o el Resumen se está comiendo la Especificación.
- **Máximo 7 apuestas.** Si salen más, están escritas como funciones. Sube el nivel de abstracción.
- **Sin bocetos, maquetas ni entidades de datos.** Todo eso va en la Especificación.
- **Apuestas escritas como hipótesis verificables.** Con la forma "creemos que X porque Y. Lo sabremos si Z". Si no, la investigación no las puede probar.
- **En orden.** El Resumen firmado dispara el [Plan de Investigación](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/plantillas/plan-de-investigacion), y el [Reporte de Hallazgos](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/plantillas/reporte-de-hallazgos) dispara la Especificación.
- **Las apuestas las escoge PD.** Un agente te puede proponer veinte en un minuto. El trabajo está en quedarse con las cinco que, si salen mal, cambian la decisión.
