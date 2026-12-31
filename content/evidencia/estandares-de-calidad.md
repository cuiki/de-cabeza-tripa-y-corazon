# Estándares de calidad

*Sección de [Motor de Evidencia](#/evidencia)*

## Estándares de planeación

Antes de ejecutar el Plan, revisa:

- **Decisión nombrada.** ¿La pregunta de investigación nombra una decisión específica que el estudio desbloquea? (*"Para entender mejor a los usuarios"* no califica.)
- **Apuestas explícitas.** ¿Cada apuesta tiene observable + umbral de decisión definidos antes de ver datos?
- **Método justificado.** ¿La metodología explica por qué se eligió ese método y por qué se descartaron las alternativas?
- **Reclutamiento balanceado.** ¿Las cuotas reservan ≥30% del cupo a perfiles de uso medio o bajo?
- **Riesgos documentados.** ¿Los principales riesgos del estudio están listados con mitigación concreta?
- **Visto bueno real.** ¿Hay aprobación escrita de los involucrados antes del primer participante?

## Estándares de ejecución

En cada sesión, revisa:

- **Revisión previa completa.** ¿Los 6 ítems de la [lista de revisión](#/evidencia/ejecucion:revision-previa) están marcados antes de cada sesión?
- **Dos personas mínimo en moderada.** ¿Hay facilitador + observador silente? El observador no interviene.
- **Consentimiento documentado.** ¿El participante firmó el consentimiento antes de que empezara la grabación?
- **Sesión dentro del rango de tiempo.** ¿La sesión duró ≤60 min? Si excedió, ¿se documentó por qué?
- **Notas etiquetadas el mismo día.** ¿El etiquetado de las observaciones se completó el mismo día de la sesión, sin acumularlo para el final?

## Estándares de análisis

Antes de declarar hallazgos, revisa:

- **Análisis a ciegas ejecutado.** Si el facilitador también diseñó la solución, ¿se hizo [análisis a ciegas](#/guias/analisis-ciegas) con observador o tercero?
- **Regla del N≥3 respetada.** ¿Todos los hallazgos reportados aparecen en ≥3 fuentes independientes? Las observaciones aisladas se reportan como tal.
- **Triangulación documentada.** ¿Cada hallazgo principal tiene al menos una fuente alternativa que lo confirme (Customer Success, analítica, demos previas)?
- **Regla del salto respetada.** ¿Cada aprendizaje se puede reconstruir hacia abajo hasta el dato crudo? Si no se puede, es una opinión.
- **Hallazgos contradictorios incluidos.** ¿El análisis incluye hallazgos que contradicen las hipótesis iniciales, o solo los que las confirman?
- **Fuentes de verdad.** ¿Cada fuente es una persona, un registro o una medición? Lo que genera una IA [no cuenta](#/evidencia/fundamentos:lo-que-genera-una-ia-no-es-evidencia).
- **Muestra abierta.** Si un agente hizo el análisis, ¿alguien siguió tres hallazgos al azar hasta la cita original?

## Estándares de comunicación

Antes de publicar el reporte y presentarlo:

- **Veredicto explícito.** ¿Cada apuesta tiene su veredicto (PASA / AMBIGUO / NO PASA) y el estudio tiene un veredicto global (Verde / Ámbar / Rojo)?
- **Validez documentada.** ¿El reporte dice las limitaciones del estudio (sesgos, muestra, factores que comprometen los datos)?
- **Qué tan confiable es.** ¿Cada hallazgo principal dice si está confirmado, respaldado [o es direccional](#/evidencia/analisis:que-tan-confiable-es-lo-que-sabemos)?
- **Aprendizajes con la fórmula completa.** ¿Cada aprendizaje tiene Hallazgo · Interpretación · Implicación? Si le falta una, todavía no es un aprendizaje.
- **Revisión cruzada.** Si el facilitador también diseñó la solución, ¿un par revisó el reporte antes de la presentación?
- **Presentación en vivo agendada.** ¿Hay sesión de 30 min programada con el equipo? Slack no cuenta.
- **Repositorio de evidencia accesible.** ¿Las grabaciones, transcripciones, plantillas de notas y datos crudos están en una carpeta compartida con el equipo?

## Auditoría retrospectiva

Con estas listas se puede auditar cualquier estudio ya cerrado. Si no cumplió más del 30% de los puntos, se marca como **estudio en falsificación parcial**: sus hallazgos siguen sirviendo, con menos confianza.

La auditoría se hace cuando:

- Un Reporte de Impacto contradice lo que predijo el estudio. ¿Por qué falló?
- Otro estudio sobre el mismo tema da resultados distintos. ¿A cuál le creemos?
- Alguien nuevo en el equipo quiere usar hallazgos viejos. ¿Son confiables?

Si una urgencia no deja cumplir todos los estándares, aplica el [Protocolo de Urgencias](#/desarrollo/protocolo-de-urgencias) del [Marco de Desarrollo](#/desarrollo). El Post Mortem es obligatorio.

## Tamaños de muestra

| Método | Mínimo | Recomendado | Saturación |
| --- | --- | --- | --- |
| Entrevistas en profundidad | 5 | 6 a 8 | 8 a 12 |
| Prueba de concepto moderada | 5 | 6 a 8 | 8 a 10 |
| Prueba de usabilidad moderada | 5 | 6 a 8 | 8 a 10 |
| Prueba de usabilidad asíncrona | 15 | 20 a 25 | 30+ |
| Prueba de preferencia asíncrona | 15 | 20 a 30 | 50+ |
| Encuesta cuantitativa | 50 | 100 a 200 | 300+ |
| Clasificación de tarjetas / prueba de árbol | 8 | 15 a 25 | 30+ |

Con menos del mínimo, el estudio no se hace. El recomendado es el rango con mejor costo-beneficio. En la saturación, sumar participantes ya no da hallazgos nuevos; sirve saberlo para no reclutar de más.

## Mezcla de fuentes

Mezcla sugerida por tipo de iniciativa:

| Tipo de iniciativa | Clientes | Prospectos | Ex-clientes |
| --- | --- | --- | --- |
| Mejora de función existente | 80 a 100% | 0 a 20% | 0% |
| Función nueva en producto existente | 60 a 70% | 30 a 40% | 0% |
| Línea de producto nueva | 40 a 50% | 50 a 60% | 0 a 10% |
| Estudio de abandono | 20 a 30% | 0% | 70 a 80% |

## Incentivos

El incentivo reconoce que el participante está dando su tiempo y su atención. Defínelo antes de reclutar.

- **Sesión moderada de 60 min:** MXN 600 a 1,000 (tarjeta de regalo Amazon o transferencia).
- **Sesión moderada de 30 a 45 min:** MXN 400 a 600.
- **Prueba asíncrona (15 a 20 min):** MXN 150 a 300.
- **Encuesta corta (5 a 10 min):** MXN 50 a 100 o sorteo de un premio mayor.
- **Acceso anticipado / créditos en plataforma:** opción para clientes existentes que valoran el producto. Diles cuánto vale en dinero.

## Lista de revisión contra sesgos

Antes de cada estudio, verificar:

- [ ] ¿El reclutamiento mezcla niveles de uso? (No solo usuarios expertos.)
- [ ] ¿Las preguntas son neutras? (Evitar "¿No te parece útil…?" y similares.)
- [ ] ¿El facilitador conoce su sesgo de confirmación? (Quien diseña la solución no debe facilitar la prueba sin un observador externo.)
- [ ] ¿Hay un observador adicional tomando notas independientes?
- [ ] ¿La interpretación se hace con al menos dos personas? (Análisis a ciegas en paralelo, luego comparación.)
- [ ] ¿Los hallazgos se cruzaron con al menos una fuente alternativa antes de reportarse?
- [ ] ¿Alguna "fuente" es la respuesta de una IA? Si la hay, se quita del conteo.
