<!-- Copia de content/sistema-de-diseno.md, content/sistema-de-diseno/como-se-escribe-una-decision.md, content/sistema-de-diseno/las-cuatro-capas.md, content/sistema-de-diseno/revisar-y-corregir.md, content/sistema-de-diseno/quien-hace-que.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# Reglas de diseño que una IA puede leer

## Qué quiere decir agéntico

Hay dos niveles. El primero ya sirve por sí mismo, y un equipo se puede quedar ahí el tiempo que quiera.

| Nivel | Qué hace el agente | Qué necesita |
| --- | --- | --- |
| Listo para agentes | **Usa** el sistema. Encuentra el componente que ya existe, entiende para qué es y no inventa otro | Las decisiones escritas y un mapa de lo que hay |
| Agéntico | Además ayuda a **mantenerlo**. Compara lo construido contra las reglas, dice qué se desvió y propone el arreglo | Lo anterior y una revisión en cada cambio |

En los dos, lo que se puede contar lo cuenta un script, y las decisiones llevan el nombre de una persona.

Los dos niveles vienen de Cristian Morales Achiardi, que publicó cómo armó el suyo. Este documento se apoya en su trabajo. Qué es de él y qué agregamos aquí está en [Qué tan probado está](https://cuiki.github.io/de-cabeza-tripa-y-corazon/sistema-de-diseno/que-tan-probado-esta/).

## En qué caso estás

*Gráfico: Tres caminos que llegan al mismo lugar. Si no tienes sistema: escribe diez decisiones, escoge una librería y haz seis componentes completos. Si se quedó corto: cuenta lo que hay, decide qué se queda y cambia cada pantalla al tocarla. Si ya es robusto: mide cómo le va a un agente, escribe para qué es cada cosa y prende la revisión. Los tres llegan a un sistema que leen personas y agentes.*

Contesta con sí, a medias o no. Si no programas, pídele a Ingeniería o a un agente que lo revise contigo.

1. ¿Cada color, espacio y tamaño de letra tiene nombre, y el producto los toma de un solo lugar?
2. ¿Los componentes que más se repiten existen una sola vez?
3. ¿Diseño e Ingeniería los llaman igual?
4. ¿Está escrito cuándo usar cada uno y por qué?
5. ¿Algo avisa cuando un cambio se sale de las reglas?

| Si contestaste | Tu caso | Sigue por aquí |
| --- | --- | --- |
| No a la 1 y a la 2 | No hay sistema. Una librería instalada, sin decisiones propias, también cae aquí | [Empezar de cero](https://cuiki.github.io/de-cabeza-tripa-y-corazon/sistema-de-diseno/empezar-de-cero/) |
| No o a medias a alguna de las tres primeras | Hay uno y se quedó corto | [Ponerlo al día](https://cuiki.github.io/de-cabeza-tripa-y-corazon/sistema-de-diseno/ponerlo-al-dia/) |
| Sí a las tres primeras | Es robusto, y falta que lo lean los agentes | [Volverlo agéntico](https://cuiki.github.io/de-cabeza-tripa-y-corazon/sistema-de-diseno/volverlo-agentico/) |
| Sí a las cinco | Ya es agéntico | [Revisar y corregir](https://cuiki.github.io/de-cabeza-tripa-y-corazon/sistema-de-diseno/revisar-y-corregir/) |

Si dudas entre dos, toma la de más arriba. Lo que falte ahí le va a estorbar a la siguiente.

## Lo que vale en los tres casos

1. **La decisión va antes que el componente.** Primero se escribe qué tiene que pasar y por qué. El componente es la forma que toma en tu tecnología, y esa cambia.
2. **Una cosa lleva un solo nombre.** El mismo en diseño, en código y en las instrucciones del agente.
3. **Lo que se puede contar lo cuenta un script.** Da lo mismo cada vez que corre. El agente decide cuándo correrlo y lee el resultado.
4. **Uno manda: el código o Figma.** El otro se actualiza a partir de él. Cómo escoger está en [Las cuatro capas](https://cuiki.github.io/de-cabeza-tripa-y-corazon/sistema-de-diseno/las-cuatro-capas/#manda-el-codigo-o-manda-figma).
5. **Seguir una regla va solo. Cambiarla lleva voto.** Es la misma división de [Personas y agentes](reglas.md).
6. **Se empieza por una parte del producto.** Se mide, y con eso se decide si vale la pena la siguiente.

## Primero, el porqué completo

"El botón es redondo porque transmite calidez" da una sola razón, y esa razón es otra forma de decir redondo. Para saber si una decisión tiene de dónde agarrarse, pregunta por qué hasta llegar a algo que esté afuera del diseño:

- **La gente.** Qué le pasa, dónde está y con qué prisa.
- **La marca.** Cómo quiere tratar a esa gente.
- **La técnica.** Qué aguanta la pantalla, el teléfono o la conexión.
- **El negocio o la ley.** Qué se prometió y qué se tiene que cumplir.

*Un ejemplo inventado, en la app con la que se cobran las cuotas de un mercado:*

> **El total por cobrar va en el tamaño más grande de la pantalla.**
>
> - ¿Por qué? Porque es lo primero que busca el administrador.
> - ¿Por qué lo busca primero? Porque cobra de pie, con gente formada y el teléfono a medio brazo.

Ahí termina, porque eso ya pasa en el mercado, afuera del diseño.

Para comprobarla, cambia el último eslabón: si el administrador cobrara sentado en una oficina, ¿el total seguiría así de grande? Si la decisión también cambiaría, la cadena es de verdad.

Cuando la cadena se acaba en la primera pregunta, lo que hay es un gusto. Se vale tenerlo. Escríbelo así, "lo prefiere Memo", para que nadie lo defienda como ley.

## Las cuatro partes de una regla

*Gráfico: Un letrero con las cuatro partes de una regla. Cuándo: una pantalla con más de una acción. Qué se hace: solo una lleva el color principal. Por qué: el administrador cobra con prisa y tiene que encontrarla sin leer. Excepción: el cobro del día la repite al final, porque la lista es larga; la aprobó Memo.*

| Parte | Qué dice | En el ejemplo |
| --- | --- | --- |
| Cuándo | La situación en la que aplica | Una pantalla con más de una acción |
| Qué se hace | Lo que tiene que pasar, sin dejarlo a interpretación | Solo una lleva el color principal. Las demás van en secundario |
| Por qué | La razón, hasta algo de afuera del diseño | El administrador cobra con prisa y tiene que encontrarla sin leer |
| Excepción | Cuándo no aplica y quién lo aprobó | El cobro del día la repite al final, porque la lista es larga. La aprobó Memo |

El porqué es lo que mantiene viva la regla. Cuando cambie la marca, la tecnología o la pantalla, alguien va a tener que decidir si todavía aplica, y sin la razón solo le queda obedecerla o borrarla.

## De la frase suelta a la regla

| En la cabeza de alguien | Escrita como regla |
| --- | --- |
| "El rojo es para cosas delicadas" | El color de peligro se usa solo en acciones que no se pueden deshacer, como cancelar un puesto |
| "Que respire" | Entre dos tarjetas va siempre el mismo espacio, el que se llama `grande` |
| "Los botones, cortos" | Un botón lleva de una a tres palabras y empieza con verbo: "Registrar pago" |
| "Que se vea que falta algo" | Un campo con error dice qué pasó y cómo se arregla, debajo del campo y sin borrar lo que se escribió |

La prueba: enséñale la regla y dos pantallas a alguien que no estuvo en la junta. Si escoge la correcta sin preguntarte, la regla sirve.

## Para copiar

```markdown
## [Nombre corto de la regla]

- **Cuándo:** [la situación]
- **Qué se hace:** [lo que tiene que pasar]
- **Por qué:** [la razón, hasta algo de afuera del diseño]
- **Correcto:** [un ejemplo]
- **Incorrecto:** [un ejemplo]
- **Excepción:** [cuál y quién la aprobó, o "ninguna"]
- **Cómo se revisa:** [con un script / con un agente / a ojo]
- **De dónde salió:** [estudio, prueba o criterio de alguien]
- **Votó:** [nombre] · [fecha]
```

## Qué hace un script, qué hace un agente y qué hace una persona

| | Le toca | Por ejemplo |
| --- | --- | --- |
| Un script | Lo que tiene una sola respuesta correcta | Contar usos, encontrar colores escritos a mano, generar el mapa, ver si a una ficha le falta un campo |
| Un agente | Lo que pide leer y juzgar | Decidir cuándo correr el script, notar que dos componentes hacen lo mismo, proponer el arreglo |
| Una persona | Lo que alguien tiene que responder | Escoger la regla, aprobar una excepción, retirar un componente |

Morales reporta que con el mapa hecho por un script los resultados del agente casi no cambiaron de una corrida a otra. Si cada vez te contesta distinto, revisa si le estás pidiendo que cuente.

## Revisar y corregir

Un sistema de diseño se desvía en cada cambio pequeño: un color a mano, un botón casi igual, una excepción que nadie anotó. Aquí está cómo se ve a tiempo, quién lo corrige y qué hacer cuando la que está mal es la regla.

### Las dos preguntas

- **¿Existe?** El valor o el componente está en el sistema. Un color escrito a mano no pasa. La contesta un script.
- **¿Significa lo correcto?** Está usado para lo que es. Un gris pensado para notas al pie, puesto en el texto principal, existe y aun así está mal. La contesta un agente con las reglas enfrente.

Empieza por la primera, que es más barata. Con ella, el auditor de Morales encontró 43 problemas. Cuando le agregó la segunda, en los mismos archivos encontró 64.

### Qué tan grave es

Sin niveles, veinte avisos chicos tapan al que importa. Con cuatro alcanza:

| Nivel | Qué es | Qué pasa |
| --- | --- | --- |
| Detiene | Deja a alguien sin poder usarlo, o rompe una regla que el equipo marcó como obligatoria | El cambio no entra |
| Error | Un valor a mano, un componente repetido, una palabra retirada | Se corrige antes de entrar, o se aprueba como excepción |
| Aviso | Existe, y parece usado para otra cosa | Lo ve una persona |
| Nota | Se puede mejorar | Va a la deuda de diseño |

La revisión dice también qué **no** alcanzó a revisar. Sin ese dato, "sin problemas" puede querer decir que no miró.

### El ciclo

*Gráfico: Un ciclo de cinco pasos. Revisar, lo hace un script con un agente. Reportar y proponer, un agente. Aprobar, una persona. Corregir, un agente o quien programa. De ahí se vuelve a revisar.*

| Paso | Qué pasa | Quién |
| --- | --- | --- |
| Revisar | Se compara el cambio contra las reglas | Un script, y un agente para lo que pide juicio |
| Reportar | Sale una lista por gravedad: qué, dónde y qué regla rompe | Un agente |
| Proponer | Cada problema lleva su arreglo exacto y su porqué | Un agente |
| Aprobar | Se acepta el arreglo, o se aprueba la excepción | Una persona. Lo chico y con regla escrita va solo |
| Corregir | Se aplica y se vuelve a revisar | Un agente o quien programa |

#### Qué va solo y qué lleva voto

Son las mismas [tres preguntas](reglas.md) de siempre. En el sistema de diseño casi siempre quedan así:

| Solo | Con voto |
| --- | --- |
| Cambiar un valor a mano por su igual con nombre | Cambiar, agregar o quitar una regla |
| Actualizar el mapa y los campos que salen del código | Crear un componente o retirarlo |
| Corregir un texto contra la guía | Aprobar una excepción |
| Marcar lo que se desvió | Cualquier arreglo que el usuario vaya a notar |

### Cuando la regla es la que está mal

A veces todo cumple y se ve mal. Una revisión comprueba que se siguieron las reglas. Que la regla sea buena lo tiene que notar alguien.

1. Alguien ve algo raro en una pantalla.
2. Corre la revisión para saber si se siguieron las reglas.
3. Si no se siguieron, se corrige la pantalla.
4. Si se siguieron, el error está en la regla, y le toca a PD.
5. PD la corrige en su origen y el arreglo llega a todo el producto.

En un caso que cuenta Morales, una desarrolladora notó que un aviso no se leía bien. El componente cumplía con todo. El problema era la escala de amarillos, que él había armado mal: la rehízo y publicó el cambio en cerca de una hora. Si ella hubiera puesto otro color a mano, ese aviso se habría visto bien y todos los demás seguirían mal.

Para que funcione, quien ve algo raro tiene que saber a quién decirle, y que nadie se va a molestar.

### Las excepciones

Enseñan dónde está incompleta una regla. Si la misma ya lleva tres, hay que reescribirla.

Cada excepción lleva qué regla no sigue, por qué, quién la aprobó y cuándo se vuelve a ver. En la semana de cierre se leen juntas: unas se vuelven parte de la regla y otras se quitan.

### Cada cuándo

| Cuándo | Qué se hace |
| --- | --- |
| En cada cambio | La revisión corre sola |
| Cada semana | PD audita una [muestra](auditar-a-un-agente.md) de lo que los agentes hicieron solos. Lo que corrige por segunda vez se vuelve regla |
| En la semana de cierre | La [Revisión de Deuda de Diseño](https://cuiki.github.io/de-cabeza-tripa-y-corazon/guias/revision-de-deuda-de-diseno/) ve las excepciones, lo retirado que sigue en uso y lo que apareció más de una vez |
| Cada trimestre | Se le hacen al agente las [diez preguntas](https://cuiki.github.io/de-cabeza-tripa-y-corazon/sistema-de-diseno/volverlo-agentico/#paso-1-mide-como-le-va-hoy-a-un-agente) otra vez, y se quitan las reglas que ya no hacen falta |

### Cómo sabes que sirve

- Baja el número de desviaciones por ciclo.
- Se corrige menos veces lo mismo.
- Ingeniería avanza sin preguntar por consistencia visual.
- El sistema cubre más pantallas.

Cómo se mide cada una está en las [métricas de Diseño](https://cuiki.github.io/de-cabeza-tripa-y-corazon/disciplinas/diseno-de-producto/metricas/).

## El reparto por tema

Cada tema lleva un solo voto, como en todo el [sistema](reglas.md).

| Tema | Vota | Consulta antes a | Un agente ayuda a |
| --- | --- | --- | --- |
| Qué decisiones se vuelven regla, y las excepciones | PD | EM | Juntar lo que se corrigió más de una vez |
| Colores, letra, espacios y sus nombres | PD | EM | Revisar contraste y encontrar los que sobran |
| Si hace falta un componente nuevo | PD | EM | Buscar si ya existe algo que lo resuelva |
| Librería base, dónde está el código y si manda el código o Figma | EM | PD | Comparar opciones |
| Cómo se construye y se prueba un componente | EM | PD | Prepararlo con la plantilla |
| Qué detiene un cambio y qué solo avisa | EM | PD | Contar cuántos avisos fueron ciertos |
| Cuánto tiempo se le da y cuándo | PM | PD y EM | Juntar los datos del costo |
