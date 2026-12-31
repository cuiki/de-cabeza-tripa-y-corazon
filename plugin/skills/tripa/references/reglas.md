<!-- Copia de content/personas-y-agentes.md. Se genera con herramientas/skills.js: los cambios van en el wiki. -->

# Personas y agentes

Ya puedes tener a varios agentes investigando, diseñando y construyendo al mismo tiempo. Esta página dice qué les toca a ellos, qué te toca a ti y cómo revisas su trabajo sin leerlo todo. Aplica a todo el sistema: si otra página dice algo distinto, vale lo de aquí.

## Quién se sienta a la mesa y quién vota

Un agente tiene lugar en la mesa. Trae datos, prepara opciones, construye y revisa. El **voto** es de una persona.

Votar es decidir algo con tu nombre: qué problema se atiende, qué se lanza, a quién le llega, qué se retira. En la [matriz de responsabilidades](https://cuiki.github.io/de-cabeza-tripa-y-corazon/desarrollo/matriz-de-responsabilidades-raci/) el voto es la A, la autoridad. En las otras tres letras sí cabe un agente.

La razón es práctica. Cuando una decisión sale mal, alguien le da la cara al usuario, paga el arreglo y cambia el rumbo. Quien carga con eso tiene que ser quien decidió.

También cambió qué cuesta trabajo. Las formas de hacer producto se pensaron cuando lo caro era construir, y por eso casi todo pasaba por una junta antes de empezar. Con agentes, lo primero que se acaba es la atención de quien decide. Si todo espera tu visto bueno, el trabajo se atora contigo y terminas aprobando sin leer. Por eso aquí se piden menos votos, y a cada voto se le pide más.

### Qué lleva un voto completo

Son tres renglones. Si uno queda vacío, todavía no se puede votar:

1. **En qué se apoya.** La evidencia, con su fuente y qué tan confiable es.
2. **A qué compromete.** Qué se va a hacer, qué se deja de hacer y cómo se regresa si sale mal.
3. **A quién afecta.** Quién lo va a notar y quién de ustedes habló con esas personas.

El primero lo puede preparar un agente completo. Los otros dos los escribes tú.

*Gráfico: Una comanda con los tres renglones de un voto. En qué se apoya, que lo puede preparar un agente. A qué compromete y a quién afecta, que los escribe una persona. Abajo va el nombre de quien vota: Laura, PM.*

*Así se ve uno, en un ejemplo inventado:*

> **Voto: avisar por mensaje a los comerciantes con más de 30 días de adeudo**
>
> - **Se apoya en:** 9 de 12 administradores ya mandan ese aviso a mano. Entrevistas de marzo, confirmado.
> - **Compromete a:** contestar las dudas que lleguen por ese canal. Se apaga desde configuración el mismo día.
> - **Afecta a:** los comerciantes con adeudo. Soporte habló con cinco.
> - **Vota:** Laura, PM · 14 de abril.

## Tres formas de trabajar

| Forma | Qué hace el agente | Qué haces tú | Cuándo |
| --- | --- | --- | --- |
| **Solo** | Lo hace completo y deja registro | Revisas una muestra después | Se puede deshacer, un error afecta a poca gente y hay una regla escrita |
| **Con voto** | Lo prepara completo, con opciones y lo que implica cada una | Decides con tu nombre | Compromete al equipo, un error afecta a mucha gente, o toca dinero, datos personales o algo legal |
| **Tuyo** | Ayuda: agenda, toma notas, busca, ordena | Lo haces tú | Hablar con usuarios, escoger qué problema importa, cuidar a tu gente |

### Cómo sabes cuál toca

*Gráfico: Tres puertas en fila: ¿se puede deshacer hoy mismo?, si sale mal, ¿afecta a poca gente?, y ¿hay una regla escrita? Con tres sí, el agente lo hace solo y se revisa una muestra. Con un no, o si toca dinero, datos personales o algo legal, va con voto: el agente lo prepara y decide una persona.*

Contesta tres preguntas antes de empezar:

1. ¿Se puede deshacer hoy mismo?
2. Si sale mal, ¿afecta a poca gente?
3. ¿Hay una regla escrita para saber si quedó bien?

Con tres sí, el agente va solo. Con un no, va con voto. Si toca dinero, datos personales o algo legal, lleva voto aunque las tres respuestas sean sí.

La segunda pregunta es por el daño. Un texto corregido lo ve todo el mundo y, si queda mal, casi nadie lo resiente: es un sí. Un recordatorio que le llega al comerciante equivocado le pega a cada persona que lo recibe: es un no.

Cuánta es "poca gente" lo define cada equipo en [La mesa](https://cuiki.github.io/de-cabeza-tripa-y-corazon/la-mesa/), junto con quién vota qué.

### Dónde queda escrito: La mesa

[La mesa](https://cuiki.github.io/de-cabeza-tripa-y-corazon/la-mesa/) es una hoja con tres cosas: quién está en el equipo, quién decide cada tema y qué puede hacer un agente solo. Se llena antes de darle trabajo a un agente. Él la lee cada vez que empieza, y cuando algo necesita un voto ve ahí a quién le toca.

## Las doce reglas

| # | Regla | Por qué | Cómo se comprueba |
| --- | --- | --- | --- |
| 1 | Cada voto es de una persona con nombre | Alguien responde por lo que pase después | La [bitácora](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/bitacora-del-equipo/) dice quién decidió y cuándo |
| 2 | Cada tema tiene un solo voto | Con dos autoridades el tema da vueltas, y con agentes da vueltas más rápido | Cuando dos agentes no coinciden, los dos saben a quién le toca. Si el choque es de alcance, a Producto |
| 3 | Un voto dice en qué se apoya, a qué compromete y a quién afecta | Con un renglón vacío se decide a ciegas | Los tres renglones están escritos |
| 4 | Un agente actúa solo si se puede deshacer, un error afecta a poca gente y hay regla escrita | Si falla, el daño es chico y se nota | Las tres respuestas están anotadas antes de empezar |
| 5 | El dinero, los datos personales y lo legal siempre llevan voto | Ahí un error chico ya es grave | El agente no tiene permiso técnico para hacerlo sin ti |
| 6 | Lo que nadie revisó antes se audita después | Sin una muestra no sabes si todavía lo hace bien | Cada ciclo hay auditorías anotadas, con su resultado |
| 7 | Lo que corriges dos veces se vuelve regla | A la tercera ya estás haciendo el trabajo del agente | La regla está donde el agente la lee y, si se puede, se revisa sola |
| 8 | Toda conclusión llega hasta su dato | Un agente suena igual de seguro cuando acierta que cuando inventa | Abres tres conclusiones al azar y cada una lleva a su fuente. El umbral se escribió antes de ver los datos |
| 9 | Lo que genera una IA no cuenta como fuente | Te dice lo que el modelo ya traía. Tu usuario no participó | En la tabla de evidencia, cada fuente es una persona, un registro o una medición |
| 10 | Quien vota oyó a quien lo vive | El resumen deja fuera justo lo que no esperabas | Este trimestre estuvo en al menos una sesión, llamada o visita sobre ese problema |
| 11 | Los votos en espera tienen límite | Con más de los que alcanzas a leer, apruebas sin leer | Al llegar al límite, nadie abre trabajo que necesite otro voto |
| 12 | Todo lo que se lanza tiene responsable y fecha para decidir si sigue, se ajusta o se retira | Construirlo fue barato y mantenerlo se paga cada mes | Nada está en producción sin esos dos datos |

Los números son un punto de partida: cinco votos en espera por persona, una sesión por trimestre y las muestras de la [guía de auditoría](https://cuiki.github.io/de-cabeza-tripa-y-corazon/guias/auditar-a-un-agente/). Cámbialos con lo que veas en tu equipo y anota por qué.

## Fase por fase

| Fase | El agente va solo | El agente prepara y una persona vota | Le toca a una persona |
| --- | --- | --- | --- |
| D1 · Descubrir | Junta y clasifica tickets, métricas y entrevistas. Busca lo que se contradice | Qué oportunidad entra y por qué ruta (PM) | Hablar con usuarios. Escoger el resultado |
| D2 · Diseñar | Hace prototipos para aprender, variantes y borradores del Resumen, el RFC y la Especificación. Los cruza entre sí | Las apuestas con su umbral, y construir / cambiar / descartar (lo discute el equipo y decide PM) | Moderar las sesiones con usuarios. Decidir qué apuesta vale la pena probar |
| D3 · Desarrollar | Construye, prueba, documenta y revisa contra las reglas escritas | Cambios de alcance (PM). Arquitectura y datos (EM). Lo que el diseño no tenía previsto (PD) | Usar la primera versión en el Taller de Producto |
| D4 · Desplegar | Abre el lanzamiento al primer grupo chico cuando cumple la regla 4. Junta la evidencia de la Lista de Lanzamiento | Abrirlo a todos (PM, con la confirmación de EM) | Avisarle a la gente a la que le cambia algo |
| D5 · Demostrar | Mide, compara contra la meta y arma el borrador del Reporte de Impacto | Si sigue, se ajusta o se retira (PM) | Oír a quien ya lo usa |

Escribir en paralelo está bien. Los votos conservan su orden: primero el problema, luego las apuestas, después la solución.

## Dos escenas

### Trabajas en solitario, o son dos o tres

Llevas por tu cuenta la app con la que los administradores cobran las cuotas del mercado. Son las nueve y tienes tres agentes trabajando:

- **Uno clasifica los tickets del mes.** Se puede rehacer, nadie de afuera lo ve y las categorías ya están escritas. Va solo.
- **Otro prepara dos formas de ver los adeudos.** Va solo hasta el prototipo. Enseñárselo a cinco administradores te toca a ti.
- **El tercero quiere corregir cómo se calcula el recargo.** Es dinero. Prepara el cambio, lo prueba y espera tu voto.

A mediodía te espera un voto. Los otros dos trabajos siguieron sin ti. El viernes abres uno de cada cinco de los que salieron solos y los [auditas](https://cuiki.github.io/de-cabeza-tripa-y-corazon/guias/auditar-a-un-agente/).

Cuando trabajas en solitario todos los votos son tuyos, y el riesgo es darlos con el mismo sombrero. Antes de votar, di en voz alta desde cuál estás decidiendo: producto, diseño o ingeniería.

### Son un equipo completo

Producto, Diseño e Ingeniería llegan cada quien con sus agentes. El de Diseño propone quitar un paso del alta. El de Ingeniería contesta que en ese paso se guarda un dato que pide la ley.

Ninguno de los dos decide. Dejan escrita la diferencia y en qué se apoya cada postura, y el tema sube a quien tiene el voto. Como cambia el alcance, es de PM, que consulta a PD y a EM.

Cada agente trabaja para alguien, y su límite es el de esa persona. El de Diseño puede opinar de arquitectura; el que acepta es EM. La siguiente vez que dos agentes lleguen al mismo choque, la decisión ya está escrita y no hace falta otra junta.

## Qué necesita un agente para trabajar contigo

Un agente no estuvo en la junta de ayer. Antes de darle trabajo, asegúrate de que pueda leer cuatro cosas:

1. **A dónde van.** El resultado del trimestre y la oportunidad que está atendiendo.
2. **Qué ya se decidió.** Con su porqué, para que no lo vuelva a abrir.
3. **Cuál es su límite.** Qué hace solo, qué lleva voto y de quién.
4. **Dónde deja registro.** Qué hizo, qué decidió sin preguntar y qué dejó fuera.

Tres datos le ahorran equivocarse con seguridad:

- **Qué fuente manda** si dos dicen cosas distintas.
- **Qué se queda fuera a propósito,** para que no lo complete por su cuenta.
- **Qué no se sabe, y quién lo tiene.** Si no lo dices, lo rellena.

Dale solo lo que necesita esa tarea. Con todo el historial enfrente se le va lo importante. Y que cada cosa se llame de una sola manera en todos los documentos: si a veces dices "cuota" y a veces "mensualidad", va a creer que son dos.

Las dos primeras están en la [Especificación de Iniciativa](https://cuiki.github.io/de-cabeza-tripa-y-corazon/desarrollo/la-especificacion-de-iniciativa/) y las otras dos en [La mesa](https://cuiki.github.io/de-cabeza-tripa-y-corazon/la-mesa/). Si varias personas o varios agentes trabajan en lo mismo, que uno solo escriba los registros compartidos y los demás le propongan los cambios. Así no se pisan. Si el lugar avisa cuando dos cambian lo mismo, puede escribir un agente por persona. Para lo que se decide sirve la [Bitácora del equipo](https://cuiki.github.io/de-cabeza-tripa-y-corazon/plantillas/bitacora-del-equipo/).

Para que todo eso llegue a cada conversación y a cada herramienta sirve [Fiel](https://github.com/cuiki/fiel). Cómo se acompañan está en el [Panorama](https://cuiki.github.io/de-cabeza-tripa-y-corazon/sistema/).

## Cómo empezar

1. **Llena [La mesa](https://cuiki.github.io/de-cabeza-tripa-y-corazon/la-mesa/).** Quién vota qué, cuáles son los límites y dónde queda el registro. En un equipo chico sale en una sentada.
2. **[Llévate el sistema a tus agentes](https://cuiki.github.io/de-cabeza-tripa-y-corazon/para-tus-agentes/).** Son cuatro skills que traen estas reglas y las plantillas.
3. **Dale una sola tarea para que la haga solo.** Audítala completa las primeras veces. Cuando ya no encuentres nada, pasa a revisar una muestra y dale la siguiente.

## Qué tan probado está y de dónde sale

La parte más vieja del sistema viene de equipos reales que trabajaron sin agentes. El reparto de esta página es nuevo: todavía no hay un equipo que lo haya corrido completo y no hay resultados que enseñar. Si lo pruebas, [cuéntame](https://cuiki.github.io/de-cabeza-tripa-y-corazon/acerca/) qué te funcionó y qué no.

Esto es lo que otros ya encontraron, y dónde pesa aquí:

| Qué dice | De dónde sale | Dónde pesa |
| --- | --- | --- |
| Al delegar en un agente, la persona asignada sigue respondiendo | [Linear](https://linear.app/docs/assigning-issues), que lo hizo parte de su herramienta | Regla 1 |
| La IA amplifica lo que el equipo ya hacía, lo bueno y lo malo. Se entrega más y también se rompe más | [Reporte DORA 2025](https://services.google.com/fh/files/misc/2025_state_of_ai_assisted_software_development.pdf), de Google | Reglas 6 y 12 |
| Compararon 12 pruebas de primer clic de 3,431 personas con las respuestas de un modelo. En 53% de las tareas los clics fueron significativamente distintos | [Kuric, Demcak y Krajcovic, 2026](https://arxiv.org/abs/2605.18302) (preprint) | Regla 9 |
| Construir se abarató, y llevar algo a producción y sostenerlo todavía cuesta | [Teresa Torres y Petra Wille](https://www.producttalk.org/delivery-isnt-free-all-things-product-podcast-with-teresa-torres-petra-wille), en su podcast | Regla 12 |
| Quien le delegó todo el código a la IA aprendió menos de lo que estaba usando | [Shen y Tamkin, 2026](https://arxiv.org/abs/2601.20245) (preprint) | [Crecer cuando un agente puede hacer la tarea](https://cuiki.github.io/de-cabeza-tripa-y-corazon/disciplinas/diseno-de-producto/escalera-de-carrera-y-rubricas/#crecer-cuando-un-agente-puede-hacer-la-tarea) |
