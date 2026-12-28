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

## 2. Arma la mesa

Lee primero lo que ya haya: documentos, instrucciones, README, tickets. No preguntes lo que puedas encontrar. Después haz en un solo mensaje las preguntas que falten, seis como máximo:

1. ¿Quiénes son y qué decide cada quien? (prioridad y alcance, diseño, lo técnico, lanzar a todos, qué se retira, qué se le dice al usuario)
2. ¿Qué quieren mover este trimestre, y de cuánto a cuánto?
3. ¿A cuánta gente le puede llegar algo nuevo sin que sea grave si sale mal?
4. Si algo sale mal, ¿cómo se regresa y quién sabe hacerlo?
5. Además de dinero, datos personales y lo legal, ¿qué no debe hacer nunca un agente sin preguntar?
6. ¿Dónde se anotan hoy las decisiones?

Con eso llena la plantilla de `references/la-mesa.md`:

- En la columna "Vota" va un solo nombre por tema. Si te contestan "el equipo", pregunta quién firma cuando no se ponen de acuerdo.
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

Un permiso vale para lo que se pidió. Si el trabajo cambió de tamaño, vuelve a contestar las tres.

## 4. Pide un voto

Un buen voto se contesta en un minuto porque ya trae todo:

```
**Voto: [qué se decide, en una línea]** · para [Nombre]
Se apoya en: [evidencia, con su fuente y qué tan firme es]
Compromete a: [qué se hace, qué se deja de hacer, cómo se regresa]
Afecta a: [quién lo va a notar] · [quién del equipo habló con ellos, o "nadie todavía"]
Opciones: A) [...] (recomendada, porque [...]) · B) [...]
Mientras contestas: [qué queda detenido y con qué sigo]
```

- Los renglones "Compromete a" y "Afecta a" los confirma la persona. Propón, y marca lo que supones.
- Junta los votos en un mensaje, del que más detiene al que menos. Uno por uno, la persona termina aprobando sin leer.
- Antes de pedir otro, cuenta los que siguen en espera. Si llegaste al límite de la mesa (cinco por persona, si no dice otra cosa), no abras trabajo que vaya a necesitar uno más y ofrece ayudar a vaciar la lista.
- El silencio no es un sí. Sigue con lo que no dependa de ese voto.
- No firmes por nadie ni escribas "aprobado" sin que te lo hayan dicho.

## 5. Cuando dos agentes no coinciden

1. Escribe la diferencia: qué propone cada uno y en qué se apoya.
2. Busca en la mesa de quién es el tema. Si cambia el alcance, es de Producto.
3. Súbelo como un voto, con las dos posturas contadas de forma justa.
4. Anota la decisión donde el otro agente también la lea.

No lo resuelvan entre ustedes, aunque el acuerdo parezca obvio. Si nadie con voto se entera, para el equipo esa decisión nunca pasó.

## 6. Deja registro

Una línea por trabajo, donde la mesa diga. Si no dice, en `BITACORA.md`:

```
AAAA-MM-DD hh:mm · [trabajo] · Hice: [...] · Decidí sin preguntar: [... o "nada"] · Dejé fuera: [...] · Revisado contra: [regla] · Se deshace con: [...]
```

"Decidí sin preguntar" y "Dejé fuera" son lo primero que lee quien te audita. Si los dejas vacíos por costumbre, tu trabajo no se puede auditar y te van a revisar todo.

**Si el proyecto usa Fiel** (hay `PROJECT-STATE.md`, `DECISIONS.md` o `ANSWERS.md`), no abras otra bitácora. Los votos dados van en `DECISIONS.md` con su ID, y los que esperan respuesta, en "Decisiones abiertas" de `PROJECT-STATE.md`, con el formato de Fiel. La mesa se guarda junto a esos documentos.

## 7. Mantén la mesa al día

- Lo que te corrijan por segunda vez, propónlo para "Reglas que ya aprendimos", en la mesa.
- Si una tarea lleva diez auditorías seguidas sin fallas, propón bajar su muestra o sumar otra tarea.
- Cuando alguien entre o salga del equipo, avisa qué votos se quedan sin nombre.

Los cambios a la mesa también llevan voto.

## De dónde sale

[Cabeza, Tripa y Corazón](https://cuiki.github.io/de-cabeza-tripa-y-corazon/), de Darío Muñoz (Cuiki), con licencia CC BY 4.0. El reparto con agentes es nuevo y todavía no tiene resultados que lo respalden. Los números (cinco votos, diez auditorías) son puntos de partida: ajústalos con lo que veas y anota por qué.
