# Quién hace qué

Un sistema de diseño queda entre Diseño e Ingeniería, y lo que queda entre dos es fácil que no lo cuide nadie. Este es el reparto.

## El reparto por tema

Cada tema lleva un solo voto, como en todo el [sistema](#/personas-y-agentes:las-doce-reglas).

| Tema | Vota | Consulta antes a | Un agente ayuda a |
| --- | --- | --- | --- |
| Qué decisiones se vuelven regla, y las excepciones | PD | EM | Juntar lo que se corrigió más de una vez |
| Colores, letra, espacios y sus nombres | PD | EM | Revisar contraste y encontrar los que sobran |
| Si hace falta un componente nuevo | PD | EM | Buscar si ya existe algo que lo resuelva |
| Librería base, dónde está el código y si manda el código o Figma | EM | PD | Comparar opciones |
| Cómo se construye y se prueba un componente | EM | PD | Prepararlo con la plantilla |
| Qué detiene un cambio y qué solo avisa | EM | PD | Contar cuántos avisos fueron ciertos |
| Cuánto tiempo se le da y cuándo | PM | PD y EM | Juntar los datos del costo |

## Qué le toca a cada quien

**Diseño** escribe las decisiones, les pone el porqué y responde por lo que sale de ellas. Lo suyo, con sus tiempos y cómo se crece en esto, está en [El papel de Diseño](#/disciplinas/diseno/papel-en-el-sistema-de-diseno).

**Ingeniería** escoge la base técnica, convierte las decisiones en código y conecta la revisión a cada cambio. También avisa cuando una regla no se puede construir como está escrita.

**Producto** le da lugar en el plan y pregunta por él en el cierre de ciclo. Sin tiempo asignado, el sistema se cuida "cuando se pueda".

**Customer Success** escucha primero cuando algo confunde. Si varias personas se atoran en lo mismo, puede que el problema esté en una regla.

**Data y Analítica** ayuda a saber qué componentes y qué pantallas se usan más, para empezar por ahí.

**Los agentes** buscan, cuentan, redactan borradores, revisan y proponen. Cada uno trabaja para una persona, y su límite es el de ella.

## Si trabajas en solitario

Todos los votos son tuyos. El riesgo es escribir una regla con el sombrero de diseño y brincártela con el de ingeniería porque urge. Cuando pase, anótala como excepción: a la tercera vas a ver si la regla está mal o si era pura prisa.

## Si son varios equipos

- **Una persona responde por el sistema.** Puede tener otro trabajo además. Cuando nadie sabe a quién preguntarle, cada equipo hace su copia.
- **Cada equipo propone.** Quien necesita algo distinto lo lleva al sistema antes de construirlo por su lado: qué le falta, en qué caso y qué probó.
- **Hay un plazo para contestar.** Si no llega respuesta, el equipo avanza con una excepción anotada, y se revisa en la semana de cierre.
- **Los cambios llevan versión y aviso.** Cada equipo sabe qué cambió, qué tiene que hacer y para cuándo.

Es una propuesta nuestra. Morales trabaja como único diseñador de una empresa chica, y dice que no tiene la receta para equipos grandes.

## Lo que se anota en La mesa

Estos renglones van en "Quién vota qué", en [La mesa](#/plantillas/la-mesa) de tu equipo:

```markdown
| Tema | Vota | Consulta antes a |
| --- | --- | --- |
| Reglas, valores y componentes del sistema de diseño | [PD] | [EM] |
| Librería, código del sistema y qué detiene un cambio | [EM] | [PD] |
| Cuánto tiempo se le da al sistema de diseño | [PM] | [PD y EM] |
```

Y esto, en "Qué puede hacer un agente solo":

```markdown
| Tarea | Contra qué regla se revisa | Muestra que se audita |
| --- | --- | --- |
| Cambiar valores escritos a mano por su igual con nombre | [archivo de valores] | [1 de cada 5] |
| Actualizar el mapa de componentes | [script] | [1 de cada 10] |
```
