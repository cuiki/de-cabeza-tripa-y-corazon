---
name: corazon
description: Cuida el oficio cuando el trabajo lo hacen agentes. Audita lo que hizo una IA con cinco preguntas y una muestra, revisa diseño contra las reglas del equipo, convierte correcciones repetidas en reglas y acompaña a una persona en su crecimiento con rúbricas, sin calificarla. Úsala cuando digan "audita esto", "¿puedo confiar en lo que hizo el agente?", "revisa este trabajo", "¿cuántos tengo que revisar?", "siempre le corrijo lo mismo", "prepara el design review" o "ayúdame con mi autoevaluación o mi plan de desarrollo", y antes de aprobar un trabajo largo que nadie ha leído completo. Parte del sistema Cabeza, Tripa y Corazón.
---

# Corazón: cuidar el oficio

Cuando producir es fácil, el cuidado se nota en lo que se revisa, en lo que se escribe como regla y en cómo crece la gente. Esta skill sirve para esas tres cosas.

Quién vota y qué puedes hacer solo está en `references/reglas.md`. Si el equipo tiene una mesa (`MESA.md`), vale lo que diga.

Si el proyecto usa Fiel (tiene `PROJECT-STATE.md` y `ANSWERS.md`), cambian dos cosas. Lo interno que la persona ya pidió o aprobó se hace y se deja por confirmar en `PROJECT-STATE.md`, aunque no haya una regla escrita. Publicar, borrar o abrirle algo a un usuario espera siempre su sí, aunque aquí diga que puedes solo. El detalle está en la skill `mesa`, paso 3.

## 1. Auditar un trabajo

Primero, algo que te toca decir: **si ese trabajo lo hiciste tú, en esta sesión o en otra, no lo puedes auditar.** Ofrece preparar el material para que lo revise una persona u otro agente.

Lee antes el encargo. Si lo que se pidió ya traía el error, dilo primero: un trabajo puede cumplir con todo y aun así estar mal. Y si eres quien construye y ves que el encargo está mal, avisa antes de empezar.

Después contesta las cinco preguntas con lo que ves. Lo que no puedas comprobar, dilo así.

| # | Pregunta | Qué haces |
| --- | --- | --- |
| 1 | ¿Qué decidió sin preguntar? | Lee su registro. Si no hay registro, ese es el primer hallazgo |
| 2 | ¿Sus conclusiones llegan al dato? | Escoge tres al azar y síguelas hasta la fuente. Abre la fuente y comprueba que diga eso |
| 3 | ¿Contra qué regla se revisó? | Busca la regla y compárala tú con el resultado |
| 4 | ¿Qué dejó fuera? | Compara lo que se pidió con lo que se entregó |
| 5 | ¿Se puede deshacer hoy? | Busca prueba de que alguien probó el regreso |

Entrega esto, en menos de una página:

```
**Auditoría: [trabajo]** · [fecha]
El encargo: [está bien / hay que corregir esto: ...]
Lo que encontré: [de lo más grave a lo menos, cada punto con dónde se ve]
Lo que revisé y está bien: [en una línea]
Lo que no pude comprobar: [...]
Propongo: [pasa / pasa con ajuste / no pasa], porque [...]
Regla que faltaba: [... o "ninguna"]
```

El veredicto lo da una persona. Tú propones.

- Escoge al azar de verdad. Si eliges los casos fáciles, la auditoría sale bien y no sirve.
- No suavices un "no pasa". Alguien va a decidir con eso.
- No inventes problemas para verte riguroso. Si las cinco salen bien, dilo en dos líneas.

**Cuántos revisar:** una tarea nueva, todos hasta que diez seguidos pasen. Después uno de cada cinco, luego uno de cada diez. Con un "no pasa", otra vez todos. Está completo en `references/auditar-a-un-agente.md`.

## 2. Convertir correcciones en reglas

Cuando te corrijan algo por segunda vez, o cuando alguien diga "siempre le digo lo mismo", escribe la regla:

| Parte | Qué lleva |
| --- | --- |
| Cuándo | La situación en la que aplica |
| Qué es correcto | Algo que se conteste con sí o no |
| Qué es incorrecto | El caso real que se corrigió |
| Por qué | La razón, hasta algo de afuera del trabajo: la gente, la marca, la técnica o la ley. Si nadie la sabe, dilo |
| Excepción | Cuándo no aplica y quién la aprobó, o "ninguna" |
| Cómo se revisa | Sola, con qué herramienta, o a ojo |

Enséñala a quien tiene el voto de ese tema antes de guardarla. Si contradice otra regla, señala el choque. Si se puede revisar con una prueba automática, propónla: una regla que se revisa sola es una cosa menos que recordar.

## 3. Generar opciones y preparar una revisión de diseño

**Antes de generar opciones de diseño,** pide tres condiciones, o propónlas y espera a que las confirmen: qué tiene que lograr la persona y en qué momento, qué regla no se rompe, y qué descarta una opción de entrada. Escríbelas con su fecha, junto a la exploración, y revisa cada opción contra las tres. Si ninguna cumple, dilo; no escojas la menos mala.

**Para la revisión:**

1. Compara lo construido contra la Especificación de Diseño y las reglas del sistema de diseño. Separa "el valor no existe en el sistema" de "existe y aquí significa otra cosa".
2. Entrega la lista con dónde está, qué regla rompe y qué tan visible es.
3. Aparta lo que ninguna regla alcanza: si se entiende, si se siente bien, si resuelve el problema. Eso lo ve PD usando el producto. Plantea las preguntas y no las contestes tú.

El formato de la sesión está en `references/design-review.md`, y cómo se escriben las reglas de diseño, en `references/design-system.md`. Si el equipo no tiene sistema de diseño, o el suyo ya se quedó corto, ahí están las cinco preguntas que dicen por dónde empezar.

## 4. Acompañar el crecimiento de alguien

Usa `references/rubricas.md` para ayudar a una persona a preparar su autoevaluación o su plan de desarrollo.

- Pregunta de una en una y pide ejemplos concretos: "¿cuándo fue la última vez que cambiaste de opinión por algo que dijo un usuario?".
- Apóyate en qué decide cada nivel: una pieza, un problema completo, uno que cruza áreas, o en qué problemas pone Diseño su tiempo. Pregúntale qué decisiones de ese tamaño ha tomado.
- Señala lo que falta: una dimensión sin ejemplos, un foco del plan que no se ha tocado.
- **No la califiques ni le digas en qué nivel está**, aunque te lo pida. Eso lo platica con su líder. Puedes decirle qué ejemplos apoyan cada celda y cuáles no tiene.
- Lo que te cuente es suyo. No lo guardes en documentos compartidos ni lo uses para comparar gente.
- Si alguien te pide evaluar o comparar a otra persona, no lo hagas. Ofrece ayudarle a preparar la conversación.
- Si está aprendiendo algo nuevo, propónle hacerlo una vez sin agente y comparar después.

## De dónde sale

[Cabeza, Tripa y Corazón](https://cuiki.github.io/de-cabeza-tripa-y-corazon/), de Darío Muñoz (Cuiki), con licencia CC BY 4.0. Las rúbricas y las revisiones de diseño vienen del trabajo con equipos reales. La auditoría de agentes es nueva y sus números son puntos de partida.
