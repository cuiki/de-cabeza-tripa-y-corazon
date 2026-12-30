"""Dibuja las tres escenas vistas desde arriba, en assets/escenas/ (SVG), con el trazo de trazo.py.

Uso:  python3 herramientas/escenas.py

la-mesa-puesta   el sistema completo en una mesa: los tres platos de tacos (cabeza, tripa y corazón),
                 las tortillas (la base compartida), la comanda, el cuaderno (Fiel), las dos hojas
                 (Ephemeris) y un lugar para un agente. Abre Acerca.
un-lugar-en-la-mesa  la misma mesa con una silla recorrida y un plato limpio. Cierra la portada.
barra-de-salsas  los recursos en la barra: hojas, mapas, pinceles y fichas entre las salsas,
                 las cebollitas, los frijoles y los limones. Abre la página de Recursos.

No llevan texto, para que sirvan en cualquier idioma. Son fotos de la escena: el fondo es liso, del
color de la pared, y la página las recorta como necesite.
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from piezas import Piezas, COLOR, T, caja, n1, ovalo

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets"); PARED = {"azul": "#8aa9cb", "rosa": "#cf677d"}   # las paredes del sitio

class Escena(Piezas):
    g = 7
    def __init__(s, w, h, pared): super().__init__(); s.W, s.H, s.pared, s.r, s.k = w, h, pared, random.Random(7), 0
    def pon(s, x, y, que, k=1, giro=0, *a, **kw):
        with s.en(x, y, k, giro): getattr(s, que)(*a, **kw)
    def cae(s, d, c, dx=0, dy=14): s.o.append(f'<path transform="translate({dx} {dy})" d="{d}" fill="{c}"/>')     # la sombra que hace una cosa sobre la mesa
    def adentro(s, d, f):
        """Lo que dibuje f se ve solo dentro de d."""
        s.k += 1; i = f"escena-{s.W}-{s.k}"; s.o.append(f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">'); f(); s.o.append("</g>")
    def regados(s, w, h, d, n):
        """Puntos al azar que no se enciman, dentro de un rectángulo centrado."""
        o = []
        for _ in range(4000):
            p = (s.r.uniform(-w / 2, w / 2), s.r.uniform(-h / 2, h / 2))
            if all(math.dist(p, q) >= d for q in o): o.append(p)
            if len(o) == n: break
        return o
    def guarda(s, n):
        os.makedirs(os.path.join(RAIZ, "escenas"), exist_ok=True)
        with open(os.path.join(RAIZ, "escenas", n + ".svg"), "w", encoding="utf8") as f: f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.W} {s.H}">\n<rect width="{s.W}" height="{s.H}" fill="{PARED[s.pared]}"/>\n' + "\n".join(s.o) + "\n</svg>\n")

def feston(x, y, w, h, r, o, paso):
    """Un rectángulo con la orilla de ondas, como un mantel tejido."""
    nx, ny = round((w - 2 * r) / paso), round((h - 2 * r) / paso); px, py = (w - 2 * r) / nx, (h - 2 * r) / ny; X, Y = x + w, y + h
    e = f"A{r * .76:.1f} {r * .76:.1f} 0 0 1 "                         # en la esquina, una onda más grande
    return (f"M{x + r} {y}" + f"q{px / 2:.2f} {-o} {px:.2f} 0" * nx + f"{e}{X} {y + r}" + f"q{o} {py / 2:.2f} 0 {py:.2f}" * ny + f"{e}{X - r} {Y}"
            + f"q{-px / 2:.2f} {o} {-px:.2f} 0" * nx + f"{e}{x} {Y - r}" + f"q{-o} {-py / 2:.2f} 0 {-py:.2f}" * ny + f"{e}{x + r} {y}Z"), px, py

def la_mesa(libre=False):
    """Con libre, una silla queda recorrida y su lugar, con el plato limpio."""
    g = Escena(2000, 1010 if libre else 900, "azul"); X, Y, W, H = 246, 182, 1508, 536; sombra = "#6f8fb3"
    if libre: g.o.append('<g transform="translate(0 110)">')
    for x, y, a, c in ((560, 148, 0, "ambar"), (1000, 38, 14, "turquesa") if libre else (1000, 148, 0, "rosa"), (1440, 148, 0, "ambar"), (212, 450, -90, "rosa"), (1788, 450, 90, "rosa"), (560, 752, 180, "ambar"), (1000, 752, 180, "rosa") if libre else (1046, 782, 196, "turquesa"), (1440, 752, 180, "ambar")): g.pon(x, y, "silla", 1.62, a, c)
    d, px, py = feston(X, Y, W, H, 27, 16, 47); g.cae(d, sombra, 0, 20); g.pieza(d, "crema", luz=0, sombra={"largo": .36, "g": 16}); nx, ny = round((W - 54) / px), round((H - 54) / py)
    for i in range(nx + 1): [g.punto(X + 27 + i * px, y, 5, COLOR[("rosa", "azul", "ambar")[i % 3]][0]) for y in (Y + 16, Y + H - 16)]
    for i in range(1, ny): [g.punto(x, Y + 27 + i * py, 5, COLOR[("rosa", "azul", "ambar")[i % 3]][0]) for x in (X + 16, X + W - 16)]
    m = 34; D = caja(X + m, Y + m, W - 2 * m, H - 2 * m, 30, 0); g.mancha(D, "#fffdf8")
    def cuadros():
        for i in range(0, 32, 2): g.o.append(f'<path d="M{X + m + i * 48} {Y}h48v{H}h-48Z" fill="{COLOR["rosa-c"][0]}" fill-opacity=".62"/>')
        for i in range(0, 12, 2): g.o.append(f'<path d="M{X} {Y + m + i * 48}h{W}v48h{-W}Z" fill="{COLOR["rosa-c"][0]}" fill-opacity=".62"/>')
    g.adentro(D, cuadros); g.linea(D)
    def sobre(x, y, que, k, giro=0, *a, r=0, **kw):                     # las cosas redondas hacen sombra sobre el mantel
        if r: g.o.append(f'<ellipse cx="{x + 5}" cy="{y + 13}" rx="{r}" ry="{r}" fill="#d9929f" fill-opacity=".55"/>')
        g.pon(x, y, que, k, giro, *a, **kw)
    # los tres platos: cabeza, tripa y corazón
    sobre(560, 452, "tacos", 2.16, 0, "cabeza", "azul", r=139); sobre(1000, 482, "tacos", 2.16, 0, "tripa", "ambar", r=139); sobre(1440, 452, "tacos", 2.16, 0, "corazon", "rosa", r=139)
    # lo que comparten: las tortillas y la salsa
    sobre(780, 492, "canasta", 1.28, 0, r=84); sobre(1222, 486, "molca", 1.24, 0, "chile", 34, r=74); sobre(790, 306, "salsera", .92, 0, "ambar", "papel", "turquesa", 40, 6, r=46); sobre(876, 338, "salsera", .72, 0, "nopal", "papel", "turquesa", -36, 5, r=37)
    sobre(1206, 312, "plato", .9, 0, 60, "turquesa", r=55)
    for x, y, a in ((1185, 298, 20), (1229, 304, 60), (1203, 337, 0)): g.pon(x, y, "limon", .5, a)
    # un lugar por silla
    sobre(424, 292, "agua", .96, 0, "rosa", 30, r=36); g.pon(676, 288, "telefono", .98, 14); g.pon(552 if libre else 1006, 298 if libre else 300, "compu", .94 if libre else 1.02)
    if libre: sobre(1000, 302, "plato", .88, 0, 62, "turquesa", r=56)
    sobre(1330, 286, "agua", .96, 0, "yema", -30, r=36); g.pon(1534, 296, "servilletero", 1.06, -5)
    sobre(366, 440, "plato", 1.12, 0, 62, "turquesa", r=72); g.pon(366, 443, "taco", .7, -4); sobre(372, 594, "cafe", .92, 0, "cafe", 40, r=35); g.pon(352, 322, "salero", 1.1)
    g.pon(556, 640, "libreta", 1.36, -5, 104, 80); g.pon(596, 664, "palomita", .52, -5); g.pon(690, 624, "lapiz", 1.0, 38, "ambar")
    g.pon(1000, 640, "comanda", 1.16, 7); g.pon(1096, 640, "lapiz", .92, 6, "azul")
    g.hoja(86, 104, "azul-c", 4, 18, 1, 1394, 634); g.hoja(86, 104, "papel", 4, 18, 1, 1494, 634); g.lente(1460, 676, 1528, 640, 0, 7, COLOR["rosa"][0])
    g.pon(1286, 636, "corcholata", 1, 0, "ambar"); g.pon(862, 636, "corcholata", 1, 20, "chile"); g.pon(1590, 584, "corcholata", 1, 10, "azul")
    g.nota(56, 54, "yema", 2, -8, 1622, 294); g.nota(56, 54, "rosa-c", 2, 7, 1672, 330); g.nota(56, 54, "azul-c", 2, -4, 1626, 356)
    sobre(1640, 472, "plato", 1.06, 0, 62, "turquesa", r=66); g.pon(1638, 470, "taquito", .92, 10, "tripa"); sobre(1656, 610, "cafe", .92, 0, "cafe", 140, r=35)
    if libre: g.o.append("</g>")
    g.guarda("un-lugar-en-la-mesa" if libre else "la-mesa-puesta")

def la_barra():
    g = Escena(2000, 680, "rosa"); g.r = random.Random(11); y0, y1 = 74, 600
    # la barra de azulejo, que sigue a los dos lados
    g.mancha(f"M-40 {y0}H2040V{y1 + 22}H-40Z", "#a84a60"); g.pieza(f"M-40 {y0}H2040V{y1}H-40Z", "papel", luz=0, sombra=0); g.linea("".join(f"M{x} {y0 + 40}V{y1 - 40}" for x in range(20, 2000, 72)) + "".join(f"M-40 {y}H2040" for y in range(y0 + 114, y1 - 60, 74)), 3.4, "#e6dcc8")
    for y in (y0, y1 - 42):                                          # dos hileras de azulejo de talavera
        g.pieza(f"M-40 {y}H2040V{y + 42}H-40Z", "azul", luz=0, sombra=0)
        for i, x in enumerate(range(-52, 2040, 72)):
            g.linea(f"M{x} {y}V{y + 42}", 5)
            for a in range(4): g.o.append(f'<ellipse cx="{x + 36}" cy="{y + 12.5}" rx="4.6" ry="8" transform="rotate({a * 90} {x + 36} {y + 21})" fill="{COLOR["papel" if i % 2 else "yema"][0]}"/>')
            g.punto(x + 36, y + 21, 3.4, COLOR["rosa"][0])
    A, w, h = 226, 256, 196
    def charola(x, f=None, encima=None, fondo="#8f8678"):
        with g.en(x, A): g.pieza(caja(-w / 2, -h / 2 + 10, w, h, 22, 2), "#d9cfbc", luz=0, sombra=0, g=.01); g.charola(w, h, fondo)
        if f: g.adentro(caja(x - w / 2 + 25, A - h / 2 + 25, w - 50, h - 50, 13, 2), lambda: f(x)); g.linea(caja(x - w / 2 + 25, A - h / 2 + 25, w - 50, h - 50, 13, 2))
        if encima: encima(x)
    # arriba, las charolas: frijoles, PLANTILLAS, cebollitas, GUÍAS, rábano y pepino, ESPECIALIDAD, limones
    charola(26, lambda x: [g.pon(x + u, A + v, "frijol", 1.02, g.r.uniform(-60, 60)) for u, v in g.regados(230, 170, 33, 44)], None, "#5c4032")
    charola(316, None, lambda x: [g.pon(x + u, A + v, "hoja", 1.2, a, 88, 118, c, 4, 16) for u, v, a, c in ((-78, 2, -9, "azul-c"), (-34, -2, -4, "papel"), (12, 0, 2, "ambar-c"), (62, 4, 7, "rosa-c"))])
    def cebollas(x):
        for i, (u, v, a) in enumerate(((-34, -50, 94), (34, 2, -86), (-34, 54, 93))): g.pon(x + u, A + v, "cebollita", 1.52, a)
    charola(606, cebollas, None, "#6b8a56")
    charola(896, None, lambda x: (g.pon(x - 26, A - 30, "mapa", 1.52, -7), g.pon(x + 22, A + 26, "mapa", 1.52, 6)))
    charola(1186, lambda x: [g.pon(x - 114 + u * 38 + v % 2 * 19, A - 66 + v * 36, "rodaja", 1.2, 0, "rosa" if (u + v) % 2 else "nopal") for v in range(5) for u in range(7)], None, "#c9b9a0")
    charola(1476, None, lambda x: (g.pon(x - 42, A - 6, "muestrario", 1.16, -14), g.pon(x + 38, A - 20, "pincel", 1.24, 24, "rosa"), g.pon(x + 80, A - 18, "lapiz", 1.06, 14, "ambar"), g.pon(x + 10, A + 60, "regla", 1, -3, 196, 32)))
    charola(1766, lambda x: [g.pon(x + u, A + v, "limon", .7, g.r.uniform(0, 90)) for u, v in g.regados(220, 160, 50, 22)], None, "#7f9a63")
    charola(2056, lambda x: [g.pon(x + u, A + v, "rodaja", 1.2, 0, "nopal") for u, v in g.regados(230, 160, 42, 24)], None, "#c9b9a0")
    # al frente, lo que se sirve con cuchara, y PARA TUS AGENTES
    F = 452
    def en_barra(x, y, que, k, r, *a, giro=0, **kw): g.o.append(f'<ellipse cx="{x + 5}" cy="{y + 14}" rx="{r}" ry="{r}" fill="#d9cfbc"/>'); g.pon(x, y, que, k, giro, *a, **kw)
    def tazon(x, y, orilla, fondo, f, k=1.66):
        en_barra(x, y, "salsera", k, 50 * k, fondo, orilla, None); g.adentro(ovalo(38 * k, None, x, y), f); g.linea(ovalo(38 * k, None, x, y))
    en_barra(62, F, "molca", 1.42, 84, "chile", 40); en_barra(250, F, "salsera", 1.66, 83, "ambar", "papel", "turquesa", 38, 9)
    def pico():
        for i, (u, v) in enumerate(g.regados(130, 130, 15, 60)): (g.verdura(446 + u, F + v, g.r.uniform(0, 90), 1.3) if i % 4 == 0 else g.cebolla(446 + u, F + v, g.r.uniform(0, 90), 1.5, ("papel", "chile", "papel", "chile")[i % 4]))
    tazon(446, F, "azul-c", "crema", pico); g.pon(466, F + 8, "cuchara", 1.72, 36, "peltre")
    en_barra(610, F - 34, "salsera", .86, 43, "chile", "chile", None); g.pon(610, F - 34, "salero", .7); en_barra(684, F + 32, "salsera", .86, 43, "yema", "yema", None); g.pon(684, F + 32, "salero", .7)
    en_barra(846, F, "plato", 1.5, 90, 62, "ambar")
    for u, v, a, c, e in ((-30, -28, -9, "azul", "rosa"), (34, -32, 8, "ambar", "nopal"), (-26, 28, 6, "rosa", "yema"), (36, 26, -7, "nopal", "azul")): g.pon(846 + u, F + v, "agente", .98, a, c, e)
    en_barra(1040, F, "salsera", 1.66, 83, "nopal", "papel", "turquesa", -38, 9)
    tazon(1234, F, "rosa-c", "crema", lambda: [g.pon(1234 + u, F + v, "aro_cebolla", 1.25, 0, 13 + i % 3 * 4) for i, (u, v) in enumerate(g.regados(112, 112, 24, 18))]); g.pon(1338, F + 22, "pinzas", 1.34, 28)
    en_barra(1476, F, "molca", 1.46, 86, "yema", -36)
    tazon(1672, F, "papel", "crema", lambda: ([g.pon(1672 + u, F + v, "tira", 1.25, g.r.uniform(-70, 70)) for u, v in g.regados(120, 120, 25, 20)], [g.cebolla(1672 + u, F + v, g.r.uniform(0, 90), 1.6, c) for c in ("papel", "chile") for u, v in g.regados(108, 108, 32, 7)])); g.pon(1692, F + 6, "cuchara", 1.72, 34, "peltre")
    g.pon(1842, F - 8, "servilletero", 1.18, -8); en_barra(1934, F + 42, "salero", 1.24, 27); en_barra(1968, F - 26, "salero", 1.24, 27)
    g.guarda("barra-de-salsas")

if __name__ == "__main__": la_mesa(); la_mesa(libre=True); la_barra()
