# Si no tienes: empezar de cero

Es para un producto nuevo, o para uno que creció pantalla por pantalla y sin reglas. También si hay una librería instalada y nadie ha decidido cómo se usa.

Al terminar vas a tener diez decisiones escritas, los valores con nombre, seis componentes completos y las instrucciones de tu agente. Es un sistema chico, y con eso un agente ya puede trabajar.

## Antes de empezar

- **Escoge un flujo.** El que más se usa o el que sigue en el plan. El sistema se hace para ese flujo, y crece con el siguiente.
- **Si son un equipo, dale su lugar.** Es trabajo de Diseño y de Ingeniería, así que entra al [Mapeo de Oportunidades](#/plantillas/opportunity-solution-tree) como cualquier iniciativa.
- **Escriban en [La mesa](#/plantillas/la-mesa) quién vota qué.** Los renglones que hacen falta están en [Quién hace qué](#/sistema-de-diseno/quien-hace-que:lo-que-se-anota-en-la-mesa).

## Paso 1 · Escribe diez decisiones

Si ya hay producto, salen de lo que corriges seguido. Si no, contesta estas:

| Tema | La pregunta |
| --- | --- |
| Acción principal | ¿Cuántas puede haber en una pantalla y cómo se distingue? |
| Peligro | ¿Qué acciones no se pueden deshacer y cómo se avisa? |
| Jerarquía | ¿Cuántos tamaños de letra hay y para qué es cada uno? |
| Espacio | ¿Cuánto hay entre cosas que van juntas, y cuánto entre las que no? |
| Formularios | ¿Dónde va la etiqueta, cuándo se valida y cómo se ve un error? |
| Vacío, carga y error | ¿Qué ve la persona en cada uno y qué puede hacer desde ahí? |
| Listas | ¿Cuándo es tabla y cuándo son tarjetas? |
| Dinero, números y fechas | ¿Cómo se escriben, con cuántos decimales? |
| Celular | ¿Qué cambia de lugar y qué se quita? |
| Textos | ¿De tú o de usted? ¿Con qué empieza un botón? |

Cada una se escribe con sus [cuatro partes](#/sistema-de-diseno/como-se-escribe-una-decision:las-cuatro-partes-de-una-regla). Si no sabes el porqué de alguna, anótalo así y sigue: ya sabes qué hay que averiguar.

**Quién:** PD las escribe y las vota. EM dice si alguna no se puede construir como está.

## Paso 2 · Escoge una librería base

Una librería de componentes ya trae resuelto el teclado, el lector de pantalla y los estados de un botón o de un menú. Hacerlos desde cero casi nunca conviene en un equipo chico.

Para escoger, revisen cinco cosas:

- Funciona con la tecnología de su producto.
- Es accesible y lo documenta.
- Deja cambiar colores, espacios y letra desde un solo lugar.
- Su documentación es pública, así que un agente la puede leer.
- Alguien la mantiene: hubo cambios en los últimos meses.

Con la librería también adoptas su forma de nombrar. Lo que ya trae nombre se queda como viene (`variant`, `size`). Lo que significa algo en tu producto lo nombras tú (`adeudo`, `pagado`).

**Quién:** la vota EM, y consulta a PD.

## Paso 3 · Ponle nombre a los valores

Primero la paleta y luego los papeles, como está en [Las cuatro capas](#/sistema-de-diseno/las-cuatro-capas:valores). Para un flujo alcanza con pocos. Como punto de partida:

- Una acción principal, un peligro, un éxito y un aviso.
- Tres colores de texto: normal, secundario y sobre color.
- Cuatro tamaños de letra.
- Cinco espacios.

Van en un solo archivo, y de ahí salen los del código y los de Figma. Revisa el contraste de cada texto sobre su fondo antes de seguir: es más barato aquí que en veinte pantallas.

**Quién:** PD los decide. Un agente puede armar el archivo y revisar el contraste solo.

## Paso 4 · Haz seis componentes completos

Los que más se repiten en tu flujo. Casi siempre son el botón, el campo de texto, el selector, el renglón o la tarjeta de una lista, el aviso y la ventana.

Completo quiere decir que nace con cinco cosas:

1. El componente, con sus variantes y sus estados.
2. Sus estilos, solo con valores que tienen nombre.
3. Su [ficha](#/sistema-de-diseno/las-cuatro-capas:intencion): para qué es, cuándo sí y cuándo no.
4. Sus pruebas.
5. Su lugar en el índice, para que un agente lo encuentre.

Haz el primero con calma y a mano. Del primero sale una plantilla, el segundo la pone a prueba, y los demás ya nacen de ella. Así ninguno queda sin ficha "para después".

**Quién:** PD y quien programa, juntos. Desde el tercero, un agente los puede preparar con la plantilla, y PD vota cada uno.

## Paso 5 · Escribe las instrucciones de tu agente

Van en el archivo que tu herramienta lee al empezar, como `CLAUDE.md` o `AGENTS.md`. Para copiar:

```markdown
# Cómo trabajar con nuestro sistema de diseño

1. Antes de crear algo, búscalo en [carpeta de componentes]. Si existe, úsalo.
2. Lee la ficha del componente antes de usarlo.
3. Usa solo valores con nombre, de [archivo]. Si falta uno, detente y propónmelo.
4. Un componente nuevo sale de la plantilla [ruta] y lleva el voto de [nombre].
5. Las reglas están en [archivo]. Si una no alcanza para tu caso, dilo y no la estires.
6. Al terminar, corre [revisión] y dime qué se salió, dónde y por qué.
```

## Paso 6 · Pruébalo en una pantalla real

Pídele al agente la siguiente pantalla del flujo y cuenta tres cosas:

- Cuántos valores escribió a mano.
- Cuántos componentes inventó, aunque ya hubiera uno.
- Cuántas veces lo tuviste que corregir, y en qué.

Lo que corrijas dos veces se vuelve regla. Si salió casi bien, sigue con otra pantalla. Si salió mal, revisa qué [capa](#/sistema-de-diseno/las-cuatro-capas) faltó antes de escribir más instrucciones.

## Lo que suele salir mal

- **Querer cuarenta componentes antes de la primera pantalla.** Los que nadie usa también se mantienen.
- **Copiar el sistema de una empresa grande.** Trae respuestas a problemas que todavía no tienes.
- **Escribir las reglas y no decirle al agente dónde están.** Si no las lee al empezar, no existen para él.

## Qué sigue

Con el siguiente flujo, vuelve al paso 1 y agrega solo lo que falte. Cuando el sistema cubra lo que más se usa, prende la [revisión en cada cambio](#/sistema-de-diseno/revisar-y-corregir).
