# 8 · Mecanismos de Validación y Control

*Sección de [Marco de Desarrollo](#/desarrollo)*

Entre una D y la siguiente hay un control. Si no se cumple, la iniciativa no avanza:

- **Control D1 → D2:** no se diseña nada sin evidencia. La intuición sola no alcanza para gastar recursos de diseño e ingeniería.
- **Control D2 → D3:** no se programa nada sin haber pasado el Kick-off y el Product Jam. El Kick-off requiere que los cuatro artefactos de D2 estén publicados: Product Design Brief (con apuestas firmadas), Reporte de Hallazgos (del research que validó las apuestas), RFC y Product Design Spec. Van en orden: el Brief firmado dispara el research, el Reporte publicado dispara el Spec, y el Spec y el RFC se aprueban en el Kick-off.
    - **Con baja incertidumbre (D2 ligero):** el Kick-off requiere solo dos artefactos, el RFC y el Product Design Spec. No hay Brief ni Reporte de Hallazgos porque no hay apuestas que validar. Ver [La Bifurcación](#/desarrollo/la-bifurcacion-discovery-vs-delivery).
- **Control D3 → D4 (Design Review doble):**
    - **Checkpoint 1, a mitad del Sprint:** PD revisa lo construido contra el diseño aprobado. Las desviaciones se corrigen antes de continuar.
    - **Checkpoint 2, al cierre de D3:** es el gate de salida. Si el diseño no está respetado, el feature no entra a Deploy.
- **Control D4 → D5:** lanzar no cierra el proyecto. Está "Done" cuando se resuelve el JTBD y los datos lo confirman en Deliver.

## Revisión Cruzada (Asincrónica)

Antes de formalizar una solución, EM y PD revisan la propuesta del otro de forma asincrónica. El diseño tiene que ser viable técnicamente, y la solución técnica tiene que respetar los estándares de usabilidad.

## Kick-off (D2 → D3)

Es una sesión de 1 día. PM presenta el contexto del PRD, PD las apuestas del Brief y el veredicto del Reporte de Hallazgos, EM el RFC con la propuesta técnica, y PD cierra con el Design Spec: la solución final y los flujos de usuario. Ingeniería calcula el esfuerzo y define el plan de desarrollo. En un D2 ligero, PD presenta directo el Design Spec.

**Entregable:** Initiative Spec actualizado + board de ingeniería con todas las acciones definidas.

*Ejemplo: El equipo se reúne para el Kick-off del módulo de presupuestos. PM recuerda el problema del PRD. PD presenta las apuestas del Design Brief y el veredicto del Reporte: tres apuestas pasaron, una pivotó. EM presenta el RFC con el modelo de datos. PD muestra el Design Spec con la solución final. El equipo estima 2 Sprints y crea las tareas en la herramienta de gestión. La iniciativa queda lista para entrar a D3.*

## Product Jam (Gate D3)

Es una sesión de 1 día donde PD le presenta los diseños finales a ingeniería, para que el desarrollo arranque alineado con el diseño aprobado. Con ella se confirma la entrada a D3.

**Entregable:** Plan de release confirmado y cualquier ajuste de alcance documentado antes de que empiece el *Dev Cycle*.

*Ejemplo: Dos semanas después del Kick-off, PD muestra los diseños finales del módulo de presupuestos. El equipo detecta que un flujo de edición necesita un endpoint adicional no contemplado en el RFC. Se ajusta el plan y se documenta el cambio antes de que cualquier dev escriba una línea de código.*
