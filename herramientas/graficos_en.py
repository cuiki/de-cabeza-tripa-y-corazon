"""Los mismos gráficos, en inglés, para las páginas de content/en/. Salen en assets/graficos/en/.

Uso:  python3 herramientas/graficos_en.py

Usa las funciones de graficos.py y graficos_marco.py. Para traducir otro gráfico, suma su función a
HECHOS y sus textos a EN, tal como están escritos en español. Al final dice qué texto faltó.
"""
import os
import graficos as G
import graficos_marco as M

HECHOS = (M.partes, M.g3, G.celula, G.pinza, M.g2, M.g1, M.mesa, M.cierre)
EN = {
    # las partes del sistema
    "Las partes del sistema": "The parts of the system", "Las partes\ndel sistema": "The parts of\nthe system",
    "Cabeza": "Head", "Motor de Evidencia": "Evidence Engine", "Cómo se decide qué vale la pena construir": "How to decide what's worth building",
    "Tripa": "Guts", "Marco de Desarrollo": "Development Framework", "Cómo se construye en equipo, de la idea al resultado": "How to build as a team, from idea to outcome",
    "Corazón": "Heart", "Manuales de Oficio": "Craft Playbooks", "Cómo trabaja y crece cada disciplina": "How each discipline works and grows",
    "Base compartida": "Shared foundation", "Personas y agentes": "People and agents", "La mesa": "The table", "Sistema de diseño": "Design system",
    "la tortilla: lo que usan las tres": "the tortilla: what all three use", "la tortilla: lo que\nusan las tres": "the tortilla: what\nall three use",
    # el método científico
    "El método científico": "The scientific method", "El método\ncientífico": "The scientific\nmethod", "El mismo ciclo": "The same cycle",
    "Observar": "Observe", "lo que pasa de verdad": "what really happens", "Escribir una hipótesis": "Write a hypothesis", "de forma que se pueda probar": "so that it can be tested",
    "Hipótesis": "Hypothesis", "escrita para poder probarla": "written so you can test it", "Probar": "Test", "contra la realidad": "against reality", "Aprender": "Learn", "y volver a empezar": "and start over",
    "Investigación": "Research", "Evidencia lo usa para saber qué construir.": "Evidence uses it to know what to build.", "X-Workflow": "X-Workflow", "Ingeniería lo usa para construir bien.": "Engineering uses it to build well.",
    "Diseño científico": "Scientific design", "Diseño lo usa para equilibrar lo que debería ser con lo que es.": "Design uses it to balance what should be with what is.",
    # la célula fractal
    "La célula fractal": "The fractal cell", "Lo que comparten todas": "What they all share", "Evidencia": "Evidence", "lo que sabemos": "what we know", "Estrategia": "Strategy", "NSM y resultados": "NSM and outcomes",
    "Producto": "Product", "Diseño": "Design", "Ingeniería": "Engineering", "Gremio de Producto": "Product guild", "Gremio de Diseño": "Design guild", "Gremio de Ingeniería": "Engineering guild",
    "Gremio de\nProducto": "Product\nguild", "Gremio de\nDiseño": "Design\nguild", "Gremio de\nIngeniería": "Engineering\nguild",
    "Célula A": "Cell A", "mueve el resultado 1": "moves outcome 1", "Célula B": "Cell B", "mueve el resultado 2": "moves outcome 2", "Otra célula": "Another cell", "mismo sistema, otro resultado": "same system, other outcome", "otro resultado": "another outcome",
    # las tres piezas
    "Las tres piezas": "The three pieces", "Cabeza, Tripa y Corazón": "Head, Guts & Heart", "Cómo se decide y quién vota.": "How to decide, and who makes the call.", "Fiel": "Fiel", "Qué se decidió, quién y por qué.": "What was decided, by whom and why.",
    "Ephemeris": "Ephemeris", "Qué pasó, junto a lo que se había planeado.": "What happened, next to what was planned.", "el plan y el voto": "the plan and the call", "el contexto para todos": "context for everyone", "la deriva regresa como evidencia": "drift comes back as evidence",
    # el voto completo
    "Un voto completo": "A complete call", "Un voto\ncompleto": "A complete\ncall", "Voto": "The call", "Avisar por mensaje a los comerciantes con más de 30 días de adeudo": "Send a message to vendors who are more than 30 days behind",
    "En qué se apoya": "What it's based on", "9 de 12 administradores ya mandan ese aviso a mano. Entrevistas de marzo, confirmado.": "9 of 12 managers already send that message by hand. March interviews, confirmed.", "Lo puede preparar un agente": "An agent can prepare it",
    "A qué compromete": "What it commits us to", "Contestar las dudas que lleguen por ese canal. Se apaga desde configuración el mismo día.": "Answering the questions that come in through that channel. It can be switched off the same day.", "Lo escribes tú": "You write it",
    "A quién afecta": "Who it affects", "Los comerciantes con adeudo. Soporte habló con cinco.": "Vendors who are behind. Support talked with five of them.", "Vota": "Whose call", "Laura, PM · 14 de abril": "Laura, PM · April 14",
    # ¿solo o con voto?
    "¿Solo o con voto?": "Solo, or a call?", "¿Solo o\ncon voto?": "Solo,\nor a call?", "Un trabajo nuevo": "A new job", "¿Se puede deshacer hoy mismo?": "Can it be undone today?", "Si sale mal, ¿afecta a poca gente?": "If it goes wrong, does it affect few people?",
    "¿Hay una regla escrita para saber si quedó bien?": "Is there a written rule to tell if it came out right?", "sí": "yes", "no": "no", "Solo": "Solo", "Lo hace el agente. Revisas una muestra después.": "The agent does it. You review a sample later.",
    "Lo hace el agente y deja registro. Revisas una muestra después.": "The agent does it and leaves a record. You review a sample later.", "Con voto": "Needs a call", "El agente lo prepara completo, con opciones. Decide una persona, con su nombre.": "The agent prepares all of it, with options. A person decides, with their name on it.",
    "El agente lo prepara completo.": "The agent prepares all of it.", "Decide una persona, con su nombre.": "A person decides, with their name on it.", "Si toca dinero, datos personales o algo legal": "If it's money, personal data or the law", "Si toca dinero, datos\npersonales o algo legal": "If it's about money,\npersonal data or the law",
    # la mesa
    "¿Qué es la mesa?": "What's the table?", "¿Qué es\nla mesa?": "What's\nthe table?", "La hoja": "The sheet", "Quién está": "Who's here", "personas y agentes": "people and agents", "Quién decide cada tema": "Who decides each topic", "una sola persona, con nombre": "one person, with a name",
    "Qué hace un agente solo": "What an agent does solo", "sin preguntarle a nadie": "without asking anyone", "Antes de empezar": "Before you start", "El equipo llena la hoja.": "The team fills in the sheet.", "Todos los días": "Every day", "El agente la lee y sabe qué puede hacer solo.": "The agent reads it and knows what it can do solo.",
    "Si hay que decidir": "If there's a decision to make", "El agente se detiene y le toca a quien dice la hoja.": "The agent stops, and it's up to the person on the sheet.", "Al cerrar el ciclo": "At the end of the cycle", "Se corrige con lo que se aprendió.": "You update it with what you learned.",
    # el cierre de la portada
    "Cabeza, Tripa\ny Corazón": "Head, Guts\n& Heart", "Cómo se decide y quién decide": "How to decide, and who decides", "Recuerda qué se decidió,\nquién y por qué": "Remembers what was\ndecided, by whom and why", "Enseña qué pasó, junto\na lo que se planeó": "Shows what happened,\nnext to the plan",
    "lo que se\ndecidió": "what was\ndecided", "el plan": "the plan", "lo que se\naprendió": "what was\nlearned",
}

if __name__ == "__main__":
    G.EN.update(EN); G.SALE["carpeta"] = "graficos/en"; os.makedirs(os.path.join(G.RAIZ, "graficos", "en"), exist_ok=True)
    for f in HECHOS: f()
    print(len(os.listdir(os.path.join(G.RAIZ, "graficos", "en"))), "archivos en assets/graficos/en")
    if G.FALTA: print("Sin traducir:", *sorted(G.FALTA), sep="\n  ")
