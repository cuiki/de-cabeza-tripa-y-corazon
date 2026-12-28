<!-- Copia de content/disciplinas/diseno/agentic-design-system.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# Reglas de diseño que una IA puede leer

## La idea: primero la decisión, después el componente

Una decisión de diseño casi siempre vive en la cabeza de alguien: *"este rojo es solo para acciones que no se pueden deshacer"*. Si esa persona no está en la sala, el equipo adivina. Con IA pasa lo mismo y más rápido, porque la IA repite a gran velocidad lo que encuentra, incluidos los errores.

Morales propone escribir cada decisión como un contrato: una regla concreta que se puede leer y comprobar. De ahí salen el componente, el archivo de diseño y la documentación. Cuando algo sale mal, se corrige la regla y el arreglo llega a todos los lugares que la usan.

En un tianguis se vería así:

| En la cabeza de alguien | Escrita como regla |
| --- | --- |
| "El rojo es para cosas delicadas" | El color de peligro se usa solo en acciones que no se pueden deshacer, como cancelar un puesto |
| "Ese botón no va ahí" | Una pantalla lleva un solo botón principal. Si hay dos acciones importantes, la segunda es secundaria |
| "Depende" | Excepción: en el cobro del día el botón principal se repite al final, porque la lista es larga. La aprobó Diseño |

Para cada regla el equipo escribe tres cosas: qué es correcto, qué es incorrecto y qué cuenta como excepción.

## Qué necesita la IA para entender el sistema

*Gráfico: A la izquierda, las cuatro capas que lee la IA: valores, intención, mapa e instrucciones. A la derecha, tres escalones de lo que hace: auditar, reportar y componer. El último es un contorno, porque todavía es futuro.*

| Capa | Qué guarda | Pregunta que contesta |
| --- | --- | --- |
| Valores | Colores, espacios y tipografía con nombre y significado (tokens) | ¿Qué valor va aquí? |
| Intención | Para qué es cada componente, cuándo usarlo y cuándo no | ¿Este es el correcto? |
| Mapa | Qué componente usa a cuál | ¿Qué más se mueve si cambio esto? |
| Instrucciones | Cómo debe trabajar la IA dentro del sistema | ¿Por dónde empiezo y qué reviso? |

Cada capa se apoya en la de arriba. Si los valores están desordenados, lo demás hereda el desorden.

**Más contexto no siempre ayuda.** En una entrevista, Morales cuenta que en algunas de sus pruebas los agentes trabajaron mejor con menos instrucciones. Dale a la IA lo que necesita para la tarea y guarda el resto para cuando lo pida.

## Auditar, reportar, componer

Morales ordena la madurez en tres pasos, que llama ARC. Cada uno necesita el anterior.

| Paso | Qué hace la IA | Qué tan probado está, según el autor |
| --- | --- | --- |
| Auditar (*Audit*) | Consulta el sistema y contesta qué hay y cómo se usa | Probado en su proyecto |
| Reportar (*Report*) | Analiza patrones, encuentra deuda y dice qué se está desviando | Validado en su proyecto |
| Componer (*Compose*) | Detecta la desviación y la corrige | Futuro |

En los términos del marco, auditar y reportar los puede hacer un agente [solo](reglas.md): se deshacen, nadie de afuera los ve y hay reglas escritas. Corregir también, cuando el arreglo es chico y cabe en los límites que PD dejó en [La mesa](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/plantillas/la-mesa). Cambiar la regla lleva el voto de PD.

### Dos preguntas distintas al revisar

- **¿Existe?** Revisa que el valor usado esté en el sistema. Un color escrito a mano no pasa.
- **¿Significa lo correcto?** Revisa la intención. Un gris pensado para notas al pie, usado en el texto principal, existe y aun así está mal puesto.

Con la primera pregunta, el auditor de Morales encontró 43 problemas. Cuando le agregó la segunda, encontró 64.

## El papel de Diseño

Si el sistema produce algo incorrecto, lo primero es revisar la decisión que se codificó. Por eso el cambio más grande es de responsabilidad: PD responde por las reglas y por lo que sale de ellas.

El ciclo funciona con personas:

1. Alguien de Ingeniería ve algo raro en una pantalla.
2. Corre la revisión para saber si se siguieron las reglas.
3. Si se siguieron, el error está en la regla y le toca a PD.
4. PD la corrige en su origen, y el arreglo llega a todo el producto.

Sin ese ciclo, el sistema repite el mismo error con mucha consistencia.

## Por dónde empezar

Este orden toma el de Morales y lo ajusta a un equipo chico:

1. **Escribe diez reglas.** Las que más repites en los Design Reviews, cada una con lo correcto, lo incorrecto y la excepción.
2. **Ordena los valores.** Nombres por significado ("texto secundario") y un solo lugar donde cambiarlos.
3. **Documenta seis componentes.** Los más usados, con cuándo sí y cuándo no.
4. **Revisa que las reglas se cumplan.** Primero si los valores existen y después si significan lo correcto.
5. **Decide si seguir.** Con lo que encontró la revisión, el equipo sabe si vale la pena el siguiente paso.

Si trabajas en solitario, los tres primeros ya te ahorran explicarle lo mismo a la IA en cada conversación.

**Señales de que está funcionando:** baja el número de desviaciones por ciclo, Ingeniería avanza sin preguntarte por consistencia visual y el sistema cubre más pantallas. En [Métricas](https://cuiki.github.io/de-cabeza-tripa-y-corazon/#/disciplinas/diseno/metricas) está cómo se miden.
