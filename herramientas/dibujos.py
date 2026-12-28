"""Saca cada dibujo suelto como su propio archivo, en assets/dibujos/ (SVG), con su índice.

Uso:  python3 herramientas/dibujos.py

Todos miden 140 por 140 y llevan la misma línea de 4.2, así que se pueden poner juntos sin que uno pese
más que otro. De menos de 40 px, usa los de línea gruesa: `python3 herramientas/dibujos.py --linea 6 carpeta`.

adornos/ trae además lo que se repite: el azulejo, los cuadros del mantel, las ondas y el mantelito, que
sirve de marco con `border-image: url(mantelito.svg) 44 round`.

Para agregar uno, dibuja la pieza en piezas.py y apúntala aquí: nombre, para qué sirve, cómo se llama,
y cuánto se escala y se mueve para quedar centrada.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from piezas import Piezas, COLOR, T, caja, n1
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "dibujos")

DIBUJOS = {
    "simbolos": [  # Los símbolos de las tres partes, la base y el taco completo
        ("cabeza", "Cabeza, el Motor de Evidencia. Siempre azul", lambda f: f.cabeza(), 1.07, 0.5, 0.4),
        ("tripa", "Tripa, el Marco de Desarrollo. Siempre ámbar", lambda f: f.tripa(), 1.23, 0, 0),
        ("corazon", "Corazón, los Manuales de Oficio. Siempre rosa", lambda f: f.corazon(), 1.13, 0, 0.5),
        ("tortilla", "La base compartida", lambda f: f.tortilla(), 1.18, 0, 0),
        ("taco", "Las tres partes juntas. Es el logo", lambda f: f.taco(), 0.86, -1.1, -5.6),
    ],
    "trabajo": [  # Cosas del trabajo
        ("lupa", "Buscar, investigar", lambda f: f.lupa(), 1.11, -3.5, -3.5),
        ("foco", "Una idea", lambda f: f.foco(), 0.96, 0, 6.8),
        ("matraz", "Un experimento", lambda f: f.matraz(), 1.08, 0, 0.9),
        ("cohete", "Lanzar", lambda f: f.cohete(), 0.89, 0, -1.8),
        ("diana", "Una meta", lambda f: f.diana(), 1.05, -8.4, 8.4),
        ("brujula", "Dirección, visión", lambda f: f.brujula(), 1.18, 0, 0),
        ("mapa", "Una guía, un recorrido", lambda f: f.mapa(), 1.05, 0, 0),
        ("alfiler", "Un lugar en el mapa", lambda f: f.alfiler(), 1.49, 0, 11.9),
        ("senal", "Escoger un camino", lambda f: f.senal(), 1.08, 0, -8.8),
        ("puerta", "Una decisión que se puede deshacer", lambda f: f.puerta(), 0.95, 0, 0.9),
        ("sirena", "Una urgencia", lambda f: f.sirena(), 1.03, 0, 4.4),
        ("herramientas", "Construir, mantener", lambda f: f.herramientas(), 1.24, 5.1, 4.4),
        ("llave", "Ajustar", lambda f: f.llave(), 1.07, 0.2, 2.9),
        ("desarmador", "Arreglar", lambda f: f.desarmador(), 1.07, 0, 1.1),
        ("balanza", "Comparar, priorizar", lambda f: f.balanza(), 0.84, 0, -4.2),
        ("hoja", "Un documento", lambda f: f.hoja(), 1.29, 0, 0),
        ("libreta", "Notas de campo, un registro", lambda f: f.libreta(), 1.27, 5, 0),
        ("tablilla", "Una lista de revisión", lambda f: (f.tablilla(), f.linea("M-20 -14l3.5 4L-10 -18M-20 4l3.5 4L-10 0", f.g * .8, "#4479b3", "round"), f.linea("M-2 -14H20M-2 4H20M-20 22H20", f.g * .8, "#dccdb6", "round")), 1.12, 0, 4.4),
        ("comanda", "Un pedido que llega", lambda f: f.comanda(), 1.26, 0, 1.4),
        ("nota", "Una nota adhesiva", lambda f: f.nota(64, 60), 1.74, 0, 0),
        ("libro", "Un manual", lambda f: f.libro(), 1.4, 0, 56),
        ("carpeta", "Un proyecto", lambda f: f.carpeta(), 1.13, 0, 6.8),
        ("archivero", "Un catálogo", lambda f: f.archivero(), 1.02, 0, 0),
        ("burbuja", "Lo que alguien dijo", lambda f: f.burbuja(renglones=2), 1.35, 0, -10.9),
        ("reloj", "Tiempo", lambda f: f.reloj(), 1.15, 0, 8.4),
        ("palomita", "Aprobado, listo", lambda f: f.palomita(), 1.39, -1.5, 3),
        ("tache", "Rechazado, fuera", lambda f: f.tache(), 1.54, 0.4, 0),
        ("tachuela", "Fijar algo", lambda f: f.tachuela(), 2.4, 0, 0),
        ("semaforo", "Un umbral", lambda f: f.semaforo(), 1, 0, 2),
        ("embudo", "Filtrar", lambda f: f.embudo(), 1.15, 0, 1.8),
        ("bote", "Descartar", lambda f: f.bote(), 1.02, 0, 3.5),
        ("bolita", "Un papel que se tiró", lambda f: f.bolita(), 1.4, -3, 0),
        ("eslabon", "Una dependencia", lambda f: f.eslabon(), 1.18, 0, 0),
        ("barras", "Un dato", lambda f: f.barras(), 0.95, 0, 0),
        ("lapiz", "Escribir", lambda f: f.lapiz(), 1.13, 0, 0.2),
        ("pincel", "Diseñar", lambda f: f.pincel(), 1, 0, 0.5),
        ("regla", "Medir", lambda f: f.regla(), 1.02, 0, 0),
        ("muestrario", "Colores y tokens", lambda f: f.muestrario(), 0.89, 0, -1.6),
        ("ventana", "Una pantalla", lambda f: f.ventana(), 1.08, 0, 0),
        ("boton", "Un componente", lambda f: f.boton(), 1.6, 0, 0),
        ("cursor", "Una interacción", lambda f: f.cursor(), 2.13, -7.5, -5.6),
        ("laptop", "Trabajo en computadora", lambda f: f.laptop(), 0.97, 0, 5.1),
        ("agente", "Un agente de IA", lambda f: f.agente(), 1.8, 0, 0),
        ("cuadro", "Una imagen", lambda f: f.cuadro(), 1.27, 0, 0),
        ("cascada", "De la visión a la tarea", lambda f: f.cascada(), 0.94, 0, -3.9),
        ("puesto", "Un mercado, el ejemplo del sitio", lambda f: f.puesto(), 0.59, 0, 50),
    ],
    "gente": [  # Ocho personas, para que nunca salga la misma cara
        ("lupe", "Trenzas y blusa rosa", lambda f: f.gente('lupe'), 1.08, 0, 61.8),
        ("memo", "Bigote y camisa azul", lambda f: f.gente('memo'), 1.08, 0, 61.8),
        ("ines", "Chongo y suéter ámbar", lambda f: f.gente('ines'), 1.08, 0, 61.8),
        ("beto", "Gorra y playera turquesa", lambda f: f.gente('beto'), 1.08, 0, 61.8),
        ("sol", "Chinos y playera amarilla", lambda f: f.gente('sol'), 1.08, 0, 61.8),
        ("raul", "Canas, lentes y camisa verde", lambda f: f.gente('raul'), 1.08, 0, 61.8),
        ("nadia", "Melena y blusa azul claro", lambda f: f.gente('nadia'), 1.08, 0, 61.8),
        ("teo", "Barba y playera roja", lambda f: f.gente('teo'), 1.08, 0, 61.8),
    ],
    "cocina": [  # La cocina, de lado
        ("chile", "Chile", lambda f: f.chile(), 1.07, 5, 4.8),
        ("limon", "Limón", lambda f: f.limon(), 1.35, 0, 0),
        ("gajo", "Gajo de limón", lambda f: f.gajo(), 1.35, 0, 0.8),
        ("aguacate", "Aguacate", lambda f: f.aguacate(), 1.11, 0, 1.1),
        ("elote", "Elote", lambda f: f.elote(), 1, 0, -1),
        ("cebollita", "Cebollita", lambda f: f.cebollita(), 0.96, 0.2, 3.1),
        ("rabano", "Rábano", lambda f: f.rabano(), 1.02, 0, -4.6),
        ("nopal", "Nopal", lambda f: f.nopal(), 0.98, -1.4, 0.2),
        ("cilantro", "Cilantro", lambda f: f.cilantro(), 1.57, 2.9, 5.4),
        ("frijol", "Frijol", lambda f: f.frijol(), 2.4, -2.6, 3.2),
        ("grano", "Grano de maíz", lambda f: f.grano(), 2.4, 0, -0.9),
        ("totopo", "Totopo", lambda f: f.totopo(), 1.83, 0, 5.4),
        ("jarrito", "Jarrito", lambda f: f.jarrito(), 1.1, -12.2, -0.6),
        ("molcajete", "Molcajete", lambda f: f.molcajete(), 0.98, 0, 1.2),
        ("cazuela", "Cazuela", lambda f: f.cazuela(), 0.82, 0, -3.4),
        ("tortillero", "Tortillero", lambda f: f.tortillero(), 1.05, 0, -8.4),
        ("salsa", "Botella de salsa", lambda f: f.salsa(), 1.05, 0, 2.5),
        ("concha", "Concha", lambda f: f.concha(), 1.14, 0, 2.6),
        ("gota", "Gota", lambda f: f.gota(), 2.26, 0, 2),
    ],
    "mesa": [  # Lo que va en la mesa y en la barra, visto desde arriba
        ("silla", "Un lugar en la mesa", lambda f: f.silla(), 0.9, 0, 5.9),
        ("plato", "Un plato vacío", lambda f: f.plato(), 0.95, 0, 0),
        ("tacos-de-cabeza", "El plato de Cabeza", lambda f: f.tacos('cabeza', 'azul'), 0.89, 0, 0),
        ("tacos-de-tripa", "El plato de Tripa", lambda f: f.tacos('tripa', 'ambar'), 0.89, 0, 0),
        ("tacos-de-corazon", "El plato de Corazón", lambda f: f.tacos('corazon', 'rosa'), 0.89, 0, 0),
        ("taquito-de-cabeza", "Un taco de Cabeza", lambda f: f.taquito('cabeza'), 1.23, 0, 0),
        ("taquito-de-tripa", "Un taco de Tripa", lambda f: f.taquito('tripa'), 1.23, 0, 0),
        ("taquito-de-corazon", "Un taco de Corazón", lambda f: f.taquito('corazon'), 1.23, 0, 0),
        ("canasta", "Las tortillas, en su canasta", lambda f: f.canasta(), 0.91, 0, 0),
        ("molcajete-de-arriba", "Molcajete con salsa", lambda f: f.molca(), 0.9, -3.4, 4.5),
        ("salsera", "Salsa con cuchara", lambda f: f.salsera(), 1.08, -0.8, 2.8),
        ("cafe", "Café de olla", lambda f: f.cafe(), 1.26, -8.8, 0),
        ("agua", "Agua fresca", lambda f: f.agua(), 1.25, -4.6, 9.1),
        ("compu", "El lugar de un agente", lambda f: f.compu(), 0.85, 0, -1.8),
        ("telefono", "Un dato a la mano", lambda f: f.telefono(), 1.08, 0, 0),
        ("servilletero", "Servilletas", lambda f: f.servilletero(), 1.17, 0, 4.1),
        ("salero", "Salero", lambda f: f.salero(), 2.4, 0, 0),
        ("cuchara", "Cuchara", lambda f: f.cuchara(), 1.32, 0, 37),
        ("pinzas", "Pinzas", lambda f: f.pinzas(), 1.06, 0, 9.1),
        ("corcholata", "Corcholata", lambda f: f.corcholata(), 2.4, 0, 0),
        ("rodaja", "Rodaja de pepino", lambda f: f.rodaja(), 2.4, 0, 0),
        ("aro-de-cebolla", "Cebolla morada", lambda f: f.aro_cebolla(), 2.4, 0, 0),
        ("charola", "Charola de la barra", lambda f: f.charola(), 0.56, 0, 0),
    ],
    "adornos": [  # Adornos
        ("flor", "Flor bordada, para las esquinas", lambda f: f.flor(), 1.42, 0, 0),
        ("hojita", "Hoja", lambda f: f.hojita(), 2.18, 0, 2.1),
    ],
}

def svg(f, w, h, titulo, medida=""): return f'<svg xmlns="http://www.w3.org/2000/svg"{medida} viewBox="0 0 {w} {h}" role="img" aria-label="{titulo}">\n' + "\n".join(f.o) + "\n</svg>\n"
def escribe(ruta, t):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, "w", encoding="utf8") as h: h.write(t)

SOLOS = ("tachuela", "frijol", "grano", "gota", "hojita", "totopo", "salero")     # en las escenas son chiquitos; aquí van grandes, con más brillo y más sombra

# ---------------------------------------------------------------- Lo que se repite
def azulejo(f):
    """Dos azulejos de talavera, uno con flor blanca y otro con flor amarilla. Se repite a los cuatro lados."""
    for i, c in enumerate(("#fffdf8", COLOR["yema"][0])):
        f.mancha(f"M{i * 60} 0h60v60h-60Z", COLOR["azul"][0])
        for j in range(4): f.o.append(f'<ellipse cx="{30 + i * 60}" cy="19" rx="6" ry="10" fill="{c}" transform="rotate({j * 90} {30 + i * 60} 30)"/>')
        f.punto(30 + i * 60, 30, 4.5, COLOR["rosa"][0])
    f.linea("M0 0V60M60 0V60M120 0V60M0 0H120M0 60H120", 3.2)
def cuadros(color):
    """El mantel de cuadros. Se repite a los cuatro lados."""
    def d(f):
        f.mancha("M0 0H48V48H0Z", "#fffdf8"); c = COLOR[color][0]
        for a in ("M0 0H24V48H0Z", "M0 0H48V24H0Z"): f.o.append(f'<path d="{a}" fill="{c}" fill-opacity=".62"/>')
    return d
def ondas(f):
    """La orilla de ondas con sus puntadas. Se repite hacia los lados."""
    f.o.append(f'<path d="M-24 -4V24{"q12 13 24 0" * 5}V-4Z" fill="{COLOR["crema"][0]}" stroke="{T}" stroke-width="3.2" stroke-linejoin="round"/>')
    for i, c in enumerate(("rosa", "azul", "ambar")): f.punto(12 + 24 * i, 13, 2.4, COLOR[c][0])
def mantelito(f):
    """El marco de los gráficos, listo para usarse como border-image con cortes de 44."""
    W = 44 * 2 + 57 * 2; a, r, px, o = 9, 16, 19, 6.5; n = round((W - 2 * a - 2 * r) / px); px = (W - 2 * a - 2 * r) / n; b = W - a; e = f"A{r * .76:.1f} {r * .76:.1f} 0 0 1 "
    d = f"M{a + r} {a}" + f"q{px / 2:.2f} {-o} {px:.2f} 0" * n + f"{e}{b} {a + r}" + f"q{o} {px / 2:.2f} 0 {px:.2f}" * n + f"{e}{b - r} {b}" + f"q{-px / 2:.2f} {o} {-px:.2f} 0" * n + f"{e}{a} {b - r}" + f"q{-o} {-px / 2:.2f} 0 {-px:.2f}" * n + f"{e}{a + r} {a}Z"
    f.o.append(f'<path d="{d}" fill="{COLOR["crema"][0]}" stroke="{T}" stroke-width="3.2" stroke-linejoin="round"/><path d="{caja(26, 26, W - 52, W - 52, 12, 0)}" fill="#f2efe8" stroke="{T}" stroke-width="3.2"/>')
    for i in range(1, n):
        c = COLOR[("rosa", "azul", "ambar")[i % 3]][0]; p = a + r + i * px
        for x, y in ((p, 16), (p, W - 16), (16, p), (W - 16, p)): f.punto(x, y, 1.9, c)
    for x, y, c in ((26, 26, "azul"), (W - 26, 26, "rosa"), (W - 26, W - 26, "azul"), (26, W - 26, "rosa")):
        with f.en(x, y, 1, 22): f.flor(c, 6, 16)                      # cabe completa en el corte de la esquina
    return W
REPITEN = {  # nombre: (para qué, quién lo dibuja, ancho, alto)
    "azulejo": ("Azulejo de talavera. Se repite a los cuatro lados", azulejo, 120, 60),
    "cuadros-azul": ("Mantel de cuadros azul. Se repite a los cuatro lados", cuadros("azul-c"), 48, 48),
    "cuadros-ambar": ("Mantel de cuadros ámbar. Se repite a los cuatro lados", cuadros("ambar-c"), 48, 48),
    "cuadros-rosa": ("Mantel de cuadros rosa. Se repite a los cuatro lados", cuadros("rosa-c"), 48, 48),
    "ondas": ("Orilla de ondas con puntadas. Se repite hacia los lados", ondas, 72, 36),
    "mantelito": ("Marco de los gráficos. Va como border-image, con cortes de 44", mantelito, 202, 202),
}

if __name__ == "__main__":
    a = sys.argv[1:]; g = 4.2
    if "--linea" in a: i = a.index("--linea"); g = float(a[i + 1]); del a[i:i + 2]
    indice = []
    for grupo, lista in DIBUJOS.items():
        for n, uso, dibuja, k, x, y in lista:
            if a and n not in a: continue
            f = Piezas(); f.g = g; f.m = 1.8 if n in SOLOS else 1
            with f.en(70 + x, 70 + y, k): dibuja(f)
            escribe(os.path.join(RAIZ, grupo, n + ("-gruesa" if g != 4.2 else "") + ".svg"), svg(f, 140, 140, uso)); indice.append({"grupo": grupo, "nombre": n, "uso": uso})
    for n, (uso, dibuja, w, h) in REPITEN.items():
        if a and n not in a: continue
        f = Piezas(); f.g = 3.2; dibuja(f); escribe(os.path.join(RAIZ, "adornos", n + ".svg"), svg(f, w, h, uso, f' width="{w}" height="{h}"')); indice.append({"grupo": "adornos", "nombre": n, "uso": uso, "mide": [w, h]})
    if not a: escribe(os.path.join(RAIZ, "indice.json"), json.dumps(indice, ensure_ascii=False, indent=1) + "\n")
    print(len(indice), "dibujos en assets/dibujos")
