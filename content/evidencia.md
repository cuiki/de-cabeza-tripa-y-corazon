# Motor de Evidencia

El Motor de Evidencia responde una sola pregunta: ¿por qué los usuarios hacen lo que hacen?

Todo equipo de producto ya trabaja con alguna idea de sus usuarios. Aquí se pone por escrito para poder discutirla, mejorarla y darle responsables. Le sirve a Producto, Diseño, Data & Analytics (Growth), Ingeniería, Customer Success y Liderazgo, y aplica a cualquier iniciativa, sobre todo a las que entran al Discovery Track.

## Qué es

Existe para que el equipo construya sobre lo que sabe. Muchos productos con buen diseño y buen código fracasan porque construyeron lo incorrecto, casi siempre por malos insumos en el momento equivocado. Con IA, construir lo incorrecto también es más rápido. Por eso importa más saber antes qué vale la pena. El research le da al equipo evidencia para decidir, y la opinión más fuerte de la sala pierde peso.

Pide dos posturas:

- **Objetividad.** Tú no eres el usuario. Lo que crees saber de él es una hipótesis hasta que la evidencia la confirme.
- **Humildad.** Una hipótesis es una idea escrita de forma que se pueda probar, y se vale que esté equivocada.

Las tres piezas del sistema se reparten el trabajo como los cortes de un buen taco:

- **Motor de Evidencia:** cómo sabemos qué construir, con objetividad.
- **[Marco de Desarrollo](#/desarrollo):** cómo construimos, con disciplina y constancia.
- **[Playbook de Diseño de Producto](#/disciplinas/diseno):** cómo lo construimos con oficio y cuidado por el usuario.

## Qué es la Investigación de Producto

Investigar es estudiar información de forma sistemática para establecer hechos y sacar conclusiones. En producto, esa práctica junta dos investigaciones:

> **Investigación de Producto = Investigación de Usuarios + Investigación de Mercado**

Las dos miran el mismo problema desde alturas distintas:

![Dos paneles que se suman. Usuarios, de cerca: la persona y por qué actúa así. Mercado, de lejos: la industria, quién es quién y qué oportunidades hay. Juntos forman la Investigación de Producto.](assets/graficos/usuarios-y-mercado.svg)

| | Investigación de Usuarios | Investigación de Mercado |
| --- | --- | --- |
| Vista | Micro. La persona y su comportamiento. | Macro. La industria y la competencia. |
| Pregunta | ¿Cómo usa esta persona el producto? ¿Por qué actúa así? | ¿Cómo están las aguas? ¿Quién es quién? ¿Qué oportunidades y amenazas hay? |
| Foco | El usuario, sus necesidades, su contexto, su modelo mental. | Segmentos, tendencias, marcas, competencia, posicionamiento. |
| Métodos típicos | Entrevistas, concept tests, pruebas de usabilidad, etnografía, análisis de tickets. | Análisis competitivo, benchmarks de industria, segmentación, posicionamiento, pricing research. |
| Modalidad típica | Hoy, casi siempre remota: videollamada, herramientas de test async, formularios. | Mezcla de research secundario (reportes, analytics públicos) y primario (entrevistas a buyers, no a users). |

*Referencia: Dr. Nick Fine, [sobre las diferencias entre User Research y UX](https://www.linkedin.com/posts/drnickfine_the-differences-between-user-research-ux-activity-7290193863326011392-grzd).*

Se necesitan las dos. Sin la de usuarios, el producto se construye en el aire. Sin la de mercado, se construye en una burbuja.

## Qué documenta hoy el Motor de Evidencia

Por ahora, solo Investigación de Usuarios. Por eso, cuando aquí dice «research» a secas, se refiere a usuarios. Si habla de mercado, lo dice.

Dejamos la de mercado para después a propósito. Suele estar repartida entre el PM (estrategia y posicionamiento) y Data & Analytics (Growth) (analítica de funnel y retención). En un modelo Product-Led Growth, Data & Analytics (Growth) define y documenta esa estrategia. Cuando se escriba, tendrá su propia sección con su propio playbook.

| Capa | Estado | Quién la lleva |
| --- | --- | --- |
| Investigación de Usuarios | Documentada aquí | Product Design, como facilitador del motor |
| Investigación de Mercado | Pendiente | Data & Analytics (Growth) |
| Conexión entre las dos (triangulación cualitativa, cuantitativa y de mercado) | Pendiente | Por definir |

## Cómo opera

El motor procesa información en tres niveles:

1. **Datos crudos:** citas, observaciones, tickets, métricas. Todavía no son información.
2. **Hallazgos:** patrones que se repiten en N≥3 fuentes independientes.
3. **Insights:** interpretación que permite decidir Build / Pivot / No build.

La regla que más se cuida es la del salto: cada insight se tiene que poder reconstruir hacia abajo, hasta los datos crudos que lo sostienen. Brincarse un nivel es el error más común y el más caro.

## Cómo se documenta

Este playbook rige toda la práctica. Además, cada iniciativa lleva cuatro documentos:

- **[Plan de Investigación](#/plantillas/plan-de-investigacion)**, el documento padre
- **[Research Brief](#/plantillas/research-brief)**, el anexo de cada sesión
- **[Estrategia de Análisis](#/plantillas/estrategia-de-analisis)**, cómo se procesa el dato
- **[Reporte de Hallazgos](#/plantillas/reporte-de-hallazgos)**, cómo se comunica el veredicto

> **Regla de oro:** ningún test sin Brief firmado, ningún reporte sin Estrategia, ningún hallazgo al Initiative Spec sin presentación al equipo.

## Quién participa

Cada equipo pone una habilidad:

- **Customer Success:** escucha estructurada y categorización con dimensiones etnográficas.
- **Data & Analytics:** triangulación cualitativa y cuantitativa.
- **Ingeniería:** evaluación temprana de viabilidad técnica.
- **PM:** defensa del rigor de la evidencia cuando hay presión.
- **Product Design:** síntesis sin sesgo de confirmación.

Product Design facilita el motor y es dueño del proceso de investigación. Las demás áreas aportan evidencia, y el facilitador la organiza y la convierte en insights.

## Qué hace un agente aquí

Un agente puede leer todos los tickets del trimestre en lo que tú abres el primero. Eso cambia cuánta evidencia alcanzas a revisar. Lo que cuenta como evidencia sigue igual.

| Etapa | El agente ayuda a | Le toca a una persona |
| --- | --- | --- |
| Planear | Escribir el borrador del Plan, buscar qué estudio ya contestó algo parecido, señalar una apuesta sin umbral | Escoger la decisión que se quiere tomar y firmar el Plan |
| Ejecutar | Agendar, transcribir, tomar notas con permiso del participante | Hablar con la gente y observar |
| Analizar | Ordenar, etiquetar, contar, buscar lo que contradice la hipótesis | Interpretar, y revisar que cada conclusión llegue a su dato |
| Comunicar | Armar el borrador del Reporte | Presentarlo, discutirlo y decidir |

Una regla no tiene excepciones: **lo que genera una IA no cuenta como fuente.** Está explicada en [Fundamentos](#/evidencia/fundamentos:lo-que-genera-una-ia-no-es-evidencia).

## Contenido

El Motor de Evidencia tiene catorce secciones, cada una en su página:

- [Fundamentos](#/evidencia/fundamentos)
- [Tipos de research](#/evidencia/tipos-de-research)
- [Anatomía del Plan de Investigación](#/evidencia/anatomia-del-plan-de-investigacion)
- [Métodos disponibles](#/evidencia/metodos-disponibles)
- [Ejecución](#/evidencia/ejecucion)
- [Análisis](#/evidencia/analisis)
- [Comunicación](#/evidencia/comunicacion)
- [Estándares de calidad](#/evidencia/estandares-de-calidad)
- [Anti-patrones y red flags](#/evidencia/anti-patrones-y-red-flags)
- [Stack de herramientas](#/evidencia/stack-de-herramientas)
- [Conexión con el Marco de Desarrollo](#/evidencia/conexion-con-el-marco-de-desarrollo)
- [Plantillas](#/evidencia/plantillas)
- [Recursos y referencias](#/evidencia/recursos-y-referencias)
- [Glosario](#/evidencia/glosario)
