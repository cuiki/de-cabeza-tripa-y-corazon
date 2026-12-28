"""Dibuja las dos escenas vistas desde arriba, en assets/escenas/ (SVG).

Uso:  python3 herramientas/escenas.py

la-mesa-puesta   el sistema completo en una mesa: los tres platos de tacos (cabeza, tripa y corazón),
                 las tortillas (la base compartida), la comanda, el cuaderno (Fiel), las dos hojas
                 (Ephemeris) y un lugar para un agente. Cierra la portada y abre Acerca.
barra-de-salsas  los recursos en la barra: hojas, mapas, pinceles y tarjetas entre las salsas,
                 las cebollitas, los frijoles y los limones. Abre la página de Recursos. De ahí salen
                 también sus cuatro portadas, en assets/portadas/recurso-*.svg.

No llevan texto, para que sirvan en cualquier idioma. Son fotos de la escena: el fondo es liso y
la página las recorta como necesite.
"""
import math, os, random, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from graficos import RAIZ, T, P, B, M, AZ, AZC, AM, AMC, RO, ROC
from portadas import Portada

VE = "#7fa86a"; VEC = "#cfe0c2"                                      # el verde solo sale aquí, en limones, cilantro y nopales
TOSTADO, METAL, METALC, PIEDRA = "#dcb468", "#a39a86", "#d3cbbb", "#57524b"
CLARO = {AZ: AZC, AM: AMC, RO: ROC, VE: VEC}

# ---------------------------------------------------------------- Formas: listas de puntos alrededor del 0, 0
def circ(r, ry=None, n=40): return [(r * math.cos(i * 2 * math.pi / n), (ry or r) * math.sin(i * 2 * math.pi / n)) for i in range(n)]
def blob(r, rnd, j=.08, n=14, ry=None):
    """Un círculo hecho a mano."""
    return [(r * k * math.cos(i * 2 * math.pi / n), (ry or r) * k * math.sin(i * 2 * math.pi / n)) for i in range(n) for k in [1 + rnd.uniform(-j, j)]]
def caja(w, h, r=8, n=5):
    q = []
    for cx, cy, a in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)):
        q += [(cx + r * math.cos(math.radians(a + i * 90 / n)), cy + r * math.sin(math.radians(a + i * 90 / n))) for i in range(n + 1)]
    return q
def pone(p, x=0, y=0, a=0, k=1):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); return [(x + k * (c * u - s * v), y + k * (s * u + c * v)) for u, v in p]
def recta(p): return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in p) + "Z"
def suave(p):
    m = [((p[i][0] + p[(i + 1) % len(p)][0]) / 2, (p[i][1] + p[(i + 1) % len(p)][1]) / 2) for i in range(len(p))]
    return f"M{m[-1][0]:.1f} {m[-1][1]:.1f}" + "".join(f"Q{p[i][0]:.1f} {p[i][1]:.1f} {m[i][0]:.1f} {m[i][1]:.1f}" for i in range(len(p))) + "Z"
def casco(q):
    q = sorted(set((round(x, 1), round(y, 1)) for x, y in q)); cruz = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    def lado(r):
        h = []
        for p in r:
            while len(h) > 1 and cruz(h[-2], h[-1], p) <= 0: h.pop()
            h.append(p)
        return h[:-1]
    return lado(q) + lado(q[::-1])

class Escena(Portada):
    def __init__(s, w, h, fondo): super().__init__(); s.W, s.H, s.fondo, s.r = w, h, fondo, random.Random(7)
    # ---- pincel: una cosa con su sombra tallada, hacia abajo y a la izquierda, gire como gire
    def cosa(s, p, c, x=0, y=0, a=0, k=1, hondo=8, g=4, liso=False):
        q = pone(p, x, y, a, k)
        if hondo: s.d(recta(casco(q + [(u - hondo, v + hondo) for u, v in q])), T, stroke=T, stroke_width=g, stroke_linejoin="round")
        s.d((suave if liso else recta)(q), c, stroke=T, stroke_width=g, stroke_linejoin="round")
    def plano(s, p, c, x=0, y=0, a=0, k=1, g=0, liso=False): s.d((suave if liso else recta)(pone(p, x, y, a, k)), c, **({"stroke": T, "stroke_width": g, "stroke_linejoin": "round"} if g else {}))
    def rayas(s, L, x=0, y=0, a=0, k=1, w=4, c=T):
        s.trazo("".join("M" + "L".join(f"{u:.1f} {v:.1f}" for u, v in pone(l, x, y, a, k)) for l in L), w, c)
    def disco(s, x, y, r, c, hondo=0, g=4):
        if hondo: s.o.append(f'<path d="M{x:g} {y:g}L{x - hondo:g} {y + hondo:g}" stroke="{T}" stroke-width="{2 * r + g:g}" stroke-linecap="round"/>')
        s.o.append(f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{c}"' + (f' stroke="{T}" stroke-width="{g:g}"' if g else "") + "/>")
    def aro(s, x, y, r, w, c): s.o.append(f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="none" stroke="{c}" stroke-width="{w:g}"/>')

    # ---- comida
    def cilantro(s, x, y, k=1, a=0, c=VE):
        for g in (-62, 0, 62): s.plano([(0, 3), (-6, -4), (-5, -13), (0, -17), (5, -13), (6, -4)], c, x, y, a + g, k, 2.4 * k ** .5, True)
    def limon(s, x, y, r, a=0, medio=False):
        if medio:                                                    # un gajo
            q = [(r * math.cos(t), r * math.sin(t)) for t in [i * math.pi / 12 for i in range(13)]]; s.cosa(q, VE, x, y, a, 1, 4, 3); s.plano([(u * .72, v * .72 + r * .03) for u, v in q], VEC, x, y, a); s.rayas([[(0, r * .1), (r * .55 * math.cos(t), r * .55 * math.sin(t) + r * .05)] for t in (.8, 1.57, 2.34)], x, y, a, 1, 2.4, VE); return
        s.disco(x, y, r, VE, 4, 3); s.disco(x, y, r * .76, VEC, 0, 0); s.rayas([[(0, 0), (r * .66 * math.cos(t), r * .66 * math.sin(t))] for t in [i * math.pi / 4 for i in range(8)]], x, y, a, 1, 2.6, VE)
    def tortilla(s, x, y, r, hondo=5, manchas=5):
        s.cosa(blob(r, s.r, .025, 18), AMC, x, y, s.r.uniform(0, 90), 1, hondo, 3.6, True)
        for _ in range(manchas):
            t, q = s.r.uniform(0, 6.28), s.r.uniform(.35, .82) * r; s.plano(blob(r * s.r.uniform(.06, .13), s.r, .25, 8), TOSTADO, x + q * math.cos(t), y + q * math.sin(t), 0, 1, 0, True)
    def relleno(s, x, y, rx, ry, c, n=11, k=1):
        """Un montoncito: primero la tinta de todos, luego el color. Así se lee como una sola cosa."""
        L = []
        for _ in range(400):
            t, q = s.r.uniform(0, 6.28), s.r.random() ** .5; u, v, r = x + rx * q * math.cos(t), y + ry * q * math.sin(t), s.r.uniform(8.5, 13) * k
            if all((u - a) ** 2 + (v - b) ** 2 > (12.5 * k) ** 2 for a, b, _ in L): L.append((u, v, r))
            if len(L) == n: break
        s.o.append(f'<g fill="{T}">' + "".join(f'<circle cx="{u:.1f}" cy="{v:.1f}" r="{r + 3.4:.1f}"/>' for u, v, r in L) + "</g>")
        s.o.append(f'<g fill="{c}">' + "".join(f'<circle cx="{u:.1f}" cy="{v:.1f}" r="{r:.1f}"/>' for u, v, r in L) + "</g>")
        s.trazo("".join(f"M{u - r * .5:.1f} {v + r * .1:.1f}Q{u - r * .4:.1f} {v - r * .5:.1f} {u + r * .2:.1f} {v - r * .55:.1f}" for u, v, r in L[::2]), 2.6 * k ** .5, CLARO.get(c, B))
        return L
    def taco(s, x, y, r, c, a=0):
        dx, dy = pone([(r * .16, -r * .1)], 0, 0, a)[0]; s.tortilla(x + dx, y + dy, r * .97, 6, 3); s.tortilla(x - dx * .4, y - dy * .4, r * .94, 0)
        k = r / 50; s.relleno(x - dx * .4, y - dy * .4, r * .56, r * .4, c, 11, k)
        for _ in range(6): s.plano([(-4, -4), (4, -4), (4, 4), (-4, 4)], B, x + s.r.uniform(-.5, .5) * r, y + s.r.uniform(-.34, .34) * r, s.r.uniform(0, 90), k * s.r.uniform(.95, 1.35), 2.2)
        for u, v in ((-.26, -.1), (.2, .16), (.34, -.2)): s.cilantro(x + u * r, y + v * r, .62 * k, s.r.uniform(0, 360))
    def plato(s, x, y, r, c, hondo=10):
        s.disco(x, y, r, c, hondo, 4.5); s.disco(x, y, r * .83, B, 0, 3.4); s.trazo(f"M{x - r * .62:.1f} {y - r * .28:.1f}A{r * .68:.1f} {r * .68:.1f} 0 0 1 {x - r * .2:.1f} {y - r * .65:.1f}", 4, "#d9cfbc")
    def platillo(s, x, y, r, c, a=0):
        """Un plato con tres tacos y sus limones: una pieza del sistema."""
        s.plato(x, y, r, c); t = r * .425
        for g in (210, 330, 90): u, v = pone([(r * .4, 0)], x, y, a + g)[0]; s.taco(u, v, t, c, a + g)
        for g in (28, 152): u, v = pone([(r * .68, 0)], x, y, a + g)[0]; s.limon(u, v, r * .13, a + g + 60, True)
    def logo(s, x, y, k, a=0):
        t = re.sub(r"^.*?<svg[^>]*>|</svg>\s*$", "", open(os.path.join(RAIZ, "logo.svg"), encoding="utf8").read(), flags=re.S).replace("abre", "abre-mesa")
        s.o.append(f'<g transform="translate({x - 5:g} {y + 5:g}) rotate({a}) scale({k}) translate(-34 -34)"><path d="M23 63C7 65 0 49 4.500 33C10 15 28 3.500 47 6.500C57 3 67 10 66.500 23C66 37 56 43 46 47C36 51 29 55 23 63Z" fill="{T}" stroke="{T}" stroke-width="2.700"/></g><g transform="translate({x:g} {y:g}) rotate({a}) scale({k}) translate(-34 -34)">{t}</g>')
    def salsa(s, x, y, r, c, vaso=B, a=30, cuchara=True, semillas=0):
        s.disco(x, y, r, vaso, 9, 4); s.disco(x, y, r * .76, c, 0, 3.2)
        s.trazo(f"M{x - r * .44:.1f} {y + r * .06:.1f}Q{x - r * .36:.1f} {y - r * .42:.1f} {x + r * .1:.1f} {y - r * .44:.1f}", r * .085 + 1.4, CLARO.get(c, B))
        for _ in range(semillas):
            t, q = s.r.uniform(0, 6.28), s.r.uniform(.12, .6) * r; s.plano(circ(r * .06, r * .036, 10), B, x + q * math.cos(t), y + q * math.sin(t), s.r.uniform(0, 180), 1, 1.8)
        if cuchara: s.cuchara(x + r * .16 * math.cos(math.radians(a)), y + r * .16 * math.sin(math.radians(a)), a, r / 40, c)
    def cuchara(s, x, y, a, k=1, c=None):
        """Metida en la salsa: se ve el mango, y la punta se hunde."""
        s.cosa([(4, -5), (74, -6.5), (80, 0), (74, 6.5), (4, 5)], METALC, x, y, a, k, 6, 3.4); s.plano(circ(13, 11, 20), CLARO.get(c, METALC), x, y, a, k, 3)
    def molcajete(s, x, y, r, c):
        for g in (95, 215, 335): u, v = pone([(r * .93, 0)], x, y, g)[0]; s.disco(u, v, r * .2, PIEDRA, 9, 4)
        s.cosa(blob(r, s.r, .02, 20), PIEDRA, x, y, 0, 1, 12, 4.5, True)
        for _ in range(16): t = s.r.uniform(0, 6.28); s.disco(x + r * .88 * math.cos(t), y + r * .88 * math.sin(t), s.r.uniform(1.4, 2.6), "#8b8273", 0, 0)
        s.plano(blob(r * .73, s.r, .02, 18), c, x, y, 0, 1, 4, True); s.trazo(f"M{x - r * .46:.1f} {y + r * .1:.1f}Q{x - r * .4:.1f} {y - r * .4:.1f} {x + r * .06:.1f} {y - r * .47:.1f}", 6, CLARO[c])
        for _ in range(11): t, q = s.r.uniform(0, 6.28), s.r.uniform(.1, .58) * r; s.plano(circ(4.4, 2.6, 10), B, x + q * math.cos(t), y + q * math.sin(t), s.r.uniform(0, 180), 1, 1.8)
        s.cuchara(x + r * .1, y - r * .08, -38, 1.35, c)
    def vaso(s, x, y, r, c, a=-50):
        s.disco(x, y, r, AZC, 13, 4); s.disco(x, y, r * .78, c, 0, 3)
        for u, v, g in ((-.22, .2, 18), (.24, .02, -24)): s.plano(caja(r * .42, r * .42, r * .08, 2), CLARO.get(c, B) if c != B else AZC, x + u * r, y + v * r, g, 1, 2.4)
        s.cosa(caja(r * 1.75, r * .22, r * .06, 2), B, *pone([(r * .62, 0)], x, y - r * .1, a)[0], a, 1, 6, 2.8)
    def corcholata(s, x, y, c): s.cosa([(q * math.cos(i * math.pi / 14), q * math.sin(i * math.pi / 14)) for i in range(28) for q in [13 if i % 2 else 15.5]], c, x, y, 0, 1, 4, 2.8); s.aro(x, y, 7.5, 2, T)
    def servilletas(s, x, y, a):
        s.cosa(caja(104, 62, 8), METALC, x, y, a, 1, 12, 4)
        for i in range(5): s.plano(caja(9, 74, 1, 1), B, *pone([(-28 + i * 14, 0)], x, y, a)[0], a, 1, 2.4)
    def salero(s, x, y): s.disco(x, y, 21, METALC, 12, 3.6); [s.disco(x + 9 * math.cos(g), y + 9 * math.sin(g), 1.9, T, 0, 0) for g in [i * 1.2566 for i in range(5)]]; s.disco(x, y, 1.9, T, 0, 0)
    def tortillero(s, x, y, r):
        s.disco(x, y, r, AM, 13, 4.5); s.o.append(f'<circle cx="{x}" cy="{y}" r="{r * .9:g}" fill="none" stroke="{T}" stroke-width="{r * .13:g}" stroke-dasharray="3 9"/>'); s.aro(x, y, r * .82, 3, T)
        p = [(r * (1.06 if i % 2 == 0 else .74) * math.cos(i * math.pi / 4 + .2), r * (1.06 if i % 2 == 0 else .74) * math.sin(i * math.pi / 4 + .2)) for i in range(8)]
        s.plano(p, B, x, y, 0, 1, 3.6); q = pone(p, x, y)
        s.trazo("".join(f"M{q[i][0]:.1f} {q[i][1]:.1f}L{x + (q[i][0] - x) * .72:.1f} {y + (q[i][1] - y) * .72:.1f}" for i in range(0, 8, 2)), 2.6); s.trazo("".join(f"M{x + (q[i][0] - x) * .9:.1f} {y + (q[i][1] - y) * .9:.1f}L{x + (q[(i + 1) % 8][0] - x) * .97:.1f} {y + (q[(i + 1) % 8][1] - y) * .97:.1f}" for i in range(0, 8)), 3.4, RO)
        for u, v in ((7, -8), (-6, 5), (1, 0)): s.tortilla(x + u, y + v, r * .6, 5 if u == 7 else 0, 6)

    # ---- trabajo
    def hoja(s, x, y, w, h, a, c=B, n=4, tinta="#b9ab95", hondo=6, titulo=T):
        s.cosa(caja(w, h, 2, 1), c, x, y, a, 1, hondo, 3.6); m = w * .14
        if titulo: s.rayas([[(-w / 2 + m, -h / 2 + h * .15), (w * .14, -h / 2 + h * .15)]], x, y, a, 1, 6, titulo)
        s.rayas([[(-w / 2 + m, -h / 2 + h * .32 + i * h * .145), (w / 2 - m - (w * .22 if i == n - 1 else 0), -h / 2 + h * .32 + i * h * .145)] for i in range(n)], x, y, a, 1, 3.4, tinta)
    def comanda(s, x, y, w, h, a):
        z = [(w / 2 - i * w / 10, h / 2 - (0 if i % 2 else 8)) for i in range(11)]; s.cosa([(-w / 2, -h / 2), (w / 2, -h / 2)] + z, B, x, y, a, 1, 7, 3.8)
        s.rayas([[(-w * .34, -h * .36), (w * .16, -h * .36)]], x, y, a, 1, 7); s.rayas([[(-w * .36, -h * .25), (w * .36, -h * .25)]], x, y, a, 1, 3.4)
        for i, c in enumerate((T, "#2f5a8c", "#875200", "#a23450")): s.rayas([[(-w * .34, -h * .12 + i * h * .135), (-w * .1, -h * .135 + i * h * .135), (w * (.3 - i % 2 * .14), -h * .12 + i * h * .135)]], x, y, a, 1, 4.4, c)
    def lapiz(s, x, y, a, c=AM, k=1):
        s.cosa([(-62, -7), (46, -7), (66, 0), (46, 7), (-62, 7)], c, x, y, a, k, 6, 3.4); s.plano([(46, -7), (66, 0), (46, 7), (42, 0)], AMC, x, y, a, k, 2.6); s.plano([(59, -2.6), (66, 0), (59, 2.6)], T, x, y, a, k, 2); s.plano(caja(14, 14, 2, 1), ROC, *pone([(-57, 0)], x, y, a, k)[0], a, k, 2.8)
    def cuaderno(s, x, y, a, w=150, h=112):
        s.cosa(caja(w, h, 5, 2), AZC, x, y, a, 1, 9, 4); s.plano(caja(w * .82, h * .84, 2, 1), B, *pone([(w * .045, 0)], x, y, a)[0], a, 1, 2.6)
        s.rayas([[(-w * .2, -h * .24 + i * h * .16), (w * (.34 - (i == 3) * .2), -h * .24 + i * h * .16)] for i in range(4)], x, y, a, 1, 3.4)
        for i in range(6): u, v = pone([(-w * .44, -h * .39 + i * h * .156)], x, y, a)[0]; s.plano(caja(18, 7, 3, 2), METALC, u, v, a, 1, 2.4)
        u, v = pone([(w * .32, h * .28)], x, y, a)[0]; s.palomita(u, v, 1.7)
    def espejo(s, x, y, a):
        s.hoja(*pone([(-46, 0)], x, y, a)[0], 78, 100, a, AZC, 3, T, 7, None); s.hoja(*pone([(46, 3)], x, y, a + 2)[0], 78, 100, a + 5, B, 3, T, 7, None); s.rayas([[(-28, 34), (30, 12)]], *pone([(46, 3)], x, y, a)[0], a, 1, 7, RO)
    def laptop(s, x, y, a, k=1):
        s.cosa(caja(190, 104, 10), METALC, x, y, a, k, 9, 4)
        for f in range(3): [s.plano(caja(12.5, 12.5, 2, 1), B, *pone([(-74 + c * 16.4, -36 + f * 17)], x, y, a, k)[0], a, k, 1.8) for c in range(10)]
        s.plano(caja(62, 26, 4, 2), B, *pone([(0, 31)], x, y, a, k)[0], a, k, 2.4)
        s.cosa([(-98, -112), (98, -112), (93, -56), (-93, -56)], T, x, y, a, k, 5, 4); s.rayas([[(-74, -98), (-60, -87), (-74, -76)]], x, y, a, k, 6, AM); s.rayas([[(-50, -75), (-30, -75)]], x, y, a, k, 6, AM); s.rayas([[(-6, -96), (72, -96)], [(-6, -84), (50, -84)], [(-6, -72), (62, -72)]], x, y, a, k, 4, "#8b8273")
    def telefono(s, x, y, a):
        s.cosa(caja(66, 118, 13), T, x, y, a, 1, 7, 4); s.plano(caja(54, 100, 6, 2), B, x, y, a)
        for i, (h, c) in enumerate(((30, AZ), (52, AM), (72, RO))): s.plano([(-7, 0), (7, 0), (7, -h), (-7, -h)], c, *pone([(-17 + i * 17, 38)], x, y, a)[0], a, 1, 2.4)
    def nota(s, x, y, a, c, l=54): s.cosa(caja(l, l, 1, 1), c, x, y, a, 1, 5, 3.4); s.rayas([[(-l * .3, -l * .18), (l * .3, -l * .18)], [(-l * .3, l * .04), (l * .22, l * .04)]], x, y, a, 1, 3.4)

    # ---- muebles
    def silla(s, x, y, a, c):
        """El asiento y su respaldo. a es hacia dónde mira: con 0, el respaldo queda arriba."""
        for q in (-52, 52): s.cosa(caja(16, 46, 5, 2), METALC, *pone([(q, -78)], x, y, a)[0], a, 1, 10, 3.6)
        s.cosa(caja(164, 142, 30), c, x, y, a, 1, 14, 5)
        s.rayas([[(-48, q), (48, q)] for q in (-30, 0, 30)], x, y, a, 1, 6, T)
        s.cosa([(-92, -92), (-88, -110), (-46, -121), (0, -125), (46, -121), (88, -110), (92, -92), (46, -99), (0, -102), (-46, -99)], c, x, y, a, 1, 14, 5)
    def mantel(s, x, y, w, h, r, hondo, c1, c2, l=50):
        p = pone(caja(w, h, r, 8), x, y); s.cosa(p, B, 0, 0, 0, 1, hondo, 6)
        s.o.append(f'<clipPath id="mantel"><path d="{recta(p)}"/></clipPath><g clip-path="url(#mantel)">')
        X, Y = [x - w / 2 + l / 2 + i * 2 * l for i in range(int(w / l / 2) + 1)], [y - h / 2 + l * .6 + i * 2 * l for i in range(int(h / l / 2) + 1)]
        s.d("".join(f"M{u:g} {y - h / 2:g}h{l}v{h}h-{l}Z" for u in X) + "".join(f"M{x - w / 2:g} {v:g}h{w}v{l}h-{w}Z" for v in Y), c1); s.d("".join(f"M{u:g} {v:g}h{l}v{l}h-{l}Z" for u in X for v in Y), c2)
        s.o.append("</g>"); s.d(recta(p), "none", stroke=T, stroke_width=6, stroke_linejoin="round")
    def adentro(s, p, f):
        """Dibuja recortado a la forma p."""
        s.n = getattr(s, "n", 0) + 1; s.o.append(f'<clipPath id="hueco{s.n}"><path d="{recta(p)}"/></clipPath><g clip-path="url(#hueco{s.n})">'); f(); s.o.append("</g>")
    def bandeja(s, x, y, w, h, c, f, encima=None):
        """Un inserto de metal hundido en la barra. La sombra cae adentro."""
        s.cosa(caja(w, h, 20), METALC, x, y, 0, 1, 0, 4.5); q = pone(caja(w - 34, h - 34, 12), x, y); s.d(recta(q), c, stroke=T, stroke_width=4, stroke_linejoin="round")
        s.adentro(q, lambda: (f(), s.trazo(f"M{x - w / 2 + 10:g} {y - h / 2 + 22:g}H{x + w / 2 - 22:g}V{y + h / 2}", 14))); s.d(recta(q), "none", stroke=T, stroke_width=4, stroke_linejoin="round")
        if encima: encima()
    def tazon(s, x, y, r, c, f, borde=B):
        s.disco(x, y, r, borde, 12, 4.5); q = pone(circ(r * .82), x, y); s.d(recta(q), c, stroke=T, stroke_width=4); s.adentro(q, f); s.d(recta(q), "none", stroke=T, stroke_width=4)
    def regados(s, x, y, rx, ry, d, n, redondo=False):
        """Lugares al azar que no se enciman."""
        L = []
        for _ in range(4000):
            u, v = s.r.uniform(-1, 1), s.r.uniform(-1, 1)
            if redondo and u * u + v * v > 1: continue
            u, v = x + u * rx, y + v * ry
            if all((u - a) ** 2 + (v - b) ** 2 > d * d for a, b in L): L.append((u, v))
            if len(L) == n: break
        return L
    def frijoles(s, x, y, rx, ry):
        for u, v in s.regados(x, y, rx, ry, 25, 70): a = s.r.uniform(0, 180); s.plano(circ(15, 9.5, 18), "#8d5a4c", u, v, a, 1, 3); s.rayas([[(-7, -3), (-1, -5)]], u, v, a, 1, 2.6, "#c69c8c")
    def cebollita(s, x, y, a, k=1):
        for g, l in ((-7, 118), (6, 126), (0, 108)): s.plano([(16, -5), (l * .6, -9), (l, -3), (l, 3), (l * .6, 8), (16, 5)], VE, x, y, a + g, k, 3, True)
        s.plano([(-24, 0), (-14, -19), (8, -20), (24, -7), (24, 7), (8, 20), (-14, 19)], B, x, y, a, k, 3.6, True); s.rayas([[(-10, -9), (-2, 9)], [(4, -11), (11, 8)]], x, y, a, k, 3.4, "#8b8273"); s.rayas([[(-25, 0), (-33, -4)], [(-25, 1), (-33, 5)]], x, y, a, k, 2.4)
    def rodaja(s, x, y, r, c):
        s.disco(x, y, r, c, 4, 3.4); s.disco(x, y, r * .78, B if c == RO else VEC, 0, 0)
        s.rayas([[(r * .2 * math.cos(t), r * .2 * math.sin(t)), (r * .5 * math.cos(t), r * .5 * math.sin(t))] for t in [i * math.pi / 3 + r for i in range(6)]], x, y, 0, 1, 2.6, ROC if c == RO else VE)
    def nopal(s, x, y, a, l=74): s.cosa(caja(l, 17, 8, 3), VE, x, y, a, 1, 4, 3); s.rayas([[(-l * .3, -2), (l * .12, -2)]], x, y, a, 1, 2.6, VEC)
    def pico(s, x, y, r, n=60):
        for i, (u, v) in enumerate(s.regados(x, y, r, r, 14, n, True)): s.plano(caja(14, 14, 2, 1), (RO, B, VE, RO, B)[i % 5], u, v, s.r.uniform(0, 90), 1, 2.6)
    def aros(s, x, y, r, n=15):
        for u, v in s.regados(x, y, r, r, 20, n, True): q = s.r.uniform(17, 27); s.aro(u, v, q, 12, T); s.aro(u, v, q, 6.4, RO if s.r.random() > .35 else ROC)
    def mapa(s, x, y, a, w=196, h=124):
        for i in range(4): u = -w / 2 + i * w / 4; z = 7 if i % 2 else -7; s.cosa([(u, -h / 2 - z), (u + w / 4, -h / 2 + z), (u + w / 4, h / 2 + z), (u, h / 2 - z)], (B, AMC)[i % 2], x, y, a, 1, 7 if not i else 0, 3.4)
        q = pone([(-78, 34), (-40, 22), (-34, -20), (6, -26), (22, 18), (56, 22), (70, -22)], x, y, a); s.trazo("M" + "L".join(f"{u:.1f} {v:.1f}" for u, v in q), 4.6, T, stroke_dasharray="1 11")
        for i, c in ((0, AZ), (3, AM), (6, RO)): s.disco(*q[i], 10, c, 0, 3.4)
    def pincel(s, x, y, a, c, k=1):
        s.cosa([(-70, -6), (20, -8), (20, 8), (-70, 6)], c, x, y, a, k, 5, 3.2); s.cosa(caja(24, 19, 2, 1), METALC, *pone([(32, 0)], x, y, a, k)[0], a, k, 5, 3.2); s.cosa([(44, -10), (62, -9), (80, 0), (62, 9), (44, 10)], T, x, y, a, k, 3, 3)
    def regla(s, x, y, a, l=170): s.cosa(caja(l, 34, 3, 1), AMC, x, y, a, 1, 6, 3.4); s.rayas([[(-l / 2 + 14 + i * 14, -17), (-l / 2 + 14 + i * 14, -4 if i % 2 else 2)] for i in range(int((l - 14) / 14))], x, y, a, 1, 2.8)
    def abanico(s, x, y, a, k=1):
        for i, c in enumerate((VE, RO, AM, AZ)): g = a - 48 + i * 32; s.cosa(caja(104, 36, 4, 2), c, *pone([(44, 0)], x, y, g, k)[0], g, k, 4, 3.2)
        s.disco(x, y, 6 * k, B, 0, 2.8)
    def ficha(s, x, y, a, c):
        """La tarjeta de una skill: una por color."""
        s.cosa(caja(96, 66, 8, 3), T, x, y, a, 1, 6, 3.4); s.plano(caja(86, 56, 5, 2), "#2b2518", x, y, a); s.rayas([[(-28, -12), (-14, 0), (-28, 12)]], x, y, a, 1, 6.4, c); s.rayas([[(-4, 13), (22, 13)]], x, y, a, 1, 6.4, c)
    def cucharon(s, x, y, a, c, k=1):
        s.cosa([(0, -7), (150, -8), (160, 0), (150, 8), (0, 7)], METALC, x, y, a, k, 8, 3.6); s.disco(x, y, 26 * k, METALC, 0, 3.6); s.disco(x, y, 18 * k, c, 0, 3)
    def pinzas(s, x, y, a):
        for q, z in ((-15, 1), (15, -1)): s.cosa([(-96, q * .3), (70, q * 1.25), (92, q * .75), (92, q * .75 + z * 9), (66, q * 1.25 + z * 10), (-96, q * .3 + z * 5)], METALC, x, y, a, 1, 6, 3.2)
        s.cosa(circ(11, n=16), METAL, *pone([(-98, 0)], x, y, a)[0], a, 1, 5, 3.2)
    def bote(s, x, y, c): s.disco(x, y, 40, c, 18, 4.5); s.disco(x, y, 25, c, 0, 3.6); s.disco(x, y, 10, B, 0, 3.4); s.trazo(f"M{x - 32} {y - 10}A34 34 0 0 1 {x - 12} {y - 31}", 4.4, CLARO.get(c, B))
    def guarda(s, n):
        d = "escenas" if s.fondo else "portadas"; os.makedirs(os.path.join(RAIZ, d), exist_ok=True)
        with open(os.path.join(RAIZ, d, n + ".svg"), "w", encoding="utf8") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.W} {s.H}">\n' + (f'<rect width="{s.W}" height="{s.H}" fill="{s.fondo}"/>\n' if s.fondo else "") + "\n".join(s.o) + "\n</svg>\n")

    # ---- lo que va en cada bandeja de recursos
    def hojas(s, x, y):
        for i, (c, a) in enumerate(((AZC, -9), (B, 4), (AMC, -5), (B, 7), (ROC, -3))): s.hoja(x - 80 + i * 40, y - 2 + (i % 2) * 8, 108, 138, a, c, 4, T if c != B else "#b9ab95", 6)
    def mapas(s, x, y): s.mapa(x - 14, y - 34, -7, 200, 104); s.mapa(x + 14, y + 30, 5, 204, 108)
    def utiles(s, x, y): s.regla(x - 8, y + 52, -4, 196); s.abanico(x - 74, y - 26, -6, .95); s.lapiz(x + 52, y - 48, 14, AM, 1.05); s.pincel(x + 40, y - 6, -9, AZ); s.lapiz(x + 46, y + 26, 5, RO)
    def fichas(s, x, y): [s.ficha(x + u, y + v, a, c) for u, v, a, c in ((-30, -30, -14, "#93b8e2"), (36, -14, 12, "#eeb04c"), (-36, 26, 8, "#eb93a5"), (26, 40, -8, "#9fc98b"))]


def la_mesa():
    g = Escena(2000, 900, AZ)
    for x, y, a, c in ((560, 146, -3, AM), (1000, 150, 2, RO), (1440, 143, -2, AM), (214, 452, -91, RO), (1790, 440, 92, RO), (560, 752, 182, AM), (1052, 792, 199, B), (1440, 750, 177, AM)): g.silla(x, y, a, c)
    g.mantel(1000, 450, 1500, 520, 48, 24, "#f7e4e6", "#efc9d0")
    # los tres platos: cabeza, tripa y corazón
    g.platillo(560, 462, 122, AZ, 8); g.platillo(1000, 474, 122, AM, -14); g.platillo(1440, 460, 122, RO, 24)
    # lo que comparten: las tortillas, y la salsa
    g.tortillero(780, 498, 88); g.molcajete(1220, 500, 72, RO)
    g.salsa(752, 306, 38, AM, a=-62); g.salsa(846, 336, 31, VE, a=-24)
    g.disco(1214, 306, 52, B, 9, 4)
    for x, y, a in ((1196, 292, 20), (1236, 300, 60), (1208, 330, 0)): g.limon(x, y, 19, a)
    # un lugar por silla
    g.vaso(452, 270, 37, RO); g.telefono(640, 268, 12)
    g.laptop(1006, 298, 1, .84)
    g.vaso(1366, 262, 37, B, -130); g.servilletas(1520, 262, 6)
    g.disco(352, 440, 70, B, 9, 4); g.aro(352, 440, 56, 3, "#d9cfbc"); g.logo(354, 438, 1.5, -6); g.vaso(338, 566, 35, AM, 40); g.salero(330, 316)
    g.cuaderno(558, 648, -5); g.lapiz(690, 640, -64, AM)
    g.comanda(1002, 640, 96, 122, 9); g.lapiz(1102, 646, 96, AZ, .9)
    g.espejo(1440, 648, -4); g.corcholata(1330, 640, AM); g.corcholata(860, 640, RO); g.corcholata(1580, 610, AZ)
    g.nota(1628, 286, -8, AMC); g.nota(1676, 316, 7, ROC); g.nota(1638, 348, -3, AZC)
    g.disco(1654, 470, 64, B, 9, 4); g.aro(1654, 470, 51, 3, "#d9cfbc"); g.taco(1652, 468, 38, AM, 40); g.limon(1690, 496, 13, 20, True)
    g.vaso(1664, 610, 35, AM, -30)
    g.guarda("la-mesa-puesta")

def la_barra():
    g = Escena(2000, 680, RO); g.r = random.Random(11)
    # la barra de azulejo, que sigue a los dos lados
    g.d("M-40 78H2040V606H-40Z", T); g.d("M-40 78H2040V582H-40Z", B, stroke=T, stroke_width=6); g.trazo("".join(f"M{x} 112V548" for x in range(20, 2000, 68)) + "".join(f"M-40 {y}H2040" for y in range(112, 560, 73)), 3, "#ded6c7")
    for y in (78, 548): g.d(f"M-40 {y}H2040V{y + 34}H-40Z", AZ, stroke=T, stroke_width=5); g.trazo("".join(f"M{x} {y}V{y + 34}" for x in range(20, 2000, 136)), 4)
    # arriba, las bandejas: frijoles, PLANTILLAS, cebollitas, GUÍAS, rábano y pepino, OFICIO, limones
    A, w, h = 226, 252, 190
    g.bandeja(28, A, w, h, "#574640", lambda: g.frijoles(28, A, 125, 90))
    g.bandeja(318, A, w, h, "#8b8273", lambda: None, lambda: g.hojas(318, A))
    def cebollas():
        for i in range(5): g.cebollita(520 + (i % 2) * 14, A - 66 + i * 33, 4 - i * 2)
        for i in range(5): g.cebollita(704 - (i % 2) * 14, A - 54 + i * 32, 176 + i * 3)
    g.bandeja(608, A, w, h, METAL, cebollas)
    g.bandeja(898, A, w, h, "#8b8273", lambda: None, lambda: g.mapas(898, A))
    def rodajas():
        for v in range(4):
            for u in range(7): g.rodaja(1080 + u * 38 + v % 2 * 16, A - 66 + v * 44, 27, RO if (u // 2 + v) % 2 else VE)
    g.bandeja(1188, A, w, h, METAL, rodajas)
    g.bandeja(1478, A, w, h, "#8b8273", lambda: None, lambda: g.utiles(1478, A))
    g.bandeja(1768, A, w, h, METAL, lambda: [g.limon(u, v, 27, g.r.uniform(0, 90)) if i % 3 else g.limon(u, v, 27, g.r.uniform(0, 360), True) for i, (u, v) in enumerate(g.regados(1768, A, 118, 84, 47, 22))])
    def vinagre():
        for i, (u, v) in enumerate(g.regados(2058, A, 118, 84, 36, 26)): g.rodaja(u, v, 22, VE) if i % 2 else (g.disco(u, v, 22, AM, 4, 3.4), g.disco(u, v, 10, AMC, 0, 2.6))
    g.bandeja(2058, A, w, h, METAL, vinagre)
    # al frente, lo que se sirve con cuchara, y PARA TUS AGENTES
    F = 446
    g.molcajete(64, F, 80, RO)
    g.tazon(250, F + 2, 82, AM, lambda: g.trazo(f"M206 {F + 6}Q212 {F - 40} 256 {F - 42}", 8, AMC)); g.cucharon(258, F + 4, -52, AM, .92)
    g.tazon(450, F, 82, VEC, lambda: g.pico(450, F, 66)); g.cuchara(470, F - 4, -34, 1.7, VEC)
    g.bote(596, F - 26, RO); g.bote(676, F + 14, AM)
    g.tazon(842, F, 92, METAL, lambda: None); g.fichas(842, F)
    g.tazon(1040, F, 82, VE, lambda: (g.trazo(f"M996 {F + 6}Q1002 {F - 40} 1046 {F - 42}", 8, VEC), [g.plano(caja(9, 9, 1, 1), B, u, v, 30, 1, 2.2) for u, v in g.regados(1040, F, 52, 52, 22, 9, True)])); g.cucharon(1050, F + 4, -48, VE, .92)
    g.tazon(1236, F, 82, ROC, lambda: g.aros(1236, F, 66)); g.pinzas(1330, F + 24, -62)
    g.molcajete(1470, F, 84, AM)
    g.tazon(1668, F, 82, METAL, lambda: [g.nopal(u, v, g.r.uniform(-50, 50)) for u, v in g.regados(1668, F, 62, 62, 27, 15, True)] + [g.plano(caja(10, 10, 1, 1), c, u, v, 20, 1, 2.4) for c in (B, RO) for u, v in g.regados(1668, F, 58, 58, 34, 7, True)]); g.cuchara(1690, F - 6, -30, 1.7, VE)
    g.servilletas(1836, F - 6, -8); g.salero(1920, F + 34); g.salero(1962, F - 8)
    g.guarda("barra-de-salsas")

def los_recursos():
    for n, f in (("plantillas", "hojas"), ("guias", "mapas"), ("especialidad", "utiles"), ("agentes", "fichas")):
        g = Escena(320, 280, None)
        if n == "agentes": g.tazon(164, 134, 112, METAL, lambda: None); g.fichas(166, 130)
        else: g.cosa(caja(262, 200, 20), METALC, 162, 138, 0, 1, 10, 4.5); g.bandeja(162, 138, 262, 200, "#8b8273", lambda: None, lambda: getattr(g, f)(162, 138))
        g.guarda("recurso-" + n)

if __name__ == "__main__":
    la_mesa(); la_barra(); los_recursos()
