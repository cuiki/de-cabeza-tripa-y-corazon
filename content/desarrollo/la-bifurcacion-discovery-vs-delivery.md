# 4 · La Bifurcación: Discovery vs. Delivery

*Sección de [Marco de Desarrollo](#/desarrollo)*

Una iniciativa entra a un carril u otro según su **nivel de incertidumbre**:

- **Alta incertidumbre** (no sabemos bien el problema o la solución) → la iniciativa entra a **Discovery** primero.
- **Baja incertidumbre** (ya hay evidencia suficiente: tickets, datos, solicitudes validadas) → la iniciativa entra directo al **backlog de Delivery** con un **D2 ligero**.

```mermaid
flowchart LR
    I["Nueva iniciativa"] --> Q{"¿Nivel de incertidumbre?"}
    Q -->|Alta| DISC["Discovery · descubrir problema y solución"]
    Q -->|Baja| LIG["D2 ligero · RFC y Design Spec"]
    DISC --> DEL["Delivery · construir"]
    LIG --> DEL
    DEL --> P["Producción"]
    class DISC acento;
    class DEL firme;
```

Que algo se pueda construir en una tarde no baja la incertidumbre. El carril depende de lo que sabes del problema, aunque producirlo sea barato.

**Qué es el D2 ligero.** Si la incertidumbre es baja no hay apuestas que validar, así que no se escribe Product Design Brief ni se hace research. Sí hacen falta el [RFC](#/plantillas/rfc) y el [Product Design Spec](#/plantillas/product-design-spec), aprobados en el Kick-off. Se omite la investigación, pero la solución sí se define.

El PM decide el carril de cada iniciativa durante el Opportunity Mapping y lo anota en el campo "Carril" de su Initiative Spec. La decisión puede cambiar: si durante Delivery aparece mucha incertidumbre nueva, la iniciativa regresa a Discovery.

En la herramienta de gestión conviene tener un board para Discovery y otro para Delivery, los dos dentro de una carpeta "Product".
