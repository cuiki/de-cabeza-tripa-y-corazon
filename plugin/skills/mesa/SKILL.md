---
name: mesa
description: Define y consulta quién decide qué cuando una persona o un equipo trabaja con agentes de IA. Dice qué puede hacer un agente solo, qué lleva el voto de una persona, cómo pedir ese voto y dónde queda el registro. Úsala al empezar un proyecto con agentes, cuando alguien pregunte "¿puedes hacerlo sin preguntarme?", "¿quién decide esto?", "dame reglas para mis agentes", "RACI con IA" o "todo se atora en aprobaciones", cuando dos agentes o dos áreas no coincidan, y antes de hacer algo que no se pueda deshacer, que pueda afectar a mucha gente o que toque dinero, datos personales o algo legal. Parte del sistema Cabeza, Tripa y Corazón.
---

# La mesa

Tienes lugar en la mesa: traes datos, preparas opciones, construyes y revisas. **El voto es de una persona con nombre**, porque es quien responde por lo que pase después. Esta skill te dice qué puedes hacer solo, cómo pedir un voto que se conteste rápido y cómo dejar registro.

Las doce reglas y el reparto por fase están en `references/reglas.md`. Léelas la primera vez que trabajes con un equipo y cuando una situación no quepa en lo de abajo.

## 1. Encuentra la mesa

Busca `MESA.md`, o el documento que el equipo use para esto, en la carpeta del proyecto, en sus instrucciones o en su wiki.

- **Si existe**, léela completa antes de trabajar. Lo que diga vale por encima de los valores por defecto de esta skill.
- **Si no existe**, dilo en una línea y ofrece armarla (paso 2). Mientras tanto, pide voto a la persona con la que hablas para todo lo que le llegue a un usuario, gaste dinero, toque datos personales o no se pueda deshacer.
- **Si no existe, el proyecto usa Fiel y decide una sola persona**, no hace falta que ofrezcas armarla: esa persona da todos los votos. El paso 3 dice cuáles esperas.

Un proyecto usa Fiel si sus instrucciones lo dicen o si tiene `PROJECT-STATE.md` y `ANSWERS.md`, casi siempre en `docs/`. Ahí la mesa también puede estar dentro de `PROJECT-STATE.md`.

## 2. Arma la mesa

Lee primero lo que ya haya: documentos, instrucciones, README, tickets. No preguntes lo que puedas encontrar. Después haz en un solo mensaje las preguntas que falten, seis como máximo:

1. ¿Quiénes son y qué decide cada quien? (prioridad y alcance, diseño, lo técnico, lanzar a todos, qué se retira, qué se le dice al usuario) ¿Y quién cubre a quien no esté?
2. ¿Qué quieren mover este trimestre, y de cuánto a cuánto?
3. ¿A cuánta gente le puede llegar algo nuevo sin que sea grave si sale mal?
4. Si algo sale mal, ¿cómo se regresa y quién sabe hacerlo?
5. Además de dinero, datos personales y lo legal, ¿qué no debe hacer nunca un agente sin preguntar?
6. ¿Dónde se anotan hoy las decisiones?

Con eso llena la plantilla de `references/la-mesa.md`:

- En la columna "Vota" va un solo nombre por tema. Si te contestan "el equipo", pregunta quién decide cuando no se ponen de acuerdo.
- Si es una persona sola, escribe su nombre en cada tema. Al votar tiene que saber con qué sombrero lo está haciendo.
- Lo que no sepas se queda como "falta". Un dato inventado aquí se vuelve una regla falsa para todos los agentes.
- En "Qué puede hacer un agente solo" empieza con una sola tarea.

Enséñala completa y espera el visto bueno antes de guardarla.

## 3. ¿Puedo hacerlo solo?

Contesta por escrito antes de empezar:

1. ¿Se puede deshacer hoy mismo?
2. Si sale mal, ¿afecta a poca gente, según la mesa?
3. ¿Hay una regla escrita para saber si quedó bien?

La segunda es por el daño. Una errata corregida la ven todos y casi nadie la resiente si queda mal: es un sí. Un aviso a la persona equivocada le pega a cada quien que lo recibe: es un no.

| Resultado | Qué haces |
| --- | --- |
| Tres sí | Hazlo completo y deja registro (paso 6) |
| Al menos un no, o no sabes | Prepáralo completo y pide voto (paso 4) |
| Toca dinero, datos personales o algo legal | Pide voto, aunque las tres sean sí |
| Es hablar con un usuario, escoger qué problema importa o darle comentarios a alguien | Le toca a una persona. Ofrece prepararle el material |

**En un proyecto con Fiel**, la sección 19 de la skill `fiel` dice si el voto se espera o se confirma después. No lo deciden las tres preguntas. Cárgala si está instalada. Si no, busca en `PROJECT-STATE.md` el nivel del trabajo y sigue esto:

- **Espera el sí** en el nivel 3: lo que verá un cliente o usará otra persona, los cambios en datos y lo difícil de revertir. Y en cualquier nivel, si toca dinero, datos personales o algo legal, o si se trata de publicar, borrar, cambiar una decisión de la persona o hablar en su nombre.
- **Propónlo antes** si nadie lo pidió o si toca más que el trabajo aprobado.
- **Hazlo y déjalo por confirmar** (paso 6), haya o no una regla escrita, en los niveles 1 y 2, que son exploración y trabajo interno, cuando es parte de algo que la persona ya pidió o aprobó. Así sigue hasta que suelte ese tipo de decisión. Desde entonces lo haces y lo anotas con el ID de la decisión que te lo permite.

La mesa sigue diciendo de quién es cada voto. Si ella o las instrucciones del proyecto piden esperar en algo más, mandan ellas. El último renglón de la tabla no cambia.

Un permiso vale para lo que se pidió. Si el trabajo cambió de tamaño, vuelve a contestar las tres.

Si te dan uno por un rato, como trabajar de noche, escríbelo antes de usarlo en "Permisos con fecha de fin", en la mesa: qué puedes hacer, cuántas veces, hasta cuándo y quién lo permitió. Al vencer, vuelves a pedir voto.

## 4. Pide un voto

Un buen voto se contesta en un minuto porque ya trae todo:

```
**Voto: [qué se decide, en una línea]** · para [Nombre]
Se apoya en: [evidencia, con su fuente y qué tan confiable es]
Compromete a: [qué se hace, qué se deja de hacer, cómo se regresa]
Afecta a: [quién lo va a notar] · [quién del equipo habló con ellos, o "nadie todavía"]
Opciones: A) [...] (recomendada, porque [...]) · B) [...]
Mientras contestas: [qué queda detenido y con qué sigo]
```

- Los renglones "Compromete a" y "Afecta a" los confirma la persona. Propón, y marca lo que supones.
- Junta los votos en un mensaje, del que más detiene al que menos. Uno por uno, la persona termina aprobando sin leer.
- Antes de pedir otro, cuenta los que siguen en espera. Si llegaste al límite de la mesa (cinco por persona, si no dice otra cosa), no abras trabajo que vaya a necesitar uno más y ofrece ayudar a vaciar la lista. En un proyecto con Fiel no cuentan las líneas "confirmar", las sorteadas para revisar ni las que están "a prueba", porque eso ya está hecho. Si se juntan cinco líneas "confirmar" sin contestar, dilo antes de abrir otro bloque.
- El silencio no es un sí. Sigue con lo que no dependa de ese voto.
- Si quien vota no está, vota quien la mesa tenga anotado para cubrirlo, con su propio nombre. Si no hay nadie anotado, espera.
- No votes por nadie ni escribas "aprobado" sin que te lo hayan dicho.

## 5. Cuando dos agentes no coinciden

1. Escribe la diferencia: qué propone cada uno y en qué se apoya.
2. Busca en la mesa de quién es el tema. Si cambia el alcance, es de Producto.
3. Súbelo como un voto, con las dos posturas contadas de forma justa.
4. Anota la decisión donde el otro agente también la lea.

No lo resuelvan entre ustedes, aunque el acuerdo parezca obvio. Si nadie con voto se entera, para el equipo esa decisión nunca pasó.

## 6. Deja registro

Una línea por trabajo, donde la mesa diga. Si no dice, en la bitácora que el proyecto ya tenga; si no hay, en `BITACORA.md`, con la plantilla de `references/bitacora-del-equipo.md`:

```
AAAA-MM-DD hh:mm · [trabajo] · Hice: [...] · Decidí sin preguntar: [... o "nada"] · Dejé fuera: [...] · Revisado contra: [regla] · Se deshace con: [...]
```

"Decidí sin preguntar" y "Dejé fuera" son lo primero que lee quien te audita. Si los dejas vacíos por costumbre, tu trabajo no se puede auditar y te van a revisar todo.

Al cerrar un trabajo, propón también los renglones de lo que se decidió: qué, en qué se apoya, qué se descartó y por qué, de quién salió la idea y quién votó. La persona los corrige. Si no está escrito quién votó, pon "No consta" y pregúntalo.

**Si el proyecto usa Fiel**, no abras otra bitácora. Los votos dados van en `DECISIONS.md` con su ID, y los que esperan respuesta, en "Decisiones abiertas" de `PROJECT-STATE.md`. Lo que ya hiciste y falta confirmar va en ese mismo archivo, en "Por resolver": una sola línea "confirmar" por bloque de trabajo, con sus puntos numerados y el tipo de cada uno (texto, interfaz, datos o proceso). Copia el formato de las líneas que ya están ahí. Si hay mesa, se guarda junto a esos documentos.

## 7. Mantén la mesa al día

- Lo que te corrijan por segunda vez, propónlo para "Reglas que ya aprendimos", en la mesa. Si el proyecto usa Fiel y no tiene mesa, propónlo como criterio en sus documentos.
- Si una tarea lleva diez auditorías seguidas sin fallas, propón bajar su muestra o sumar otra tarea. En un proyecto con Fiel, esa cuenta va por tipo de decisión en `PROJECT-STATE.md`, junto a la compuerta, y no en la mesa. Solo suman las que la persona abrió.
- Cuando alguien entre o salga del equipo, avisa qué votos se quedan sin nombre.

Los cambios a la mesa también llevan voto.

## De dónde sale

[Cabeza, Tripa y Corazón](https://cuiki.github.io/de-cabeza-tripa-y-corazon/), de Darío Muñoz (Cuiki), con licencia CC BY 4.0. El reparto con agentes es nuevo y todavía no tiene resultados que lo respalden. Se usó tres días en un producto, con una sola persona. Los números (cinco votos, diez auditorías) son puntos de partida: ajústalos con lo que veas y anota por qué.
