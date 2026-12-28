# Sistema de diseño

Son las decisiones de diseño de un producto, escritas para que las pueda seguir quien diseña, quien programa y los agentes que trabajan con ellos. De ahí salen los componentes, el archivo de Figma y la documentación.

Está en la [base compartida](#/base-compartida) porque lo usan todas las disciplinas y lo cuidan al menos dos. Diseño escribe las decisiones, Ingeniería las vuelve código y Producto les da lugar en el plan.

## Para qué sirve

Un agente construye con lo que encuentra. Si las decisiones no están escritas, copia la primera pantalla que ve, con todo y sus errores, y lo hace rápido.

Cuando están escritas, las sigue desde la primera versión. Y si algo sale mal, se corrige en un solo lugar y el arreglo llega a todo el producto.

## Qué quiere decir agéntico

Hay dos niveles. El primero ya sirve por sí mismo, y un equipo se puede quedar ahí el tiempo que quiera.

| Nivel | Qué hace el agente | Qué necesita |
| --- | --- | --- |
| Listo para agentes | **Usa** el sistema. Encuentra el componente que ya existe, entiende para qué es y no inventa otro | Las decisiones escritas y un mapa de lo que hay |
| Agéntico | Además ayuda a **mantenerlo**. Compara lo construido contra las reglas, dice qué se desvió y propone el arreglo | Lo anterior y una revisión en cada cambio |

En los dos, lo que se puede contar lo cuenta un script, y las decisiones llevan el nombre de una persona.

Los dos niveles vienen de Cristian Morales Achiardi, que publicó cómo armó el suyo. Este documento se apoya en su trabajo. Qué es de él y qué agregamos aquí está en [Qué tan probado está](#/sistema-de-diseno/que-tan-probado-esta).

## En qué caso estás

![Tres caminos que llegan al mismo lugar. Si no tienes sistema: escribe diez decisiones, escoge una librería y haz seis componentes completos. Si se quedó corto: cuenta lo que hay, decide qué se queda y cambia cada pantalla al tocarla. Si ya es robusto: mide cómo le va a un agente, escribe para qué es cada cosa y prende la revisión. Los tres llegan a un sistema que leen personas y agentes.](assets/graficos/tres-rutas.svg)

Contesta con sí, a medias o no. Si no programas, pídele a Ingeniería o a un agente que lo revise contigo.

1. ¿Cada color, espacio y tamaño de letra tiene nombre, y el producto los toma de un solo lugar?
2. ¿Los componentes que más se repiten existen una sola vez?
3. ¿Diseño e Ingeniería los llaman igual?
4. ¿Está escrito cuándo usar cada uno y por qué?
5. ¿Algo avisa cuando un cambio se sale de las reglas?

| Si contestaste | Tu caso | Sigue por aquí |
| --- | --- | --- |
| No a la 1 y a la 2 | No hay sistema. Una librería instalada, sin decisiones propias, también cae aquí | [Empezar de cero](#/sistema-de-diseno/empezar-de-cero) |
| No o a medias a alguna de las tres primeras | Hay uno y se quedó corto | [Ponerlo al día](#/sistema-de-diseno/ponerlo-al-dia) |
| Sí a las tres primeras | Es robusto, y falta que lo lean los agentes | [Volverlo agéntico](#/sistema-de-diseno/volverlo-agentico) |
| Sí a las cinco | Ya es agéntico | [Revisar y corregir](#/sistema-de-diseno/revisar-y-corregir) |

Si dudas entre dos, toma la de más arriba. Lo que falte ahí le va a estorbar a la siguiente.

## Lo que vale en los tres casos

1. **La decisión va antes que el componente.** Primero se escribe qué tiene que pasar y por qué. El componente es la forma que toma en tu tecnología, y esa cambia.
2. **Una cosa lleva un solo nombre.** El mismo en diseño, en código y en las instrucciones del agente.
3. **Lo que se puede contar lo cuenta un script.** Da lo mismo cada vez que corre. El agente decide cuándo correrlo y lee el resultado.
4. **Uno manda: el código o Figma.** El otro se actualiza a partir de él. Cómo escoger está en [Las cuatro capas](#/sistema-de-diseno/las-cuatro-capas:manda-el-codigo-o-manda-figma).
5. **Seguir una regla va solo. Cambiarla lleva voto.** Es la misma división de [Personas y agentes](#/personas-y-agentes).
6. **Se empieza por una parte del producto.** Se mide, y con eso se decide si vale la pena la siguiente.

## Cuánto te toca según tu tamaño

| | En solitario | Un equipo | Varios equipos |
| --- | --- | --- | --- |
| Quién decide las reglas | Tú, con el sombrero de diseño | PD, y EM en lo técnico | Una persona que responde por el sistema, con alguien de cada equipo |
| Dónde está | En la carpeta de tu proyecto | En el repositorio, junto a los componentes | En un paquete con versiones que todos instalan |
| Con qué alcanza | Diez decisiones y los valores con nombre | Las cuatro capas, en lo que más se usa | Las cuatro capas y la revisión en cada cambio |

## Cómo se conecta con lo demás

**Con [Evidencia](#/evidencia).** Una regla de diseño es una hipótesis sobre lo que le funciona a la gente. Anota de dónde salió: un estudio, una prueba o el criterio de alguien. Cuando la evidencia cambia, la regla también.

**Con [Desarrollo](#/desarrollo).** Construirlo o ponerlo al día es una iniciativa, y compite por capacidad como cualquier otra: pasa por el [Mapeo de Oportunidades](#/plantillas/opportunity-solution-tree), tiene su [Especificación de Iniciativa](#/plantillas/initiative-spec) y cierra con su [Reporte de Impacto](#/plantillas/impact-report). El cuidado de todos los días va en las semanas de cierre, junto a la [Revisión de Deuda de Diseño](#/guias/design-debt-review).

**Con [Disciplinas](#/disciplinas).** Cada oficio tiene su papel. El reparto está en [Quién hace qué](#/sistema-de-diseno/quien-hace-que), y lo propio de Diseño, en [su manual](#/disciplinas/diseno/papel-en-el-sistema-de-diseno).

## Contenido

Lo que aplica siempre:

- [Cómo se escribe una decisión](#/sistema-de-diseno/como-se-escribe-una-decision)
- [Las cuatro capas](#/sistema-de-diseno/las-cuatro-capas)
- [Revisar y corregir](#/sistema-de-diseno/revisar-y-corregir)
- [Quién hace qué](#/sistema-de-diseno/quien-hace-que)
- [Qué tan probado está y de dónde sale](#/sistema-de-diseno/que-tan-probado-esta)

Lo que depende de tu caso:

- [Si no tienes: empezar de cero](#/sistema-de-diseno/empezar-de-cero)
- [Si se quedó corto: ponerlo al día](#/sistema-de-diseno/ponerlo-al-dia)
- [Si ya es robusto: volverlo agéntico](#/sistema-de-diseno/volverlo-agentico)
