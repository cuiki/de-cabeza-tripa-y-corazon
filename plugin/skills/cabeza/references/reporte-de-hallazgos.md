<!-- Copia de content/plantillas/reporte-de-hallazgos.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# Reporte de Hallazgos

*Plantilla de Research (práctica del [Motor de Evidencia](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/evidencia)) · fases D2, D3 y D5*

Cierra el estudio con un veredicto por apuesta y una recomendación. Lo escribe PD y lo presenta en vivo, en una sesión de 30 minutos donde el equipo discute y PM firma la decisión. Si el borrador lo preparó un agente, lo presenta de todos modos una persona que pueda defenderlo sin leerlo.

## [Nombre del estudio]

| Campo | Valor |
| --- | --- |
| Estudio | [Nombre] |
| Iniciativa | [Nombre] |
| Fase del [Marco de Desarrollo](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/desarrollo) | D[#] |
| Owner del reporte | [Nombre] |
| Preparó el análisis | [Persona o agente · quién lo revisó] |
| Fecha de cierre | [Fecha] |
| Audiencia | [Equipo · roles] |
| Anexa a | [Initiative Spec](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/desarrollo/el-initiative-spec) D[#] · [Sub-página] |
| Versión | [v1.0 · Final] |

### 1 · Resumen ejecutivo

[Máximo una página. Es lo que casi todo el equipo va a leer.]

#### 1.1 Veredicto global

> - **Verde: Build** · _[N de N] apuestas pasan. Avanzar a [siguiente fase / Delivery]._
> - **Ámbar: Pivot** · _[N de N] apuestas pasan. Ajustar [aspectos específicos] antes de Build._
> - **Rojo: No build** · _[N de N] apuestas pasan. Volver al backlog de oportunidades._
>
> Deja solo el veredicto que aplica y borra los otros dos.

#### 1.2 Resumen del estudio

[Una frase: _"Concept test moderado de [funcionalidad]. N=[#] participantes. Ejecutado entre [fecha] y [fecha]. [N] apuestas evaluadas."_]

#### 1.3 Hallazgos principales

> [Tres a cinco bullets cortos. Cada uno con su N específico.]
>
> - Los administradores (X de Y) [comportamiento] cuando [condición]. La estrategia de [X] funciona.
> - X de Y administradores expresan [preocupación/observación] sobre [aspecto]. Implicación: [...].
> - La narrativa de [X] resuena en [segmento A] pero genera fricción en [segmento B] (X de Y vs 0 de Y). Requiere segmentación.

#### 1.4 Recomendación

> [Una sola frase con la acción que el equipo debe tomar.]
>
> - Si Build: _"Avanzar a UI a detalle de [X] sin cambios estructurales al concepto. Programar [siguiente fase] para [fecha]."_
> - Si Pivot: _"Avanzar a UI a detalle con [N] rediseños puntuales: (1) [...], (2) [...], (3) [...]."_
> - Si No build: _"Descartar [X] en su forma actual. Documentar los hallazgos para informar futuros intentos. Liberar capacidad para [siguiente iniciativa]."_

### 2 · Contexto del estudio

#### 2.1 La iniciativa

[Dos párrafos máximo:
1. Qué es [iniciativa] (en una frase) y qué fricción busca resolver.
2. Por qué entró a Discovery Track (referencia al PRD y al Plan).]

#### 2.2 La pregunta de investigación

> **Pregunta principal:** [Una frase, copiada del Brief sin modificar.]  
> **Sub-preguntas:**  
> [Sobre A1]  
> [Sobre A2]  
> [Sobre A#]

#### 2.3 Las apuestas validadas

| Apuesta | Veredicto |
| --- | --- |
| A1 [Nombre] | [PASA / AMBIGUO / NO PASA] |
| A2 [Nombre] | [...] |
| A3 [Nombre] | [...] |
| ... |  |

_El detalle de cada apuesta va en la sección 4._

#### 2.4 Lo que el estudio no valida

[Di las limitaciones del estudio para que nadie extrapole de más.]

- [Diseño visual / UI a detalle (se valida en Fase 2 con prototipo de UI definitiva)]
- [Operabilidad real bajo condiciones de uso]
- [Funcionalidades de otros roles]
- [Performance, velocidad, microinteracciones]
- [Decisiones que el owner dio por hechas y no se probaron]
- [Limitaciones que aparecieron durante la ejecución]

### 3 · Validez del estudio

#### 3.1 Metodología

[Una frase: _"Concept test moderado vía Zoom, [N] participantes, [duración promedio] por sesión, ejecutado entre [fecha] y [fecha]."_
Si hubo desviaciones significativas del Plan original, mencionarlas aquí.]

#### 3.2 Participantes

| ID | Perfil | Tamaño operación | Madurez | Modalidad |
| --- | --- | --- | --- | --- |
| P1 | [Cliente · uso medio] | [Mediano (X u)] | [Mixta] | [Zoom · 70 min] |
| P2 | [...] | [...] | [...] | [...] |
| ... |  |  |  |  |

#### 3.3 Validez de los datos

Responde tres preguntas y sé específico con los límites. El lector confía más en un estudio cuyos límites conoce que en uno que parece esconder algo.

- **¿La muestra es representativa?** Comparar la composición real contra las cuotas planeadas en el Brief. Si hubo desbalances (ej. menos prospects de los planeados), declararlo.
- **¿Qué tan firme es cada hallazgo principal?** Confirmado, respaldado o direccional. Las definiciones están en [Análisis](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/evidencia/analisis), §6.7.
- **¿Los hallazgos están triangulados?** Para cada hallazgo principal, qué fuente alternativa lo confirma (Customer Success, analytics, demos previas). Si un hallazgo solo viene de las sesiones, marcarlo como _"no triangulado, confianza media"_.
- **¿Hubo factores que comprometen los datos?** Sesiones acortadas, problemas técnicos, sesgos del facilitador identificados durante el análisis.

### 4 · Hallazgos por apuesta

> **Repetir esta estructura para cada apuesta A1 a A#.** Usa el mismo orden del Brief. Si las ordenas por veredicto, sesgas la lectura.

#### 4.[#] Apuesta A[#] · [Nombre]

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

> _"[Verbatim que resume el hallazgo, anonimizado con código de participante.]"_ P[#]

##### Insight

> **Hallazgo:** [resumen del hallazgo central]. **Interpretación:** [qué significa para la decisión]. **Implicación:** [acción concreta que el equipo puede tomar].

---

[Repetir para A2, A3, ... A#]

### 5 · Hallazgos emergentes

Aparecieron durante el análisis y no corresponden a ninguna apuesta. Se reportan porque pueden servir después.

- **[Tema emergente 1]:** [N sesiones donde apareció]. [Implicación].
- **[Tema emergente 2]:** [...]

### 6 · Insights consolidados

[Los 3 a 5 insights centrales del estudio, formulados con la fórmula Hallazgo · Interpretación · Implicación. Son los que se presentan en la sesión en vivo.]

### 7 · Recomendación

#### 7.1 Veredicto global y justificación

> [Veredicto + N de apuestas que pasan + justificación corta.]
>
> Incluye:
>
> - Cuál es la recomendación.
> - Por qué, con razones además del conteo.
> - Riesgos identificados de seguir esta recomendación.
> - Riesgos identificados de no seguirla (alternativas consideradas).

#### 7.2 Cambios al concepto (si aplica)

[Si la recomendación es Pivot, listar los rediseños específicos. Si es Build sin cambios, mencionar explícitamente. Si es No build, omitir.]

| # | Cambio | Owner | Timeline |
| --- | --- | --- | --- |
| 1 | [Cambio concreto] | [Rol] | [Sprint / fecha] |
| 2 | [...] | [...] | [...] |

#### 7.3 Plan de Fase 2 (si aplica)

[Si la recomendación es Build o Pivot, declarar cuándo y cómo se ejecuta la Fase 2. Si es No build, omitir.]
- **Cuándo:** [timeframe estimado]
- **Pre-requisitos:** [UI a detalle, herramienta de test async, hallazgos procesados, etc.]
- **Tamaño:** [muestra estimada]
- **Pregunta principal:** [qué validamos en Fase 2 que no se validó aquí]

#### 7.4 La decisión

_Se llena al terminar la sesión de presentación._

- **Decisión:** [Build / Pivot / No build]
- **Firmó (PM):** [Nombre] · [AAAA-MM-DD]
- **Lo que se discutió y pesó:** [una o dos líneas, con las objeciones que quedaron]

#### 7.5 Hallazgos para futuras iniciativas

[Hallazgos que no se atienden en esta iniciativa y pueden servirle a otra.]

- [Hallazgo emergente que informa otra área del producto]
- [Patrón que sugiere segmentación futura]

### 8 · Anexos

#### 8.1 Repositorio de evidencia

- **Grabaciones:** [link a carpeta]
- **Transcripciones:** [link]
- **Plantilla de notas finalizada:** [link al Sheets con observaciones taggeadas]
- **[Plan de Investigación](plan-de-investigacion.md):** [link]
- **[Research Brief](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/plantillas/research-brief):** [link]
- **Consentimientos firmados:** [link, solo accesible para owner del estudio]

#### 8.2 Glosario de términos

Inclúyelo si alguien de fuera del equipo va a leer el reporte. Si no, borra esta sección.

[Términos comunes a definir si aplica: Apuesta · Observable · Valencia · Triangulación · N=X · Discovery Track · Initiative Spec D[#]. Las definiciones están en el [glosario](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/evidencia/glosario).]

#### 8.3 Cambios al plan original

[Si se desviaron del Plan (cambios al guion, ajustes al reclutamiento, decisiones en el camino), anótenlo aquí para poder auditar la decisión final.]

- D[#]: [cambio específico y razón]
- D[#]: [...]
