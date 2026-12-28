# Glosario

*Sección de [Motor de Evidencia](#/evidencia)*

## Términos del Cuaderno de Adrián Solca

- **Planeación · Ejecución · Comunicación:** Las tres etapas universales de cualquier proceso de investigación. Planeación reduce variables fuera de control; Ejecución prioriza extracción de información; Comunicación cierra el loop al servicio del equipo.
- **Las cuatro preguntas de planeación:** ¿Qué queremos saber? ¿De quién? ¿Cómo lo extraemos? ¿Para qué va a servir saberlo? Si la respuesta a la cuarta no nombra una decisión específica, el plan no está listo.
- **Datos · Hallazgos · Insights:** La pirámide de análisis. Datos son crudos. Hallazgos son patrones que se repiten en N≥3 fuentes independientes. Insights son la interpretación, con la fórmula Hallazgo · Interpretación · Implicación. Cada insight se tiene que poder reconstruir hacia abajo hasta el dato crudo (regla del salto).
- **Generativo (método):** Produce información nueva sobre el espacio del problema. Pregunta *qué problema vale la pena resolver*. Métodos: entrevistas, etnografía, análisis de tickets. Se reserva para apuestas grandes con alta incertidumbre.
- **Evaluativo (método):** Confirma o rechaza información existente sobre una solución. Pregunta *si esta solución resuelve el problema*. Métodos: prueba de concepto, usabilidad, A/B test, encuesta. Carga con la mayor parte del trabajo en un producto que evoluciona todo el tiempo.
- **Descriptivo vs Analítico:** Eje que se cruza con Generativo/Evaluativo. Descriptivo = cualitativo, no representativo. Analítico = cuantitativo, representativo con muestra suficiente.
- **Justo la investigación necesaria:** Principio adaptado de Erika Hall: suficiente información para decidir, sin falso sentido de seguridad ni falsa expectativa de certidumbre.
- **Metodología vs Método:** Metodología = el razonamiento de cada estudio, flexible y único. Método = la receta rígida que se ejecuta. Una metodología combina varios métodos.

## Términos del Marco de Desarrollo

- **Discovery Track / Delivery Track:** Los dos carriles del Dual-Track Agile. Discovery valida qué construir; aquí vive el research. Delivery construye bien. La asignación se decide en el Opportunity Mapping según nivel de incertidumbre.
- **Initiative Spec:** Documento que acompaña cada iniciativa por las 5Ds. Sub-páginas: D1 (PRD), D2 (Design Spec + RFC), D3 (ADR), D4 (Release Checklist), D5 (Impact Report).
- **Initiative Spec D2:** Sub-página D2. Contiene Design Spec (PD) y RFC (EM). Donde se anexa el Reporte de Hallazgos del concept test antes del Kick-off (gate D2→D3).
- **Hipótesis de valor:** El *"Si [hacemos X] entonces [pasará Y] resultando en [impacto Z]"* que define la apuesta de la iniciativa. Viene del Initiative Spec, y el Plan la descompone en apuestas que se puedan probar.
- **AHA Moment:** El momento en que un usuario percibe por primera vez el valor central del producto. Se relaciona con mayor retención a 90 días.
- **Embudo de validación:** Secuencia de pruebas donde cada etapa solo se ejecuta si la anterior pasa el umbral. Evita trabajo de más.
- **Dual-track agile:** Modelo donde Discovery y Delivery corren en paralelo. Base conceptual: Marty Cagan.

## Términos propios del Motor de Evidencia

- **Apuesta de diseño:** Decisión de diseño que asume algo no validado. Se escribe antes del test, con su observable y su umbral de decisión.
- **Observable:** Lo que el investigador define de antemano que tiene que ver para validar o invalidar una apuesta. Sin observables, la sesión es turismo.
- **Umbral de decisión:** Criterio que distingue PASA de NO PASA, definido antes de ver datos. Específico y verificable.
- **Datos:** Información cruda, sin procesar: citas, observaciones literales, métricas en bruto. Todavía no son información.
- **Hallazgos:** Patrones que aparecen en los datos y se categorizan. Se construyen con N≥3 fuentes independientes. Con N=1 solo hay una anécdota.
- **Insight:** Interpretación de un hallazgo en el contexto del problema, con la fórmula Hallazgo · Interpretación · Implicación. Hacen falta las tres partes.
- **Evidencia:** Hallazgo triangulado: respaldado por ≥2 fuentes independientes. Sin triangulación, sigue siendo hipótesis.
- **Firmeza de un dato:** Qué tanto se puede confiar en él: confirmado, respaldado, direccional, supuesto o simulado. Está en [Análisis](#/evidencia/analisis:que-tan-firme-es-lo-que-sabemos).
- **Usuario sintético:** Una IA que contesta como si fuera tu usuario. Sirve para ensayar y [no cuenta como fuente](#/evidencia/fundamentos:lo-que-genera-una-ia-no-es-evidencia).
- **Triangulación:** Confirmar un hallazgo con ≥2 fuentes independientes (dos métodos cualitativos, cuali + cuanti, o primario + secundario). En la consolidación le toca a Data & Analytics.
- **Valencia:** Etiqueta de codificación: Positivo · Negativo · Neutro · Friction · Ambiguo. Junto con la apuesta, define el código completo de cada observación.
- **Veredicto:** Clasificación por apuesta (PASA / AMBIGUO / NO PASA) y global (Verde / Ámbar / Rojo). Umbrales definidos antes de ver datos. El veredicto recomienda; la decisión se discute con el equipo y la firma PM.
- **Regla del salto:** Cada insight se tiene que poder reconstruir hacia abajo hasta los datos crudos. Brincarse un nivel es el error más común y el más caro.
- **Regla del N≥3:** Un patrón se considera hallazgo solo cuando aparece en ≥3 fuentes independientes. N=1 o N=2 se reportan como observaciones aisladas.
- **Análisis a ciegas:** Codificación independiente entre facilitador y observador sin ver el tagging del otro. Coincidencias = código confiable. Diferencias = observación ambigua. Es la mejor defensa contra el sesgo de confirmación.
- **Observador silente:** Rol obligatorio en sesiones moderadas además del facilitador. Toma notas, no interviene. Facilitar y tomar notas a la vez pierde ~30% de la sesión.
- **Pre-flight check:** Verificación obligatoria antes de cada sesión: prototipo, grabación, guion, notas, consentimiento, backups.
- **Mezcla cliente / prospect:** Balance de reclutamiento. Default: 60 a 70% clientes / 30 a 40% prospects, ajustable según objetivo.
- **Demasiados power users:** Anti-patrón donde solo participan usuarios muy activos. Mitigación: reservar ≥30% del cupo a perfiles de uso medio o bajo.
- **Saturación:** Punto donde añadir más participantes ya no produce hallazgos nuevos. En cualitativo moderado, entre el sexto y el octavo participante.
- **Mental model:** La forma en que el usuario entiende el funcionamiento de algo, que puede o no coincidir con el modelo del sistema. Cuando difieren, hay fricción.
- **Deseabilidad:** Percepción del usuario de que la solución le aporta valor antes de poder usarla. La mide el concept test. Distinta de usabilidad y viabilidad técnica.
- **Audit trail:** Registro inmutable de cambios con timestamp y autor. Da "valor probatorio": protege al usuario responsable frente a terceros.
