<!-- Copia de content/plantillas/reporte-de-hallazgos.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# Reporte de Hallazgos

*Plantilla de investigación (práctica del [Motor de Evidencia](https://cuiki.github.io/de-cabeza-tripa-y-corazon/evidencia/)) · fases D2, D3 y D5*

Cierra el estudio con un veredicto por apuesta y una recomendación. Lo escribe PD y lo presenta en vivo, en una sesión de 30 minutos donde el equipo discute y PM toma la decisión. Si el borrador lo preparó un agente, lo presenta de todos modos una persona que pueda defenderlo sin leerlo.

## [Nombre del estudio]

| Campo | Valor |
| --- | --- |
| Estudio | [Nombre] |
| Iniciativa | [Nombre] |
| Fase del [Marco de Desarrollo](https://cuiki.github.io/de-cabeza-tripa-y-corazon/desarrollo/) | D[#] |
| Responsable del reporte | [Nombre] |
| Preparó el análisis | [Persona o agente · quién lo revisó] |
| Fecha de cierre | [Fecha] |
| Audiencia | [Equipo · roles] |
| Anexa a | [Especificación de Iniciativa](https://cuiki.github.io/de-cabeza-tripa-y-corazon/desarrollo/la-especificacion-de-iniciativa/) D[#] · [Sub-página] |
| Versión | [v1.0 · Final] |

### Resumen ejecutivo

[Máximo una página. Es lo que casi todo el equipo va a leer.]

#### Veredicto global

> - **Verde: Construir** · _[N de N] apuestas pasan. Avanzar a [siguiente fase / construcción]._
> - **Ámbar: Cambiar** · _[N de N] apuestas pasan. Ajustar [aspectos específicos] antes de construir._
> - **Rojo: Descartar** · _[N de N] apuestas pasan. Volver a los pendientes (*backlog*) de oportunidades._
>
> Deja solo el veredicto que aplica y borra los otros dos.

#### Resumen del estudio

[Una frase: _"Evaluación de concepto moderada de [funcionalidad]. N=[#] participantes. Ejecutado entre [fecha] y [fecha]. [N] apuestas evaluadas."_]

#### Hallazgos principales

> [Tres a cinco puntos cortos. Cada uno con su N específico.]
>
> - Los administradores (X de Y) [comportamiento] cuando [condición]. La estrategia de [X] funciona.
> - X de Y administradores expresan [preocupación/observación] sobre [aspecto]. Implicación: [...].
> - La narrativa de [X] resuena en [segmento A] pero genera fricción en [segmento B] (X de Y vs 0 de Y). Requiere segmentación.

#### Recomendación

> [Una sola frase con la acción que el equipo debe tomar.]
>
> - Si es construir: _"Avanzar a UI a detalle de [X] sin cambios estructurales al concepto. Programar [siguiente fase] para [fecha]."_
> - Si es cambiar: _"Avanzar a UI a detalle con [N] rediseños puntuales: (1) [...], (2) [...], (3) [...]."_
> - Si es descartar: _"Descartar [X] en su forma actual. Documentar los hallazgos para informar futuros intentos. Liberar capacidad para [siguiente iniciativa]."_

### Contexto del estudio

#### La iniciativa

[Dos párrafos máximo:
1. Qué es [iniciativa] (en una frase) y qué fricción busca resolver.
2. Por qué entró a carril de exploración (referencia al PRD y al Plan).]

#### La pregunta de investigación

> **Pregunta principal:** [Una frase, copiada de la Ficha de Prueba sin modificar.]  
> **Sub-preguntas:**  
> [Sobre A1]  
> [Sobre A2]  
> [Sobre A#]

#### Las apuestas validadas

| Apuesta | Veredicto |
| --- | --- |
| A1 [Nombre] | [PASA / AMBIGUO / NO PASA] |
| A2 [Nombre] | [...] |
| A3 [Nombre] | [...] |
| ... |  |

_El detalle de cada apuesta va en "Hallazgos por apuesta"._

#### Lo que el estudio no valida

[Di las limitaciones del estudio para que nadie extrapole de más.]

- [Diseño visual / UI a detalle (se valida en Fase 2 con prototipo de UI definitiva)]
- [Operabilidad real bajo condiciones de uso]
- [Funcionalidades de otros roles]
- [Desempeño, velocidad, microinteracciones]
- [Decisiones que el responsable dio por hechas y no se probaron]
- [Limitaciones que aparecieron durante la ejecución]

### Validez del estudio

#### Metodología

[Una frase: _"Evaluación de concepto moderada vía Zoom, [N] participantes, [duración promedio] por sesión, ejecutado entre [fecha] y [fecha]."_
Si hubo desviaciones significativas del Plan original, mencionarlas aquí.]

#### Participantes

| ID | Perfil | Tamaño operación | Madurez | Modalidad |
| --- | --- | --- | --- | --- |
| P1 | [Cliente · uso medio] | [Mediano (X u)] | [Mixta] | [Zoom · 70 min] |
| P2 | [...] | [...] | [...] | [...] |
| ... |  |  |  |  |

#### Validez de los datos

Responde cuatro preguntas y sé específico con los límites. El lector confía más en un estudio cuyos límites conoce que en uno que parece esconder algo.

- **¿La muestra es representativa?** Comparar la composición real contra las cuotas planeadas en la Ficha de Prueba. Si hubo desbalances (ej. menos prospectos de los planeados), declararlo.
- **¿Qué tan confiable es cada hallazgo principal?** Confirmado, respaldado o direccional. Las definiciones están en [Análisis](https://cuiki.github.io/de-cabeza-tripa-y-corazon/evidencia/analisis/#que-tan-confiable-es-lo-que-sabemos).
- **¿Los hallazgos están triangulados?** Para cada hallazgo principal, qué fuente alternativa lo confirma (Customer Success, analítica, demos previas). Si un hallazgo solo viene de las sesiones, marcarlo como _"no triangulado, confianza media"_.
- **¿Hubo factores que comprometen los datos?** Sesiones acortadas, problemas técnicos, sesgos del facilitador identificados durante el análisis.

### Hallazgos por apuesta

> **Repetir esta estructura para cada apuesta A1 a A#.** Usa el mismo orden de la Ficha de Prueba. Si las ordenas por veredicto, sesgas la lectura.

#### Apuesta A[#] · [Nombre]

**Veredicto:** [PASA / AMBIGUO / NO PASA]

**Conteo cuantitativo:**

- [N de N] sesiones con valencia positiva.
- [N de N] sesiones con valencia negativa.
- [N de N] sesiones con valencia ambigua.

##### Hallazgo central

[Afirmación principal sustentada en los datos. Sujeto explícito + verbo accionable + condición + N específico.]

##### Hallazgos de soporte

- [Patrón secundario que matiza]
- [Patrón secundario que complementa]

##### Cita ilustrativa

> _"[Cita textual que resume el hallazgo, anonimizado con código de participante.]"_ P[#]

##### Aprendizaje

> **Hallazgo:** [resumen del hallazgo central]. **Interpretación:** [qué significa para la decisión]. **Implicación:** [acción concreta que el equipo puede tomar].

---

[Repetir para A2, A3, ... A#]

### Hallazgos emergentes

Aparecieron durante el análisis y no corresponden a ninguna apuesta. Se reportan porque pueden servir después.

- **[Tema emergente 1]:** [N sesiones donde apareció]. [Implicación].
- **[Tema emergente 2]:** [...]

### Aprendizajes consolidados

[Los 3 a 5 aprendizajes centrales del estudio, formulados con la fórmula Hallazgo · Interpretación · Implicación. Son los que se presentan en la sesión en vivo.]

### Recomendación

#### Veredicto global y justificación

> [Veredicto + N de apuestas que pasan + justificación corta.]
>
> Incluye:
>
> - Cuál es la recomendación.
> - Por qué, con razones además del conteo.
> - Riesgos identificados de seguir esta recomendación.
> - Riesgos identificados de no seguirla (alternativas consideradas).

#### Cambios al concepto (si aplica)

[Si la recomendación es cambiar, listar los rediseños específicos. Si es construir sin cambios, mencionar explícitamente. Si es descartar, omitir.]

| # | Cambio | Responsable | Cuándo |
| --- | --- | --- | --- |
| 1 | [Cambio concreto] | [Rol] | [Sprint / fecha] |
| 2 | [...] | [...] | [...] |

#### Plan de Fase 2 (si aplica)

[Si la recomendación es construir o cambiar, declarar cuándo y cómo se ejecuta la Fase 2. Si es descartar, omitir.]
- **Cuándo:** [plazo estimado]
- **Pre-requisitos:** [UI a detalle, herramienta de prueba asíncrona, hallazgos procesados, etc.]
- **Tamaño:** [muestra estimada]
- **Pregunta principal:** [qué validamos en Fase 2 que no se validó aquí]

#### La decisión

_Se llena al terminar la sesión de presentación._

- **Decisión:** [construir / cambiar / descartar]
- **Decidió (PM):** [Nombre] · [AAAA-MM-DD]
- **Lo que se discutió y pesó:** [una o dos líneas, con las objeciones que quedaron]

#### Hallazgos para futuras iniciativas

[Hallazgos que no se atienden en esta iniciativa y pueden servirle a otra.]

- [Hallazgo emergente que informa otra área del producto]
- [Patrón que sugiere segmentación futura]

### Anexos

#### Repositorio de evidencia

- **Grabaciones:** [enlace a carpeta]
- **Transcripciones:** [enlace]
- **Plantilla de notas finalizada:** [enlace al Sheets con observaciones etiquetadas]
- **[Plan de Investigación](plan-de-investigacion.md):** [enlace]
- **[Ficha de Prueba](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/ficha-de-prueba/):** [enlace]
- **Consentimientos firmados:** [enlace, solo accesible para responsable del estudio]

#### Glosario de términos

Inclúyelo si alguien de fuera del equipo va a leer el reporte. Si no, borra esta sección.

[Términos comunes a definir si aplica: Apuesta · Observable · Valencia · Triangulación · N=X · Carril de exploración · Especificación de Iniciativa D[#]. Las definiciones están en el [glosario](https://cuiki.github.io/de-cabeza-tripa-y-corazon/evidencia/glosario/).]

#### Cambios al plan original

[Si se desviaron del Plan (cambios al guion, ajustes al reclutamiento, decisiones en el camino), anótenlo aquí para poder auditar la decisión final.]

- D[#]: [cambio específico y razón]
- D[#]: [...]
