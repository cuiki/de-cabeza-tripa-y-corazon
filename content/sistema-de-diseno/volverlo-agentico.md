# Si ya es robusto: volverlo agéntico

Los valores tienen nombre, los componentes existen una vez y Diseño e Ingeniería hablan igual. La gente ya lo usa bien. Falta que lo use bien un agente, y que el sistema avise cuando algo se desvía.

## Paso 1 · Mide cómo le va hoy a un agente

Antes de agregar nada, averigua dónde falla. Escribe diez preguntas de las que ya sepas la respuesta:

- ¿Cuántos componentes hay?
- ¿En qué pantallas se usa el aviso?
- ¿Qué se rompe si quito la etiqueta?
- ¿Hay algo para escoger una fecha?
- ¿Con qué color va un botón que cancela un puesto, y por qué?

Suma una tarea: que haga una pantalla que falte. Córrelas tres veces o más, cada una en una conversación nueva, y anota:

| Qué anotas | Qué te dice |
| --- | --- |
| Cuántas contestó bien | Si encuentra las cosas |
| Qué inventó | Si le falta la intención o el mapa |
| Cuánto cambió de una corrida a otra | Si está contando a ojo algo que debería contar un script |
| Cuánto tardó | Si busca archivo por archivo |

Guarda el resultado. Es contra lo que vas a comparar al final.

## Paso 2 · Genera el mapa

Un script lista cada componente, qué usa, quién lo usa y qué valores lleva. El agente lo lee una vez al empezar.

Conéctalo para que se vuelva a generar cuando cambie el código. Es la parte que más rápido se hace vieja.

## Paso 3 · Escribe para qué es cada componente

El agente puede sacar del código qué hace un componente. Para qué es y cuándo no usarlo lo sabe el equipo.

1. Con el mapa, escoge los diez que más se usan.
2. Un agente arma el borrador de cada [ficha](#/sistema-de-diseno/las-cuatro-capas:intencion) con lo que ya existe: documentación, comentarios en Figma, revisiones de código.
3. PD la corrige y le pone el porqué. Es lo único que no se puede sacar de otro lado.

Empieza por el "cuándo no". Es lo que evita que use un botón donde va un enlace.

## Paso 4 · Dale instrucciones que se cargan cuando hacen falta

Una página corta que lea siempre, y las reglas de cada tema junto a los archivos de ese tema. Las tareas que se repiten, como crear un componente o revisar un cambio, se escriben como skill con sus pasos.

## Paso 5 · Conecta la revisión a cada cambio

Cada vez que alguien, persona o agente, propone un cambio en el código, corre la [revisión](#/sistema-de-diseno/revisar-y-corregir). Va en dos tiempos:

1. **Primero solo avisa.** Durante uno o dos ciclos, cuenta cuántos avisos eran ciertos. Los falsos se corrigen en la regla o en el script.
2. **Después detiene.** Cuando casi todos sean ciertos, los más graves ya no dejan pasar el cambio. EM vota cuáles.

Si empieza deteniendo y se equivoca seguido, la gente aprende a saltársela.

## Paso 6 · Vuelve a medir

Las mismas diez preguntas y la misma pantalla. Compara con el paso 1:

- **Contesta mejor y cambia menos.** Sigue con los demás componentes.
- **Contesta igual.** Revisa si de verdad está leyendo el mapa y las fichas. Muchas veces nadie le dijo dónde están.
- **Contesta bien y la pantalla sale mal.** Falta intención: escribe las reglas que le tuviste que corregir.

## Hasta dónde llega

Morales ordena la madurez en tres pasos. Los dos primeros ya los comprobó en su proyecto. El tercero todavía es una meta.

| Paso | Qué hace el agente | En los términos de este sistema |
| --- | --- | --- |
| Auditar | Consulta el sistema y contesta qué hay y cómo se usa | Va solo |
| Reportar | Encuentra patrones y deuda, y dice qué se está desviando | Va solo |
| Componer | Detecta la desviación y la corrige | Lo chico, solo, dentro de los límites de [La mesa](#/plantillas/la-mesa). Lo demás, con voto |

De aquí en adelante el trabajo es [revisar y corregir](#/sistema-de-diseno/revisar-y-corregir).
