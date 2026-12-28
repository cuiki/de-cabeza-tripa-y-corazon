# Revisar y corregir

Un sistema de diseño se desvía en cada cambio pequeño: un color a mano, un botón casi igual, una excepción que nadie anotó. Aquí está cómo se ve a tiempo, quién lo corrige y qué hacer cuando la que está mal es la regla.

## Las dos preguntas

- **¿Existe?** El valor o el componente está en el sistema. Un color escrito a mano no pasa. La contesta un script.
- **¿Significa lo correcto?** Está usado para lo que es. Un gris pensado para notas al pie, puesto en el texto principal, existe y aun así está mal. La contesta un agente con las reglas enfrente.

Empieza por la primera, que es más barata. Con ella, el auditor de Morales encontró 43 problemas. Cuando le agregó la segunda, en los mismos archivos encontró 64.

## Qué tan grave es

Sin niveles, veinte avisos chicos tapan al que importa. Con cuatro alcanza:

| Nivel | Qué es | Qué pasa |
| --- | --- | --- |
| Detiene | Deja a alguien sin poder usarlo, o rompe una regla que el equipo marcó como obligatoria | El cambio no entra |
| Error | Un valor a mano, un componente repetido, una palabra retirada | Se corrige antes de entrar, o se aprueba como excepción |
| Aviso | Existe, y parece usado para otra cosa | Lo ve una persona |
| Nota | Se puede mejorar | Va a la deuda de diseño |

La revisión dice también qué **no** alcanzó a revisar. Sin ese dato, "sin problemas" puede querer decir que no miró.

## El ciclo

![Un ciclo de cinco pasos. Revisar, lo hace un script con un agente. Reportar y proponer, un agente. Aprobar, una persona. Corregir, un agente o quien programa. De ahí se vuelve a revisar.](assets/graficos/ciclo-del-sistema.svg)

| Paso | Qué pasa | Quién |
| --- | --- | --- |
| Revisar | Se compara el cambio contra las reglas | Un script, y un agente para lo que pide juicio |
| Reportar | Sale una lista por gravedad: qué, dónde y qué regla rompe | Un agente |
| Proponer | Cada problema lleva su arreglo exacto y su porqué | Un agente |
| Aprobar | Se acepta el arreglo, o se aprueba la excepción | Una persona. Lo chico y con regla escrita va solo |
| Corregir | Se aplica y se vuelve a revisar | Un agente o quien programa |

### Qué va solo y qué lleva voto

Son las mismas [tres preguntas](#/personas-y-agentes:como-sabes-cual-toca) de siempre. En el sistema de diseño casi siempre quedan así:

| Solo | Con voto |
| --- | --- |
| Cambiar un valor a mano por su igual con nombre | Cambiar, agregar o quitar una regla |
| Actualizar el mapa y los campos que salen del código | Crear un componente o retirarlo |
| Corregir un texto contra la guía | Aprobar una excepción |
| Marcar lo que se desvió | Cualquier arreglo que el usuario vaya a notar |

## Cuando la regla es la que está mal

A veces todo cumple y se ve mal. Una revisión comprueba que se siguieron las reglas. Que la regla sea buena lo tiene que notar alguien.

1. Alguien ve algo raro en una pantalla.
2. Corre la revisión para saber si se siguieron las reglas.
3. Si no se siguieron, se corrige la pantalla.
4. Si se siguieron, el error está en la regla, y le toca a PD.
5. PD la corrige en su origen y el arreglo llega a todo el producto.

En un caso que cuenta Morales, una desarrolladora notó que un aviso no se leía bien. El componente cumplía con todo. El problema era la escala de amarillos, que él había armado mal: la rehízo y publicó el cambio en cerca de una hora. Si ella hubiera puesto otro color a mano, ese aviso se habría visto bien y todos los demás seguirían mal.

Para que funcione, quien ve algo raro tiene que saber a quién decirle, y que nadie se va a molestar.

## Las excepciones

Enseñan dónde está incompleta una regla. Si la misma ya lleva tres, hay que reescribirla.

Cada excepción lleva qué regla no sigue, por qué, quién la aprobó y cuándo se vuelve a ver. En la semana de cierre se leen juntas: unas se vuelven parte de la regla y otras se quitan.

## Cada cuándo

| Cuándo | Qué se hace |
| --- | --- |
| En cada cambio | La revisión corre sola |
| Cada semana | PD audita una [muestra](#/guias/auditar-a-un-agente) de lo que los agentes hicieron solos. Lo que corrige por segunda vez se vuelve regla |
| En la semana de cierre | La [Revisión de Deuda de Diseño](#/guias/design-debt-review) ve las excepciones, lo retirado que sigue en uso y lo que apareció más de una vez |
| Cada trimestre | Se le hacen al agente las [diez preguntas](#/sistema-de-diseno/volverlo-agentico:paso-1-mide-como-le-va-hoy-a-un-agente) otra vez, y se quitan las reglas que ya no hacen falta |

## Cómo sabes que sirve

- Baja el número de desviaciones por ciclo.
- Se corrige menos veces lo mismo.
- Ingeniería avanza sin preguntar por consistencia visual.
- El sistema cubre más pantallas.

Cómo se mide cada una está en las [métricas de Diseño](#/disciplinas/diseno/metricas).
