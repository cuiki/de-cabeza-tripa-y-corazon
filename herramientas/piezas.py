"""Las piezas sueltas: símbolos, herramientas de trabajo, comida, gente y adornos.

Cada pieza se dibuja alrededor del 0, 0 y cabe en un cuadro de 120. Las portadas, los gráficos y las
escenas las acomodan con `with f.en(x, y, tamaño, giro):`; la línea conserva su ancho.
"""
import functools, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from trazo import Trazo, COLOR, T, caja, curva, n1, puntos

def ovalo(rx, ry=None, x=0, y=0): ry = ry or rx; return f"M{n1(x - rx)} {n1(y)}a{n1(rx)} {n1(ry)} 0 1 1 {n1(2 * rx)} 0a{n1(rx)} {n1(ry)} 0 1 1 {n1(-2 * rx)} 0Z"
def espiral(r0, r1, vueltas, a0, n=40, k=1): return curva([((r0 + (r1 - r0) * i / n) * math.cos(math.radians(a0 + 360 * vueltas * i / n)), k * (r0 + (r1 - r0) * i / n) * math.sin(math.radians(a0 + 360 * vueltas * i / n))) for i in range(n + 1)], False)

@functools.lru_cache(None)
def _letra(cual):
    from fontTools.ttLib import TTFont
    f = TTFont(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "fonts", {"bungee": "bungee-latin-400-normal.woff2", "aleo": "aleo-latin-wght-normal.woff2"}[cual])); return f.getGlyphSet(location={"wght": 800} if cual == "aleo" else None), f.getBestCmap(), f["head"].unitsPerEm
def trazo_letras(txt, px, x=0, y=0, ancla="middle", aire=0, letra="bungee"):
    """Un texto convertido en trazo: se ve igual aunque la letra no esté instalada."""
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    gs, cm, em = _letra(letra); k = px / em; w = [gs[cm.get(ord(c), ".notdef")].width * k + aire for c in txt]; X = x - (sum(w) / 2 if ancla == "middle" else sum(w) if ancla == "end" else 0); o = ""
    for c, a in zip(txt, w): q = SVGPathPen(gs, ntos=lambda v: n1(v)); gs[cm.get(ord(c), ".notdef")].draw(TransformPen(q, (k, 0, 0, -k, X, y))); o += q.getCommands(); X += a
    return o

def mide_letras(txt, px, aire=0, letra="bungee"): gs, cm, em = _letra(letra); return sum(gs[cm.get(ord(c), ".notdef")].width * px / em + aire for c in txt)

class Piezas(Trazo):
    def letras(s, txt, px, x=0, y=0, c=T, ancla="middle"): s.mancha(trazo_letras(txt, px, x, y, ancla), c)
    def letrota(s, txt, px, x=0, y=0, c="#fffdf8", g=None, letra="bungee"):
        """Letra de color con la línea alrededor."""
        d = trazo_letras(txt, px, x, y, "middle", (g or s.g) * .9, letra); s.linea(d, 2 * (g or s.g)); s.mancha(d, c)
    def flecha(s, p, c=T, g=None, punta=1, guiones=0):
        """Una flecha por los puntos p. guiones: punteada."""
        g = g or s.g; (x0, y0), (x1, y1) = p[-2], p[-1]; m = math.hypot(x1 - x0, y1 - y0) or 1; dx, dy = (x1 - x0) / m, (y1 - y0) / m; q = p[:-1] + [(x1 - dx * g * 2, y1 - dy * g * 2)] if punta else p; d = "M" + "L".join(f"{n1(x)} {n1(y)}" for x, y in q)
        s.linea(d, g, c, "round", **({"stroke_dasharray": f"{n1(g * .1)} {n1(g * 2.1)}"} if guiones else {}))
        if punta: a, b = g * 2.7, g * 1.9; h = f"M{n1(x1)} {n1(y1)}L{n1(x1 - dx * a - dy * b)} {n1(y1 - dy * a + dx * b)}L{n1(x1 - dx * a + dy * b)} {n1(y1 - dy * a - dx * b)}Z"; s.mancha(h, c); s.linea(h, g * .7, c)
    def esquina(s, x, y, w, h, c="#ffffff"):
        """El brillo de una caja: dobla en su esquina de arriba a la izquierda y se adelgaza hacia los dos lados."""
        d, g = s.g * 1.35, s.g * .8; X, Y = x + d, y + d; r = min(9, h * .2, w * .2); a, b = min(w * .34, 46), min(h * .5, 34); q = lambda *v: " ".join(n1(i) for i in v)
        s.mancha(f"M{q(X, Y + b)}V{n1(Y + r)}Q{q(X, Y, X + r, Y)}H{n1(X + a)}Q{q(X + r + g * 2, Y + g * .8, X + r + g * .6, Y + g)}Q{q(X + g, Y + g, X + g, Y + r + g * .6)}Q{q(X + g * .8, Y + r + g * 2, X, Y + b)}Z", c)
    def punteada(s, d, c=T, g=None): g = g or s.g; s.linea(d, g, c, "round", stroke_dasharray=f"{n1(g * .1)} {n1(g * 2.1)}")
    def camino(s, d, ancho=15, color="masa"): s.linea(d, ancho + 2 * s.g, T, "round"); s.linea(d, ancho, COLOR[color][0], "round")
    def nota(s, w=40, h=38, color="yema", lineas=2, giro=0, x=0, y=0):
        """Una nota adhesiva."""
        with s.en(x, y, 1, giro):
            s.pieza(caja(-w / 2, -h / 2, w, h, 3), color, luz=0, sombra={"largo": .3, "g": s.g * 1.2})
            for i in range(lineas): s.linea(f"M{n1(-w * .26)} {n1(-h * .14 + i * h * .28)}H{n1(w * (.26 if i < lineas - 1 or lineas == 1 else .06))}", s.g * .8, punta="round")
    def plato(s, r=60, orilla="azul", fondo="papel"):
        """Un plato visto desde arriba."""
        s.pieza(ovalo(r), orilla, luz={"largo": .13, "dist": s.g * .6, "g": s.g * .7}, sombra={"largo": .3, "g": s.g * 1.4}); s.pieza(ovalo(r * .78), fondo, luz=0, sombra={"lado": 225, "largo": .3, "g": s.g})
    def charola(s, w=200, h=150, fondo="#8f8678"):
        """Una charola de la barra, vista desde arriba."""
        s.pieza(caja(-w / 2, -h / 2, w, h, 20, 2), "peltre", luz={"largo": .1, "dist": s.g * .6, "g": s.g * .8}, sombra={"largo": .3, "g": s.g * 1.6}); m = s.g * 3.6; s.pieza(caja(-w / 2 + m, -h / 2 + m, w - 2 * m, h - 2 * m, 13, 2), fondo, luz=0, sombra=0)
    def muestrario(s, colores=("nopal", "rosa", "ambar", "azul"), w=26, h=92):
        """Un abanico de colores."""
        for i, c in enumerate(colores):
            with s.en(0, h * .36, 1, -46 + i * 92 / (len(colores) - 1)): s.pieza(caja(-w / 2, -h * .86, w, h, 5), c, luz=0, sombra=0); s.linea(f"M{n1(-w / 2)} {n1(-h * .86 + h * .6)}H{n1(w / 2)}", s.g * .8); s.mancha(caja(-w / 2 + s.g / 2, -h * .86 + h * .6 + s.g * .4, w - s.g, h * .4 - s.g, 3), COLOR["papel"][0])
        s.bola(0, h * .36, 5, "peltre", luz=0, sombra=0, g=s.g * .8)
    def puesto(s, w=180, h=170, color="rosa"):
        """Un puesto de mercado con su toldo, parado en y = 0."""
        for e in (-1, 1): s.linea(f"M{n1(e * w * .42)} {n1(-h * .8)}V0", s.g * 2.6); s.linea(f"M{n1(e * w * .42)} {n1(-h * .8)}V0", s.g * .8, COLOR["barro"][0])
        s.pieza(caja(-w * .47, -h * .38, w * .94, h * .38, 5), "barro", luz=0, sombra={"largo": .3, "g": s.g * 1.6}); s.linea(f"M{n1(-w * .47)} {n1(-h * .19)}H{n1(w * .47)}", s.g * .8); n = 6; a, b = w * .92 / n, w * 1.08 / n; y0, y1 = -h, -h * .78
        for i in range(n):
            x0, x1 = -w * .46 + i * a, -w * .54 + i * b; c = color if i % 2 == 0 else "papel"; s.pieza(f"M{n1(x0)} {n1(y0)}H{n1(x0 + a)}L{n1(x1 + b)} {n1(y1)}C{n1(x1 + b)} {n1(y1 + b * .75)} {n1(x1)} {n1(y1 + b * .75)} {n1(x1)} {n1(y1)}Z", c, luz=0, sombra=0)
        s.linea(f"M{n1(-w * .54)} {n1(y1)}H{n1(w * .54)}", s.g * .8)
    # ------------------------------------------------------------ Los símbolos de las tres partes y de la base
    CORAZON = "M0 46C-18 32 -50 11 -50 -16C-50 -35 -36 -47 -21 -47C-11 -47 -4 -42 0 -33C4 -42 11 -47 21 -47C36 -47 50 -35 50 -16C50 11 18 32 0 46Z"
    CEREBRO = "M-6 38C-16 44 -32 42 -37 32C-51 32 -58 17 -50 6C-57 -8 -48 -24 -34 -25C-31 -39 -14 -45 -2 -37C9 -46 28 -43 32 -29C46 -29 55 -14 49 0C57 11 50 28 36 29C30 41 8 45 -6 38Z"
    def cabeza(s, detalle=1):
        """detalle: 1, todos los pliegues; .5, dos, para tamaños chicos; 0, ninguno."""
        s.pieza(s.CEREBRO, "azul", luz=0, sombra={"lado": 60, "largo": .3, "g": s.g * 1.8})
        if detalle == 1: s.linea("M-2 -37C-9 -27 6 -20 1 -9C-3 1 9 7 2 19"); s.linea("M-34 -25C-24 -23 -20 -13 -27 -5"); s.linea("M-50 6C-39 0 -27 9 -31 20"); s.linea("M49 0C39 -6 25 1 28 13"); s.linea("M32 -29C24 -27 20 -19 24 -11"); s.lente(-45, -9, -37, -18, 2, s.g * .8); s.lente(10, -34, 22, -33, 2, s.g * .7)
        elif detalle: s.linea("M-2 -37C-12 -25 10 -19 4 -6C0 4 14 8 9 20"); s.linea("M-31 4C-37 -11 -17 -18 -13 -6C-10 4 -23 8 -19 20"); s.lente(-45, -8, -35, -19, 2, s.g * .8)
        else: s.lente(-43, -4, -25, -19, 5, s.g * .8)
    def tripa(s, detalle=1):
        s.pieza(ovalo(46), "ambar", luz=0, sombra={"largo": .28, "g": s.g * 1.5})
        if detalle: s.linea(espiral(46, 7, 1.7, 70)); s.lente(-29, -9, -13, -26, 5, s.g * .8, COLOR["ambar"][2])
        else: s.lente(-30, -4, -9, -28, 7, s.g * .8, COLOR["ambar"][2])
    def corazon(s, color="rosa"): s.pieza(s.CORAZON, color, luz={"largo": .13, "corre": .01}, sombra={"lado": 20, "largo": .32, "g": s.g * 2.1})
    def tortilla(s, r=48, manchas=1):
        s.pieza(ovalo(r), "masa", luz={"largo": .17}, sombra={"largo": .36, "g": s.g * 1.7})
        if manchas:
            for x, y, a, q in ((-14, -10, -20, 7), (13, -20, 14, 5.5), (17, 9, 30, 7.5), (-11, 19, -8, 6), (-27, 7, 40, 4)): s.o.append(f'<ellipse cx="{n1(x * r / 48)}" cy="{n1(y * r / 48)}" rx="{n1(q * r / 48)}" ry="{n1(q * .62 * r / 48)}" transform="rotate({a} {n1(x * r / 48)} {n1(y * r / 48)})" fill="{COLOR["masa"][1]}"/>')

    # ------------------------------------------------------------ Trabajo
    def lupa(s, vidrio="azul-c"):
        s.tubo("M20 20L46 46", 13, "barro", (.1, .75)); s.linea("M27 37L37 27"); s.pieza(ovalo(36, None, -12, -12), "ambar", luz=0, sombra={"largo": .3, "g": s.g * 1.4})
        if vidrio: s.pieza(ovalo(25, None, -12, -12), vidrio, luz=0, sombra=0); s.lente(-29, -11, -13, -29, 5, s.g * .9)
    def foco(s, rayos=1):
        s.pieza("M-15 26C-15 10 -36 4 -36 -19C-36 -40 -20 -54 0 -54C20 -54 36 -40 36 -19C36 4 15 10 15 26Z", "yema", luz={"largo": .15}, sombra={"lado": 10, "largo": .3, "g": s.g * 1.8})
        s.linea("M-6 26V2C-18 0 -17 -16 -8 -15C-1 -14 -4 -2 0 -2C4 -2 1 -14 8 -15C17 -16 18 0 6 2V26"); s.pieza(caja(-16, 26, 32, 20, 5), "peltre", luz=0, sombra={"largo": .3, "g": s.g}); s.linea("M-16 36H16"); s.mancha("M-8 46H8L5 54H-5Z", T); s.linea("M-8 47H8L4 53H-4Z", s.g * .6)
        if rayos:
            for a in (-64, -32, 32, 64): x, y = math.sin(math.radians(a)), -math.cos(math.radians(a)); s.linea(f"M{n1(x * 46)} {n1(y * 46 - 18)}L{n1(x * 57)} {n1(y * 57 - 18)}", punta="round")
    def matraz(s, color="rosa"):
        F = "M-13 -44V-18L-42 32C-49 45 -41 52 -30 52H30C41 52 49 45 42 32L13 -18V-44Z"; base, osc, cla = COLOR[color]
        s.mancha(F, COLOR["azul-c"][0]); s.mancha("M-31 14C-20 6 -10 21 2 14C13 8 22 17 31 13L42 32C49 45 41 52 30 52H-30C-41 52 -49 45 -42 32Z", base); s.mancha("M42 32C49 45 41 52 30 52H-22C6 46 30 44 36 22Z", osc); s.linea("M-31 14C-20 6 -10 21 2 14C13 8 22 17 31 13", s.g * .8)
        s.linea(F); s.pieza(caja(-19, -53, 38, 11, 5), "azul-c", luz=0, sombra=0); s.lente(-31, 22, -17, -4, 3, s.g * .9)
        for x, y, r in ((-14, 33, 5), (8, 27, 3.6), (4, 41, 4.2)): s.punto(x, y, r, cla)
    def cohete(s, fuego=1):
        if fuego: s.pieza("M-13 32C-20 46 -8 48 0 66C8 48 20 46 13 32Z", "chile", luz=0, sombra=0); s.mancha("M-6 33C-9 42 -3 43 0 52C3 43 9 42 6 33Z", COLOR["yema"][0])
        for e in (-1, 1): s.pieza(f"M{e * 18} 2C{e * 38} 10 {e * 40} 28 {e * 36} 42C{e * 30} 32 {e * 20} 32 {e * 13} 33Z", "ambar", luz=0, sombra={"largo": .22, "g": s.g} if e > 0 else 0)
        C = "M0 -62C22 -44 27 -8 14 34H-14C-27 -8 -22 -44 0 -62Z"; s.pieza(C, "papel", luz=0, sombra={"lado": 10, "largo": .36, "g": s.g * 2.2}); s.pieza("M0 -62C12 -52 18 -42 20.5 -30H-20.500C-18 -42 -12 -52 0 -62Z", "rosa", luz={"largo": .16, "dist": s.g * 1.1, "g": s.g * .8}, sombra=0)
        s.bola(0, -10, 10.5, "azul", luz={"largo": .2, "dist": s.g * .8, "g": s.g * .7}, sombra=0); s.linea("M-17 22H17")
    def diana(s, flecha=1):
        s.pieza(ovalo(46), "rosa", luz=0, sombra={"largo": .3, "g": s.g * 1.6}); s.pieza(ovalo(30), "papel", luz=0, sombra=0); s.pieza(ovalo(15), "rosa", luz=0, sombra=0); s.lente(-37, -12, -18, -33, 7, s.g * .8)
        if flecha:
            s.linea("M2 -2L42 -42", s.g * 2.6, punta="round"); s.linea("M2 -2L40 -40", s.g * .9, COLOR["masa"][0]); s.pieza("M34 -34L36 -50L52 -62L53 -53L62 -52L50 -36Z", "azul", luz=0, sombra=0); s.linea("M34 -34L51 -51")
    def brujula(s, giro=38):
        s.pieza(ovalo(48), "ambar", luz={"largo": .16, "dist": s.g * .7, "g": s.g * .8}, sombra={"largo": .3, "g": s.g * 1.6}); s.pieza(ovalo(34), "papel", luz=0, sombra=0)
        for i in range(8): a = i * math.pi / 4; s.linea(f"M{n1(30 * math.sin(a))} {n1(-30 * math.cos(a))}L{n1((23 if i % 2 == 0 else 26) * math.sin(a))} {n1(-(23 if i % 2 == 0 else 26) * math.cos(a))}", s.g * .8)
        with s.en(0, 0, 1, giro): s.pieza("M0 -27L8 0H-8Z", "rosa", luz=0, sombra=0); s.pieza("M0 27L8 0H-8Z", "azul", luz=0, sombra=0)
        s.punto(0, 0, 3.4, T)
    def sirena(s, rayos=1):
        s.pieza("M-32 28V2C-32 -20 -18 -33 0 -33C18 -33 32 -20 32 2V28Z", "chile", luz={"largo": .2}, sombra={"lado": 20, "largo": .3, "g": s.g * 1.9}); s.pieza("M-9 28V6C-9 -6 9 -6 9 6V28Z", "yema", luz=0, sombra=0); s.pieza(caja(-42, 28, 84, 19, 6), "noche", luz={"largo": .1, "dist": s.g * .7, "g": s.g * .7}, sombra=0)
        if rayos:
            for a in (-72, -36, 0, 36, 72): x, y = math.sin(math.radians(a)), -math.cos(math.radians(a)); s.linea(f"M{n1(x * 46)} {n1(y * 46 + 2)}L{n1(x * 58)} {n1(y * 58 + 2)}", punta="round")
    def llave(s): s.pieza("M-9 -14C-23 -20 -28 -36 -20 -50L-8 -38L6 -42L10 -56C24 -50 28 -32 17 -19L14 -15V40C14 54 -9 54 -9 40Z", "peltre", luz={"lado": 180, "largo": .12, "dist": s.g * .7, "g": s.g * .7, "corre": -.02}, sombra={"lado": 0, "largo": .26, "g": s.g * 1.2}); s.punto(2.5, 40, 4, T)
    def desarmador(s, color="ambar"): s.pieza("M-5 -54H5L6 -44L4 0H-4L-6 -44Z", "peltre", luz=0, sombra=0); s.pieza("M-7 -4H7C15 4 9 12 13 20C17 34 15 52 0 52C-15 52 -17 34 -13 20C-9 12 -15 4 -7 -4Z", color, luz={"lado": 190, "largo": .16, "dist": s.g * .8, "g": s.g * .8}, sombra={"lado": 10, "largo": .3, "g": s.g * 1.3})
    def herramientas(s):
        with s.en(0, 0, 1, -42): s.llave()
        with s.en(0, 0, 1, 42): s.desarmador()
    def hoja(s, w=70, h=88, color="papel", renglones=4, doblez=16, titulo=1, x=0, y=0, tinta=None):
        """Una hoja con la esquina doblada. Centrada en x, y."""
        X, Y = x - w / 2, y - h / 2; base, osc, cla = COLOR[color]; q = doblez
        d = caja(X, Y, w, h, 5) if not q else f"M{n1(X + 5)} {n1(Y)}H{n1(X + w - q)}L{n1(X + w)} {n1(Y + q)}V{n1(Y + h - 5)}Q{n1(X + w)} {n1(Y + h)} {n1(X + w - 5)} {n1(Y + h)}H{n1(X + 5)}Q{n1(X)} {n1(Y + h)} {n1(X)} {n1(Y + h - 5)}V{n1(Y + 5)}Q{n1(X)} {n1(Y)} {n1(X + 5)} {n1(Y)}Z"
        s.pieza(d, color, luz=0, sombra={"largo": .4, "g": s.g * 1.5})
        if q: s.pieza(f"M{n1(X + w - q)} {n1(Y)}V{n1(Y + q - 4)}Q{n1(X + w - q)} {n1(Y + q)} {n1(X + w - q + 4)} {n1(Y + q)}H{n1(X + w)}Z", osc)
        m = w * .17; a, b = X + m, X + w - m; top = Y + h * .2
        if titulo: s.linea(f"M{n1(a)} {n1(top)}H{n1(min(b, X + w - q - 5) if q else a + (b - a) * .7)}", s.g * 1.1, T, "round")
        s.renglones(a, top + (h * .17 if titulo else 0), b - a, renglones, h * .15, tinta or osc)
    def renglones(s, x, y, w, n, paso, c=None, g=None):
        for i in range(n): s.linea(f"M{n1(x)} {n1(y + i * paso)}H{n1(x + w * (1 if i < n - 1 or n == 1 else .6))}", g or s.g * .85, c or COLOR["papel"][1], "round")
    def libreta(s, w=80, h=70, color="papel", renglones=3, lomo="azul"):
        s.pieza(caja(-w / 2, -h / 2, w, h, 6), color, luz=0, sombra={"largo": .36, "g": s.g * 1.5}); s.mancha(caja(-w / 2, -h / 2, w * .2, h, 6), COLOR[lomo][0]); s.linea(f"M{n1(-w / 2 + w * .2)} {n1(-h / 2)}V{n1(h / 2)}"); s.linea(caja(-w / 2, -h / 2, w, h, 6))
        for i in range(4): y = -h / 2 + h * (.17 + i * .22); s.linea(f"M{n1(-w / 2 - 7)} {n1(y)}H{n1(-w / 2 + 8)}", s.g * 1.9, T, "round"); s.linea(f"M{n1(-w / 2 - 6)} {n1(y)}H{n1(-w / 2 + 7)}", s.g * .6, COLOR["peltre"][0], "round")
        s.renglones(-w * .2, -h * .22, w * .58, renglones, h * .2)
    def tablilla(s, w=74, h=92, color="ambar"):
        """Un portapapeles; adentro queda la hoja en blanco."""
        s.pieza(caja(-w / 2, -h / 2, w, h, 8), "barro", luz=0, sombra=0); s.pieza(caja(-w / 2 + 8, -h / 2 + 11, w - 16, h - 19, 3), "papel", luz=0, sombra={"largo": .34, "g": s.g * 1.2}); s.pieza(f"M-15 {n1(-h / 2 + 9)}V{n1(-h / 2 - 1)}H-8C-8 {n1(-h / 2 - 11)} 8 {n1(-h / 2 - 11)} 8 {n1(-h / 2 - 1)}H15V{n1(-h / 2 + 9)}Q15 {n1(-h / 2 + 13)} 11 {n1(-h / 2 + 13)}H-11Q-15 {n1(-h / 2 + 13)} -15 {n1(-h / 2 + 9)}Z", color, luz=0, sombra=0)
    def burbuja(s, w=84, h=52, color="ambar-c", lado=1, cola=16, x=0, y=0, renglones=0):
        X, Y, r = x - w / 2, y - h / 2, min(16, h * .36); p = x - lado * w * .22; q = lambda *v: " ".join(n1(i) for i in v)
        s.pieza(f"M{q(X + r, Y)}H{n1(X + w - r)}Q{q(X + w, Y, X + w, Y + r)}V{n1(Y + h - r)}Q{q(X + w, Y + h, X + w - r, Y + h)}H{n1(p + 10)}Q{q(p, Y + h + cola * .4, p - lado * 9, Y + h + cola)}Q{q(p - lado * 5, Y + h + cola * .4, p - 9, Y + h)}H{n1(X + r)}Q{q(X, Y + h, X, Y + h - r)}V{n1(Y + r)}Q{q(X, Y, X + r, Y)}Z", color, luz={"largo": .1, "dist": s.g * 1.1, "g": s.g * .8}, sombra={"largo": .24, "g": s.g * 1.5})
        if renglones: s.renglones(X + w * .2, y - (renglones - 1) * 6, w * .6, renglones, 12, T, s.g)
    def palomita(s, color="azul"): s.pieza("M-38 4C-44 -4 -32 -16 -24 -9L-10 5L24 -33C32 -42 47 -31 40 -21L2 26C-4 34 -13 34 -19 27Z", color, luz=0, sombra={"lado": 50, "largo": .28, "g": s.g * 1.3}); s.lente(3, -3, 29, -32, 1, s.g * .7)
    def tache(s, color="chile"): s.pieza("M-34 -22C-40 -32 -26 -42 -18 -34L0 -14L18 -34C26 -42 40 -32 33 -22L14 0L33 22C40 32 26 42 18 34L0 14L-18 34C-26 42 -40 32 -33 22L-14 0Z", color, luz=0, sombra={"largo": .16, "g": s.g * 1.4}); s.lente(-29, -23, -14, -7, -1, s.g * .8)
    def lapiz(s, color="ambar", largo=100):
        a, b = -largo / 2, largo / 2; s.pieza(f"M-9 {n1(a + 12)}H9V{n1(b - 24)}L0 {n1(b)}L-9 {n1(b - 24)}Z", color, luz=0, sombra={"lado": 0, "largo": .3, "g": s.g * 1.3}); s.pieza(f"M-9 {n1(b - 24)}Q0 {n1(b - 30)} 9 {n1(b - 24)}L0 {n1(b)}Z", "masa", luz=0, sombra=0); s.mancha(f"M-3.5 {n1(b - 9)}H3.500L0 {n1(b)}Z", T)
        s.pieza(caja(-9, a, 18, 12, 5), "rosa", luz=0, sombra=0); s.pieza(caja(-10, a + 10, 20, 9, 2), "peltre", luz=0, sombra=0); s.lente(-4.5, a + 24, -4.5, b - 40, 0, s.g * .5, COLOR[color][2])
    def pincel(s, color="rosa"): s.pieza("M-5 -54C-3 -58 3 -58 5 -54L7 4H-7Z", "barro", luz=0, sombra={"lado": 0, "largo": .3, "g": s.g * .9}); s.pieza("M-9 18C-14 30 -9 44 0 56C9 44 14 30 9 18Z", color, luz={"lado": 190, "largo": .16, "dist": s.g * .7, "g": s.g * .7}, sombra=0); s.pieza(caja(-10, 2, 20, 18, 3), "peltre", luz=0, sombra=0)
    def regla(s, w=110, h=26, color="yema"):
        s.pieza(caja(-w / 2, -h / 2, w, h, 4), color, luz=0, sombra={"lado": 80, "largo": .4, "g": s.g}); n = round(w / 13)
        for i in range(1, n): x = -w / 2 + w * i / n; s.linea(f"M{n1(x)} {n1(-h / 2)}V{n1(-h / 2 + h * (.5 if i % 2 == 0 else .32))}", s.g * .75)

    # ------------------------------------------------------------ Más trabajo
    def reloj(s, correa=0):
        """Un cronómetro."""
        s.pieza(caja(-8, -56, 16, 12, 4), "peltre", luz=0, sombra=0); s.pieza(ovalo(42), "ambar", luz={"largo": .15, "dist": s.g * .7, "g": s.g * .8}, sombra={"largo": .3, "g": s.g * 1.5}); s.pieza(ovalo(30), "papel", luz=0, sombra=0); s.linea("M0 -18V0L13 9", punta="round")
        for a in (90, 180, 270): x, y = math.sin(math.radians(a)), -math.cos(math.radians(a)); s.linea(f"M{n1(x * 26)} {n1(y * 26)}L{n1(x * 20)} {n1(y * 20)}", s.g * .8)
    def ventana(s, w=104, h=80, color="papel", barra="azul-c"):
        """Una ventana de navegador."""
        s.pieza(caja(-w / 2, -h / 2, w, h, 7), color, luz=0, sombra={"largo": .36, "g": s.g * 1.5}); b = 17; s.mancha(f"M{n1(-w / 2 + 6)} {n1(-h / 2)}H{n1(w / 2 - 6)}L{n1(w / 2)} {n1(-h / 2 + 6)}V{n1(-h / 2 + b)}H{n1(-w / 2)}V{n1(-h / 2 + 6)}Z", COLOR[barra][0]); s.linea(f"M{n1(-w / 2)} {n1(-h / 2 + b)}H{n1(w / 2)}"); s.linea(caja(-w / 2, -h / 2, w, h, 7))
        for i, c in enumerate(("chile", "yema", "nopal")): s.punto(-w / 2 + 11 + i * 9, -h / 2 + b / 2 + 1, 2.7, COLOR[c][1 if c == "nopal" else 0])
    def cursor(s, color="papel"): s.pieza("M-14 -24L20 6C22 8 21 11 18 11H7L14 25C15 28 9 31 7 28L-1 14L-9 22C-11 24 -14 23 -14 20Z", color, luz=0, sombra={"lado": 80, "largo": .24, "g": s.g})
    def boton(s, w=70, h=28, color="ambar"): s.pieza(caja(-w / 2, -h / 2, w, h, 9), color, luz={"largo": .12, "dist": s.g * .9, "g": s.g * .7}, sombra={"largo": .36, "g": s.g * 1.2})
    def laptop(s, pantalla="noche", texto=1):
        s.pieza(caja(-46, -44, 92, 62, 7), "peltre", luz=0, sombra=0); s.pieza(caja(-38, -36, 76, 46, 3), pantalla, luz=0, sombra=0); s.pieza("M-58 18H58C60 28 54 34 46 34H-46C-54 34 -60 28 -58 18Z", "peltre", luz=0, sombra={"lado": 80, "largo": .4, "g": s.g}); s.linea("M-12 18C-11 24 11 24 12 18")
        if texto: s.linea("M-26 -24L-15 -14L-26 -4", c=COLOR["ambar"][0], punta="round"); s.linea("M-6 -4H12", c=COLOR["azul"][0], punta="round")
    def agente(s, c1="ambar", c2="azul", w=62, h=52):
        """La ficha de un agente: una pantallita oscura con su cursor."""
        s.pieza(caja(-w / 2, -h / 2, w, h, 10), "noche", luz={"largo": .12, "dist": s.g * .8, "g": s.g * .7}, sombra=0); s.linea(f"M{n1(-w * .24)} {n1(-h * .14)}L{n1(-w * .06)} {n1(h * .04)}L{n1(-w * .24)} {n1(h * .22)}", c=COLOR[c1][0], punta="round"); s.linea(f"M{n1(w * .05)} {n1(h * .22)}H{n1(w * .26)}", c=COLOR[c2][0], punta="round")
    def cuadro(s, w=88, h=72, marco="papel"):
        """Una imagen: el sol y dos cerros."""
        s.pieza(caja(-w / 2, -h / 2, w, h, 6), marco, luz=0, sombra=0); m = 9; X, Y, X2, Y2 = -w / 2 + m, -h / 2 + m, w / 2 - m, h / 2 - m; s.mancha(f"M{n1(X)} {n1(Y)}H{n1(X2)}V{n1(Y2)}H{n1(X)}Z", COLOR["azul-c"][0]); s.bola(X + 16, Y + 15, 7, "yema", luz=0, sombra=0, g=s.g * .8)
        u = X2 - X; s.mancha(f"M{n1(X)} {n1(Y2)}L{n1(X + u * .3)} {n1(Y2 - h * .32)}L{n1(X + u * .52)} {n1(Y2 - h * .1)}L{n1(X + u * .72)} {n1(Y2 - h * .4)}L{n1(X2)} {n1(Y2 - h * .08)}V{n1(Y2)}Z", COLOR["hoja"][0]); s.linea(f"M{n1(X)} {n1(Y2 - 1)}L{n1(X + u * .3)} {n1(Y2 - h * .32)}L{n1(X + u * .52)} {n1(Y2 - h * .1)}L{n1(X + u * .72)} {n1(Y2 - h * .4)}L{n1(X2)} {n1(Y2 - h * .08)}"); s.linea(f"M{n1(X)} {n1(Y)}H{n1(X2)}V{n1(Y2)}H{n1(X)}Z")
    def libro(s, w=24, h=80, color="azul", bandas=2):
        """El lomo de un libro, parado sobre su base en y = 0."""
        s.pieza(caja(-w / 2, -h, w, h, 4), color, luz=0, sombra={"lado": 0, "largo": .34, "g": s.g * 1.2}); s.lente(-w * .22, -h + 12, -w * .22, -h * .45, 0, s.g * .5, COLOR[color][2])
        for i in range(bandas): y = -h * (.2 + i * .1); s.linea(f"M{n1(-w / 2)} {n1(y)}H{n1(w / 2)}", s.g * .8)
    def semaforo(s, prende=None):
        s.pieza(caja(-23, -58, 46, 112, 12), "noche", luz={"largo": .09, "dist": s.g * .7, "g": s.g * .6}, sombra=0)
        for i, c in enumerate(("chile", "yema", "nopal")): s.bola(0, -36 + i * 34, 12, c if prende in (None, i) else "cafe", luz={"largo": .2, "dist": s.g * .7, "g": s.g * .7}, sombra=0)
    def eslabon(s, color="azul", w=78, h=46): s.linea(caja(-w / 2, -h / 2, w, h, h / 2), 15 + 2 * s.g); s.linea(caja(-w / 2, -h / 2, w, h, h / 2), 15, COLOR[color][0]); s.lente(-w / 2 + 4, -h / 2 + 8, -w * .05, -h / 2 - 3, 5, s.g * .7, COLOR[color][2])
    def archivero(s, w=110, h=84, color="barro"):
        s.pieza(caja(-w / 2, -h / 2, w, h, 7), color, luz=0, sombra={"largo": .34, "g": s.g * 1.6}); s.linea(f"M{n1(-w / 2)} 0H{n1(w / 2)}")
        for y in (-h / 4, h / 4): s.pieza(caja(-17, y - 9, 34, 18, 4), "crema", luz=0, sombra=0); s.linea(f"M-8 {n1(y)}H8", s.g * .8)
    def carpeta(s, w=100, h=70, color="ambar-c", x0=.12): X = -w / 2 + w * x0; s.pieza(f"M{n1(-w / 2 + 6)} {n1(-h / 2)}H{n1(X)}L{n1(X + 6)} {n1(-h / 2 - 12)}H{n1(X + 34)}L{n1(X + 40)} {n1(-h / 2)}H{n1(w / 2 - 6)}Q{n1(w / 2)} {n1(-h / 2)} {n1(w / 2)} {n1(-h / 2 + 6)}V{n1(h / 2 - 6)}Q{n1(w / 2)} {n1(h / 2)} {n1(w / 2 - 6)} {n1(h / 2)}H{n1(-w / 2 + 6)}Q{n1(-w / 2)} {n1(h / 2)} {n1(-w / 2)} {n1(h / 2 - 6)}V{n1(-h / 2 + 6)}Q{n1(-w / 2)} {n1(-h / 2)} {n1(-w / 2 + 6)} {n1(-h / 2)}Z", color, luz=0, sombra={"largo": .3, "g": s.g * 1.5})
    def barra(s, w=26, h=70, color="azul"):
        """Una barra de gráfica, parada en y = 0."""
        s.pieza(caja(-w / 2, -h, w, h, 5), color, luz=0, sombra={"lado": 0, "largo": .36, "g": s.g * 1.3}); s.lente(-w * .24, -h + 10, -w * .24, -h * .52, 0, s.g * .5, COLOR[color][2])
    def barras(s):
        """Tres barras de una gráfica, con su piso."""
        for x, h, c in ((-36, 46, "azul"), (0, 70, "ambar"), (36, 96, "rosa")):
            with s.en(x, 48): s.barra(28, h, c)
        s.linea("M-60 48H60", punta="round")
    def mapa(s, w=108, h=78):
        """Un mapa doblado en tres, con su ruta."""
        a = w / 3; q = [(-w / 2 + i * a, (-1 if i % 2 else 1) * 6) for i in range(4)]
        for i in range(3): (x0, d0), (x1, d1) = q[i], q[i + 1]; s.pieza(f"M{n1(x0)} {n1(-h / 2 + d0)}L{n1(x1)} {n1(-h / 2 + d1)}V{n1(h / 2 + d1)}L{n1(x0)} {n1(h / 2 + d0)}Z", "crema" if i % 2 == 0 else "masa", luz=0, sombra=0)
        s.linea(f"M{n1(-w * .37)} {n1(h * .22)}C{n1(-w * .1)} {n1(h * .34)} {n1(-w * .12)} {n1(-h * .24)} {n1(w * .06)} {n1(-h * .08)}S{n1(w * .2)} {n1(h * .16)} {n1(w * .28)} {n1(h * .02)}", s.g * .9, COLOR["chile"][0], "round", stroke_dasharray=f"{n1(s.g * .1)} {n1(s.g * 2.3)}"); s.bola(-w * .37, h * .22, 5, "azul", luz=0, sombra=0, g=s.g * .8)
        with s.en(w * .3, -h * .04, .5): s.alfiler()
    def alfiler(s, color="chile"): s.pieza("M0 30C-8 14 -28 4 -28 -18C-28 -36 -14 -46 0 -46C14 -46 28 -36 28 -18C28 4 8 14 0 30Z", color, luz={"largo": .13, "dist": s.g * .8, "g": s.g * .8}, sombra=0); s.bola(0, -19, 9, "papel", luz=0, sombra=0)
    def tachuela(s, color="ambar"): s.bola(0, 0, 13, color, luz={"largo": .24, "dist": s.g * .7, "g": s.g * .9}, sombra={"largo": .3, "g": s.g})
    def senal(s):
        """Un poste con dos flechas."""
        s.pieza(caja(-6, -44, 12, 104, 4), "barro", luz=0, sombra=0); s.pieza("M-30 -38H26L42 -25L26 -12H-30Q-34 -12 -34 -16V-34Q-34 -38 -30 -38Z", "azul", luz=0, sombra={"lado": 80, "largo": .3, "g": s.g * 1.1}); s.pieza("M30 -4H-26L-42 9L-26 22H30Q34 22 34 18V0Q34 -4 30 -4Z", "ambar", luz=0, sombra={"lado": 80, "largo": .3, "g": s.g * 1.1}); s.linea("M-22 -25H18", s.g * .9, punta="round"); s.linea("M22 9H-18", s.g * .9, punta="round"); s.linea("M-34 60H34", punta="round")
    def puerta(s, color="ambar"):
        s.pieza(caja(-38, -60, 76, 118, 4), "barro", luz=0, sombra=0); s.pieza(caja(-29, -51, 58, 109, 2), color, luz=0, sombra={"lado": 0, "largo": .34, "g": s.g * 1.4})
        for y in (-41, 8): s.linea(caja(-18, y, 36, 38, 3), s.g * .9)
        s.bola(20, 2, 5, "yema", luz=0, sombra=0, g=s.g * .8)
    def balanza(s, izq="rosa", der=None):
        s.linea("M0 -44V48", s.g * 2.8); s.linea("M0 -42V48", s.g * .9, COLOR["ambar"][0]); s.pieza("M-24 56C-24 44 -12 42 0 42C12 42 24 44 24 56Z", "ambar", luz=0, sombra=0); s.linea("M-46 -26L46 -42", s.g * 2.6, punta="round"); s.linea("M-45 -26L45 -42", s.g * .8, COLOR["ambar"][0], "round"); s.bola(0, -36, 7, "rosa", luz=0, sombra=0)
        for x, y in ((-46, -26), (46, -42)): s.linea(f"M{x} {y}L{x - 17} {y + 38}M{x} {y}L{x + 17} {y + 38}", s.g * .8); s.pieza(f"M{x - 22} {y + 38}H{x + 22}C{x + 20} {y + 54} {x + 10} {y + 58} {x} {y + 58}C{x - 10} {y + 58} {x - 20} {y + 54} {x - 22} {y + 38}Z", "peltre", luz=0, sombra={"lado": 60, "largo": .24, "g": s.g})
    def embudo(s, color="turquesa"): s.pieza("M-46 -40C-46 -52 46 -52 46 -40C40 -14 16 -8 12 6V36L-10 48V6C-16 -8 -40 -14 -46 -40Z", color, luz=0, sombra={"lado": 20, "largo": .28, "g": s.g * 1.8}); s.pieza(ovalo(46, 11, 0, -40), "azul-c", luz=0, sombra=0); s.lente(-34, -24, -16, -7, -2, s.g)
    def bote(s):
        """El bote de lo que no entra."""
        with s.en(-12, -36, .52, -14): s.bolita()
        with s.en(16, -40, .46, 20): s.bolita("rosa-c")
        s.pieza("M-34 -18H34L28 48C27 54 -27 54 -28 48Z", "peltre", luz=0, sombra={"lado": 20, "largo": .32, "g": s.g * 1.8}); s.linea("M-13 -4L-10 40M13 -4L10 40"); s.pieza(caja(-40, -27, 80, 13, 5), "peltre", luz=0, sombra=0)
    def bolita(s, color="papel"): s.pieza("M-34 6C-46 -10 -30 -20 -28 -32C-14 -46 0 -34 12 -40C28 -42 30 -26 40 -16C48 0 36 10 34 24C24 40 8 32 -4 40C-22 42 -30 30 -34 6Z", color, luz=0, sombra={"largo": .28, "g": s.g * 1.4}); s.linea("M-14 -20L2 -6L-8 12M18 -18L10 4L22 14")
    def cascada(s):
        s.pieza("M-56 -30C-52 -48 -34 -50 -24 -44V50H-54C-62 30 -62 0 -56 -30Z", "nopal", luz={"largo": .12}, sombra=0); s.pieza("M56 -18C52 -36 34 -40 24 -34V50H54C62 34 62 6 56 -18Z", "nopal", luz=0, sombra={"lado": 20, "largo": .3, "g": s.g * 1.8}); s.pieza("M-26 -42C-10 -52 12 -48 26 -34V46H-26Z", "azul", luz=0, sombra=0)
        for x, a, b in ((-13, -30, 12), (0, -18, 28), (13, -26, 4)): s.linea(f"M{x} {a}V{b}", s.g * .8, "#ffffff", "round")
        s.pieza("M-40 52C-54 48 -48 32 -36 36C-32 24 -14 24 -10 34C-4 24 14 24 16 34C26 26 40 32 36 42C46 44 46 54 36 56H-34C-38 56 -40 54 -40 52Z", "papel", luz=0, sombra={"lado": 80, "largo": .24, "g": s.g})
    def flor(s, color="rosa", petalos=8, r=40, centro="yema"):
        for i in range(petalos):
            with s.en(0, 0, 1, i * 360 / petalos): s.pieza(f"M0 {n1(-r * .24)}C{n1(-r * .34)} {n1(-r * .5)} {n1(-r * .3)} {n1(-r)} 0 {n1(-r)}C{n1(r * .3)} {n1(-r)} {n1(r * .34)} {n1(-r * .5)} 0 {n1(-r * .24)}Z", color, luz=0, sombra=0); s.lente(-r * .1, -r * .86, -r * .1, -r * .5, 1, s.g * .5, COLOR[color][2])
        s.bola(0, 0, r * .3, centro, luz={"largo": .22, "dist": s.g * .6, "g": s.g * .7}, sombra=0)

    # ------------------------------------------------------------ Gente. De hombros a cabeza, parada en y = 0
    PIEL = {"clara": ("#f0c39a", "#d99a72"), "miel": ("#d9a06c", "#b87a48"), "canela": ("#b97a4e", "#94582f"), "cacao": ("#8a5637", "#663a22")}
    GENTE = {"lupe": ("trenzas", "miel", "rosa"), "memo": ("bigote", "canela", "azul"), "ines": ("chongo", "clara", "ambar"), "beto": ("gorra", "miel", "turquesa"), "sol": ("chino", "cacao", "yema"), "raul": ("canas", "clara", "nopal"), "nadia": ("melena", "canela", "azul-c"), "teo": ("barba", "cacao", "chile")}
    def gente(s, quien="lupe", ropa=None, cara="feliz", base=0):
        pelo, piel, r = s.GENTE[quien]; ropa = ropa or r; P, PS = s.PIEL[piel]; N, NS, NL = COLOR["noche"]; gris = pelo == "canas"
        if gris: N, NS, NL = COLOR["peltre"]
        def p(d, c, luz=0): s.mancha(d, c); s.linea(d)
        # atrás de la cabeza
        if pelo == "chino": p("M-30 -44C-44 -50 -44 -66 -36 -72C-42 -86 -28 -98 -18 -94C-12 -106 12 -106 18 -94C28 -98 42 -86 36 -72C44 -66 44 -50 30 -44Z", N)
        if pelo == "melena": p("M-29 -28C-38 -52 -36 -98 0 -98C36 -98 38 -52 29 -28C20 -24 -20 -24 -29 -28Z", N)
        if pelo == "chongo": s.mancha(ovalo(13, 12, 0, -99), N); s.linea(ovalo(13, 12, 0, -99)); s.lente(-7, -99, -1, -106, 2, s.g * .6, NL)
        # cuello, ropa y cabeza
        s.pieza("M-43 0C-45 -22 -32 -31 -13 -33L13 -33C32 -31 45 -22 43 0Z", ropa, luz=0, sombra={"lado": 20, "largo": .3, "g": s.g * 1.6}); s.lente(-36, -11, -23, -25, 4, s.g * .7, COLOR[ropa][2])
        s.mancha("M-10 -44V-33C-10 -22 10 -22 10 -33V-44Z", PS); s.linea("M-10 -40V-33C-10 -22 10 -22 10 -33V-40")
        for e in (-1, 1): p(ovalo(5.5, 6.5, e * 26, -61), P)
        p("M-26 -68C-26 -90 26 -90 26 -68C26 -47 15 -36 0 -36C-15 -36 -26 -47 -26 -68Z", P)
        for e in (-1, 1): s.punto(e * 9.5, -62, 2.7, T, 3.5); s.punto(e * 16.5, -53, 4, "#e58270" if piel != "cacao" else "#a8553f", 3)
        boca = {"feliz": "M-7 -51Q0 -44 7 -51", "seria": "M-6 -48H6", "triste": "M-7 -46Q0 -52 7 -46", "oh": "M-3.5 -48a3.5 3.5 0 1 0 7 0a3.5 3.5 0 1 0 -7 0"}[cara]
        if pelo not in ("bigote", "barba"): s.linea(boca, s.g * .85, punta="round")
        # el pelo
        if pelo == "trenzas":
            for e in (-1, 1):
                for i, (x, y) in enumerate(((29, -47), (32, -35), (33, -23))): p(ovalo(6.5, 7.5, e * x, y), N)
                p(ovalo(5, 4, e * 33, -13.5), COLOR["yema"][0])
            p("M0 -88C-24 -92 -34 -74 -28 -54C-22 -62 -20 -74 0 -80C20 -74 22 -62 28 -54C34 -74 24 -92 0 -88Z", N); s.lente(-22, -69, -10, -82, 3, s.g * .7, NL); s.linea("M0 -88V-80", s.g * .7)
        elif pelo == "bigote": p("M-28 -60C-34 -92 -8 -96 4 -92C26 -94 32 -76 27 -60C24 -70 20 -76 12 -77C-2 -75 -18 -76 -28 -60Z", N); s.lente(-20, -76, -6, -86, 2, s.g * .7, NL); p("M0 -53C-6 -58 -14 -55 -17 -48C-11 -48 -5 -47 0 -50C5 -47 11 -48 17 -48C14 -55 6 -58 0 -53Z", N)
        elif pelo == "chongo":
            p("M-28 -58C-34 -92 34 -92 28 -58C22 -74 12 -78 -2 -78C-16 -78 -24 -70 -28 -58Z", N); s.lente(-20, -76, -6, -84, 2, s.g * .7, NL)
            for e in (-1, 1): s.bola(e * 27, -50, 3.5, "yema", luz=0, sombra=0, g=s.g * .7)
        elif pelo == "gorra": s.pieza("M-27 -70C-28 -98 28 -98 27 -70Z", "ambar", luz={"largo": .16, "dist": s.g * .8, "g": s.g * .7}, sombra=0); s.pieza("M-29 -72C-10 -78 24 -78 42 -68C44 -62 34 -62 26 -65C8 -70 -14 -69 -27 -65C-32 -65 -33 -70 -29 -72Z", "ambar", luz=0, sombra=0); s.linea("M-27 -64V-56M27 -64V-56", s.g * 1.4)
        elif pelo == "chino": p("M-28 -62C-36 -72 -28 -84 -20 -82C-14 -92 -2 -90 2 -85C8 -92 22 -90 22 -80C32 -80 34 -68 28 -62C24 -70 18 -72 12 -71C8 -76 -2 -76 -6 -71C-14 -74 -24 -70 -28 -62Z", N); s.lente(-20, -74, -11, -83, 2, s.g * .6, NL)
        elif pelo == "canas": p("M-27 -62C-37 -84 -20 -96 -6 -93C12 -100 38 -88 27 -62C26 -70 24 -75 17 -77C6 -73 -10 -73 -18 -77C-24 -74 -26 -69 -27 -62Z", N); s.lente(-22, -79, -9, -87, 2, s.g * .6, NL); s.linea(ovalo(8.5, 8, -10, -62) + ovalo(8.5, 8, 10, -62) + "M-1.5 -63H1.5", s.g * .75)
        elif pelo == "melena": p("M-28 -56C-34 -96 34 -96 28 -56C26 -70 20 -76 10 -78C-4 -70 -20 -72 -28 -56Z", N); s.lente(-21, -72, -9, -85, 3, s.g * .7, NL)
        elif pelo == "barba":
            p("M-26 -68C-27 -48 -18 -31 0 -31C18 -31 27 -48 26 -68C22 -60 19 -55 14 -55C6 -56 -6 -56 -14 -55C-19 -55 -22 -60 -26 -68Z", N); s.linea(boca.replace("-51", "-47").replace("-44", "-41"), s.g * .8, "#ffffff", "round"); p("M-27 -66C-28 -88 28 -88 27 -66C22 -78 10 -82 0 -82C-10 -82 -22 -78 -27 -66Z", N)

    # ------------------------------------------------------------ La cocina, de lado o de tres cuartos
    def chile(s, color="chile"):
        s.tubo("M22 -28C36 -30 42 -40 36 -52", 7, "nopal", None); s.pieza("M26 -20C36 -8 32 8 16 14C-6 24 -14 40 -40 48C-52 51 -58 44 -48 40C-30 28 -26 4 -12 -14C-2 -28 16 -32 26 -20Z", color, luz={"lado": 215, "largo": .2, "dist": s.g * 1.1, "g": s.g * .8}, sombra={"lado": 35, "largo": .26, "g": s.g * 1.7})
        s.pieza("M8 -26C10 -36 28 -38 34 -28C38 -20 32 -12 28 -14C24 -20 16 -24 8 -26Z", "hoja", luz=0, sombra=0)
    def limon(s, color="nopal"):
        """Medio limón, visto de frente."""
        s.pieza(ovalo(42), color, luz=0, sombra={"largo": .3, "g": s.g * 1.4}); s.pieza(ovalo(32), "yema", luz=0, sombra=0, g=s.g * .01); s.mancha(ovalo(33), "#eef3b0"); base = "#c6dc72"
        for i in range(8):
            a = math.radians(i * 45 + 22.5); x, y = 4 * math.cos(a), 4 * math.sin(a); b, c = a - .3, a + .3; s.mancha(f"M{n1(x)} {n1(y)}L{n1(28 * math.cos(b))} {n1(28 * math.sin(b))}Q{n1(33 * math.cos(a))} {n1(33 * math.sin(a))} {n1(28 * math.cos(c))} {n1(28 * math.sin(c))}Z", base)
        s.linea(ovalo(33), s.g * .8); s.lente(-22, -8, -8, -23, 4, s.g * .7)
    def gajo(s, detalle=1):
        s.pieza("M-42 -14C-36 30 36 30 42 -14Z", "nopal", luz=0, sombra=0)
        if detalle: s.pieza("M-42 -14C-28 12 28 12 42 -14C28 -22 -28 -22 -42 -14Z", "#d9e98c", luz=0, sombra=0); s.linea("M-14 -17L-10 1M14 -17L10 1", s.g * .7, "#ffffff", "round")
        else: s.mancha("M-32 -8C-20 8 20 8 32 -8Z", "#d9e98c")
    def aguacate(s): s.pieza("M0 -52C16 -52 20 -30 30 -12C44 16 28 50 0 50C-28 50 -44 16 -30 -12C-20 -30 -16 -52 0 -52Z", "hoja", luz=0, sombra=0); s.pieza("M0 -41C10 -41 13 -24 21 -8C32 14 20 39 0 39C-20 39 -32 14 -21 -8C-13 -24 -10 -41 0 -41Z", "#e6ee9c", luz=0, sombra=0); s.bola(0, 14, 15, "barro", luz={"largo": .2, "dist": s.g * .7, "g": s.g * .8}, sombra=0)
    def elote(s):
        s.pieza("M0 -56C18 -52 24 -24 20 14C18 34 -18 34 -20 14C-24 -24 -18 -52 0 -56Z", "yema", luz=0, sombra=0)
        for f in range(5):
            for c in (-1, 0, 1): x, y = c * 12.5, -36 + f * 13.5; s.pieza(caja(x - 6, y - 5.5, 12, 11, 4), "yema", luz=0, sombra=0, g=s.g * .55); s.punto(x - 1.5, y - 1.5, 1.3)
        s.linea("M0 -56C18 -52 24 -24 20 14C18 34 -18 34 -20 14C-24 -24 -18 -52 0 -56Z"); s.pieza("M-4 54C-30 50 -40 20 -30 -20C-20 0 -4 24 -4 54Z", "nopal", luz={"lado": 190, "largo": .16}, sombra=0); s.pieza("M4 54C30 50 40 20 30 -20C20 0 4 24 4 54Z", "hoja", luz=0, sombra=0); s.pieza("M0 58C-16 46 -14 22 0 8C14 22 16 46 0 58Z", "nopal", luz=0, sombra=0)
    def cebollita(s):
        for a, c, l in ((-20, "hoja", 1), (18, "nopal", .92), (-2, "hoja", 1.1)):
            with s.en(0, 10, 1, a): s.pieza(f"M-5 0C-9 -26 -6 -46 0 {n1(-66 * l)}C6 -46 9 -26 5 0Z", c, luz={"lado": 200, "largo": .2, "dist": s.g * .6, "g": s.g * .6}, sombra=0)
        s.pieza("M0 4C16 4 24 18 22 30C20 46 8 48 0 56C-8 48 -20 46 -22 30C-24 18 -16 4 0 4Z", "papel", luz=0, sombra={"largo": .3, "g": s.g * 1.4}); s.linea("M-7 16C-10 26 -8 36 -4 42M8 16C10 26 9 34 6 40", s.g * .7)
    def rabano(s):
        for a, c in ((-26, "nopal"), (26, "hoja"), (0, "hoja")):
            with s.en(0, 2, 1, a): s.pieza("M0 0C-4 -12 -16 -26 -10 -44C-6 -56 6 -56 10 -44C16 -26 4 -12 0 0Z", c, luz={"lado": 205, "largo": .18, "dist": s.g * .7, "g": s.g * .7}, sombra=0)
        s.pieza("M0 -2C20 -4 30 10 26 26C22 40 8 42 2 60C-2 42 -22 40 -26 26C-30 10 -20 -4 0 -2Z", "rosa", luz={"largo": .16}, sombra={"largo": .28, "g": s.g * 1.7})
    def nopal(s, tunas=1):
        s.pieza("M0 58C-26 58 -34 34 -26 14C-20 0 20 0 26 14C34 34 26 58 0 58Z", "nopal", luz=0, sombra={"lado": 20, "largo": .28, "g": s.g * 1.8}); s.pieza("M-20 14C-44 10 -54 -14 -42 -32C-32 -46 -10 -36 -8 -16C-6 0 -10 14 -20 14Z", "nopal", luz={"largo": .16}, sombra=0); s.pieza("M18 12C6 6 6 -20 18 -34C30 -46 48 -34 46 -14C44 6 32 18 18 12Z", "nopal", luz={"largo": .16}, sombra={"lado": 20, "largo": .28, "g": s.g * 1.5})
        for x, y in ((-28, -18), (-24, 0), (28, -20), (32, -4), (-10, 24), (10, 26), (0, 42)): s.linea(f"M{x - 3} {y - 3}L{x + 3} {y + 3}M{x + 3} {y - 3}L{x - 3} {y + 3}", s.g * .6)
        if tunas:
            for x, y, a in ((-40, -38, -20), (-16, -40, 16), (22, -44, -6), (42, -34, 26)):
                with s.en(x, y, 1, a): s.pieza("M0 6C-9 6 -10 -12 -5 -14H5C10 -12 9 6 0 6Z", "rosa", luz={"largo": .2, "dist": s.g * .5, "g": s.g * .6}, sombra=0)
    def jarrito(s, liquido="cafe"):
        s.linea("M34 -14C64 -22 62 26 32 26", 10 + 2 * s.g); s.linea("M32 -14C64 -22 62 26 30 26", 10, COLOR["barro"][0]); s.pieza("M-32 -36C-30 -20 -40 -8 -40 14C-40 40 -22 52 0 52C22 52 40 40 40 14C40 -8 30 -20 32 -36Z", "barro", luz=0, sombra={"lado": 20, "largo": .28, "g": s.g * 2}); s.mancha("M-39 6C-20 16 20 16 39 6C41 16 40 24 37 30C18 40 -18 40 -37 30C-40 24 -41 16 -39 6Z", COLOR["crema"][0]); s.linea("M-39 6C-20 16 20 16 39 6", s.g * .8); s.linea("M-37 30C-18 40 18 40 37 30", s.g * .8)
        for x, y in ((-26, 21), (-9, 25), (9, 25), (26, 21)): s.punto(x, y, 4.2, COLOR["ambar"][0])
        s.linea("M-32 -36C-30 -20 -40 -8 -40 14C-40 40 -22 52 0 52C22 52 40 40 40 14C40 -8 30 -20 32 -36Z"); s.pieza(ovalo(33, 13, 0, -38), "barro", luz=0, sombra=0); s.mancha(ovalo(23, 7.5, 0, -36), COLOR[liquido][1]); s.linea("M-23 -38C-22 -26 22 -26 23 -38"); s.lente(-31, -2, -27, -22, 1, s.g * .9, COLOR["barro"][2])
    def molcajete(s, salsa="chile"):
        s.pieza("M-34 26L-38 52C-36 58 -24 58 -22 52L-18 34ZM34 26L38 52C36 58 24 58 22 52L18 34Z", "noche", luz=0, sombra=0); s.pieza("M-54 -14C-52 26 -28 42 0 42C28 42 52 26 54 -14Z", "noche", luz=0, sombra=0); s.pieza(ovalo(54, 19, 0, -14), "#6a5650", luz=0, sombra=0); s.pieza(ovalo(42, 12.5, 0, -12), salsa, luz=0, sombra=0); s.lente(-30, -13, -8, -20, 3, s.g * .8)
        for x, y in ((-34, 14), (-20, 28), (2, 30), (22, 26), (36, 12), (-8, 18), (14, 16)): s.punto(x, y, 2, "#8d6f66")
        with s.en(26, -34, 1, 32): s.pieza("M-7 -22C-7 -30 7 -30 7 -22L11 18C11 28 -11 28 -11 18Z", "#6a5650", luz=0, sombra=0); s.lente(-3, 8, -2, -20, 1, s.g * .6, "#a89790")
    def cazuela(s, guiso="ambar"):
        for e in (-1, 1): s.linea(f"M{e * 48} -10C{e * 68} -16 {e * 68} 8 {e * 48} 6", 8 + 2 * s.g); s.linea(f"M{e * 46} -10C{e * 68} -16 {e * 68} 8 {e * 46} 6", 8, COLOR["barro"][0])
        s.pieza("M-52 -16C-52 24 -34 42 -20 42H20C34 42 52 24 52 -16Z", "barro", luz=0, sombra={"lado": 30, "largo": .26, "g": s.g * 2}); s.linea("M-48 4C-20 16 20 16 48 4", s.g * 1.1, COLOR["crema"][0]); s.pieza(ovalo(52, 18, 0, -16), "barro", luz=0, sombra=0); s.pieza(ovalo(41, 11.5, 0, -14), guiso, luz=0, sombra=0); s.lente(-30, -15, -8, -22, 3, s.g * .8, COLOR[guiso][2])
    def tortillero(s):
        s.pieza("M-50 4C-48 34 -34 46 0 46C34 46 48 34 50 4Z", "masa", luz=0, sombra={"lado": 30, "largo": .24, "g": s.g * 1.8}); s.linea("M-46 20C-20 32 20 32 46 20M-26 12L-22 40M0 14V46M26 12L22 40", s.g * .8); s.pieza("M-54 4C-40 -20 -30 -8 -22 -30C-6 -18 6 -38 20 -26C28 -10 44 -20 54 4C30 14 -30 14 -54 4Z", "papel", luz=0, sombra=0); s.pieza("M-36 -2C-34 -30 34 -34 38 -4C20 4 -18 6 -36 -2Z", "masa", luz={"largo": .16}, sombra=0)
        for x, y in ((-10, -14), (10, -18), (20, -8)): s.punto(x, y, 4, COLOR["masa"][1], 2.5)
        s.linea("M-54 4C-40 16 40 16 54 4", s.g); s.linea("M-44 8L-38 14M-20 12L-16 18M8 13L10 19M34 10L38 16", s.g * 1.1, COLOR["rosa"][0], "round")
    def salsa(s, color="chile"): s.pieza("M-11 -40H11V-26C11 -18 24 -14 24 2V46C24 54 -24 54 -24 46V2C-24 -14 -11 -18 -11 -26Z", color, luz={"lado": 190, "largo": .16}, sombra={"lado": 10, "largo": .28, "g": s.g * 1.6}); s.pieza(caja(-13, -56, 26, 18, 5), "nopal", luz=0, sombra=0); s.pieza("M-24 8H24V36H-24Z", "crema", luz=0, sombra=0); s.pieza("M0 31C-10 24 -9 14 0 13C9 14 10 24 0 31Z", color, luz=0, sombra=0, g=s.g * .7)
    def totopo(s, r=34): s.pieza(f"M0 {n1(-r)}C{n1(r * .3)} {n1(-r)} {n1(r * .95)} {n1(r * .45)} {n1(r * .9)} {n1(r * .62)}C{n1(r * .7)} {n1(r * .9)} {n1(-r * .7)} {n1(r * .9)} {n1(-r * .9)} {n1(r * .62)}C{n1(-r * .95)} {n1(r * .45)} {n1(-r * .3)} {n1(-r)} 0 {n1(-r)}Z", "ambar", luz={"lado": 205, "largo": .16, "dist": s.g * .8, "g": s.g * .8}, sombra={"lado": 60, "largo": .24, "g": s.g})
    def grano(s, color="yema", r=18): s.pieza(f"M0 {n1(r)}C{n1(-r * .5)} {n1(r * .7)} {n1(-r)} {n1(-r * .2)} {n1(-r * .8)} {n1(-r * .7)}C{n1(-r * .5)} {n1(-r * 1.05)} {n1(r * .5)} {n1(-r * 1.05)} {n1(r * .8)} {n1(-r * .7)}C{n1(r)} {n1(-r * .2)} {n1(r * .5)} {n1(r * .7)} 0 {n1(r)}Z", color, luz={"largo": .18, "dist": s.g * .6, "g": s.g * .7}, sombra=0); s.linea(f"M{n1(-r * .32)} {n1(-r * .15)}Q0 {n1(r * .25)} {n1(r * .32)} {n1(-r * .15)}", s.g * .8, punta="round")
    def hojita(s, color="hoja", r=26): s.pieza(f"M{n1(-r)} {n1(r * .5)}C{n1(-r * .9)} {n1(-r * .7)} {n1(r * .5)} {n1(-r)} {n1(r)} {n1(-r * .5)}C{n1(r * .8)} {n1(r * .5)} {n1(-r * .2)} {n1(r * .9)} {n1(-r)} {n1(r * .5)}Z", color, luz={"lado": 240, "largo": .2, "dist": s.g * .7, "g": s.g * .8}, sombra=0)
    def gota(s, color="azul", r=26): s.pieza(f"M0 {n1(-r)}C{n1(r * .3)} {n1(-r * .3)} {n1(r * .8)} 0 {n1(r * .75)} {n1(r * .42)}C{n1(r * .7)} {n1(r * 1.1)} {n1(-r * .7)} {n1(r * 1.1)} {n1(-r * .75)} {n1(r * .42)}C{n1(-r * .8)} 0 {n1(-r * .3)} {n1(-r * .3)} 0 {n1(-r)}Z", color, luz={"lado": 200, "largo": .16, "dist": s.g * .8, "g": s.g * .9}, sombra=0)
    def cilantro(s, k=1):
        s.linea("M0 34C0 14 -2 4 -2 -6", s.g * 1.2); s.pieza("M-2 -4C-14 6 -30 0 -26 -12C-36 -20 -26 -32 -16 -28C-14 -42 8 -44 12 -30C24 -34 32 -20 22 -12C28 0 10 8 -2 -4Z", "hoja", luz=0, sombra=0); s.linea("M-2 -6C-4 -16 -2 -22 0 -28M-2 -8L-14 -16M-2 -8L11 -17", s.g * .6)
    def frijol(s, color="cafe"): s.pieza("M-18 -4C-18 -18 0 -16 4 -10C10 -14 22 -10 20 2C18 16 -16 16 -18 -4Z", color, luz={"largo": .2, "dist": s.g * .6, "g": s.g * .7}, sombra=0)
    def concha(s, color="rosa-c"):
        s.pieza("M-48 24C-56 -10 -34 -36 0 -36C34 -36 56 -10 48 24C40 34 -40 34 -48 24Z", "ambar", luz=0, sombra=0); s.pieza("M-42 14C-48 -12 -30 -30 0 -30C30 -30 48 -12 42 14C34 20 26 12 20 18C12 24 4 16 -4 20C-14 24 -22 14 -30 18C-34 20 -40 18 -42 14Z", color, luz={"largo": .13}, sombra=0)
        for d in ("M0 -30C-4 -14 -4 4 -2 18", "M-14 -28C-24 -12 -26 2 -24 15", "M14 -28C24 -12 26 2 24 15"): s.linea(d, s.g * .8)
    def taco(s, detalle=1, relleno=None):
        """El taco de las tres partes: es el logo. Ocupa de -70 a 70."""
        s.pieza("M-57 38C-65 2 -33 -21 3 -21C41 -21 67 4 58 35C55 45 -45 48 -57 38Z", "masa", luz=0, sombra=0)
        P = (lambda q: q.cabeza(detalle and .5), lambda q: q.tripa(detalle), lambda q: q.corazon()) if not relleno else relleno
        with s.en(0, -19, .53): P[1](s)
        with s.en(-37, -3, .53, -20): P[0](s)
        with s.en(38, -4, .53, 24): P[2](s)
        F = "M-61 45C-66 20 -40 -1 -2 -1C36 -1 61 19 56 43C54.5 52 48 54.5 40 55C14 57 -20 57 -45 55.500C-54 55 -59.5 53 -61 45Z"; s.pieza(F, "masa", luz={"largo": .17, "dist": s.g * 1.4, "g": s.g * 1.05}, sombra={"largo": .46, "g": s.g * 2.1})
        if detalle:
            for x, y, a, r in ((-27, 26, -24, 4.5), (6, 16, 8, 3.7), (28, 33, 24, 4.2), (-7, 40, 0, 3.5), (-41, 41, -14, 2.5)): s.o.append(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .62:.1f}" transform="rotate({a} {x} {y})" fill="{COLOR["masa"][1]}"/>')

    # ------------------------------------------------------------ Vistas desde arriba, para la mesa y la barra
    def silla(s, color="ambar"):
        """Una silla pintada con su asiento de tule. El respaldo queda hacia arriba."""
        for e in (-1, 1): s.linea(f"M{e * 30} -52V-30", s.g * 2.6); s.linea(f"M{e * 30} -52V-30", s.g * .8, COLOR[color][1])
        s.pieza(caja(-46, -34, 92, 90, 15), color, luz=0, sombra={"largo": .34, "g": s.g * 1.5}); s.pieza(caja(-31, -19, 62, 60, 9), "masa", luz=0, sombra=0); s.linea("M-31 1H31M-31 21H31", s.g * .7, COLOR["masa"][1]); s.linea("M-10 -19V41M10 -19V41", s.g * .7, COLOR["masa"][1]); s.linea(caja(-31, -19, 62, 60, 9)); s.tubo("M-48 -52Q0 -68 48 -52", 15, color, (.08, .45))
    def taquito(s, que="cabeza", giro=0):
        """Un taco abierto, servido: la tortilla, su relleno y encima cebolla y cilantro."""
        s.tortilla(46, 0)
        for x, y, a in ((-29, 20, 20), (30, -19, -30), (8, 35, 0)): s.o.append(f'<ellipse cx="{x}" cy="{y}" rx="4.5" ry="2.8" transform="rotate({a} {x} {y})" fill="{COLOR["masa"][1]}"/>')
        with s.en(0, 1, .7, giro): g = s.g; s.g = g * .82; (s.cabeza(.5) if que == "cabeza" else getattr(s, que)()); s.g = g
        for x, y, a in ((-24, -19, 20), (22, 18, -15)): s.verdura(x, y, a, 1.1)
        for x, y, a in ((22, -19, 10), (-22, 19, 30)): s.cebolla(x, y, a, 1.1)
    def verdura(s, x, y, a=0, k=1):
        with s.en(x, y, k, a): s.pieza("M0 7C-3 3 -9 4 -8 -1C-11 -6 -4 -9 -2 -6C0 -11 7 -9 6 -4C11 -3 9 4 4 3C3 5 1 5 0 7Z", "hoja", luz=0, sombra=0, g=s.g * .55)
    def cebolla(s, x, y, a=0, k=1, color="papel"):
        with s.en(x, y, k, a): s.pieza(caja(-4.6, -4.6, 9.2, 9.2, 2, 0), color, luz=0, sombra=0, g=s.g * .55)
    def tacos(s, que="cabeza", orilla="azul"):
        """Un plato con tres tacos y sus limones."""
        s.plato(64, orilla); q = ((-19, -17, -12), (21, -9, 14), (-3, 24, 4))
        for x, y, a in ((-38, 26, 32), (36, 27, -40)):
            with s.en(x, y, .3, a): s.gajo(0)
        for x, y, a in q:
            with s.en(x, y, .59): s.taquito(que, a)
    def canasta(s):
        """El tortillero abierto: la canasta, la servilleta y las tortillas."""
        s.pieza(ovalo(62), "masa", luz=0, sombra={"largo": .3, "g": s.g * 1.4})
        for i in range(24): a = i * math.pi / 12; s.linea(f"M{n1(61 * math.cos(a))} {n1(61 * math.sin(a))}L{n1(50 * math.cos(a + .1))} {n1(50 * math.sin(a + .1))}", s.g * .7)
        s.pieza(ovalo(49), "barro", luz=0, sombra=0); s.pieza("M0 -58C10 -44 24 -34 58 -4C44 10 34 26 4 58C-10 44 -26 32 -58 4C-42 -12 -32 -26 0 -58Z", "papel", luz=0, sombra={"largo": .24, "g": s.g}); s.linea("M-2 -47L47 -3M50 6L6 48", s.g * .8, COLOR["rosa"][0], "round", stroke_dasharray=f"{n1(s.g * .1)} {n1(s.g * 1.7)}"); s.linea("M-4 48L-48 5M-46 -2L-4 -46", s.g * .8, COLOR["rosa"][0], "round", stroke_dasharray=f"{n1(s.g * .1)} {n1(s.g * 1.7)}")
        with s.en(3, 3): s.tortilla(35)
        with s.en(-2, -2): s.tortilla(35)
    def cuchara(s, color="turquesa", largo=66):
        """Una cuchara de peltre; el cuenco está en 0, 0 y el mango sube."""
        s.tubo(f"M0 -10V{-largo}", 7, color, (.45, .9)); s.pieza(ovalo(12, 15), color, luz={"largo": .2, "dist": s.g * .6, "g": s.g * .7}, sombra=0)
    def salsera(s, color="chile", orilla="papel", cuchara="turquesa", giro=34, semillas=0):
        """Un tazón de salsa con su cuchara adentro."""
        s.pieza(ovalo(50), orilla, luz=0, sombra={"largo": .32, "g": s.g * 1.4}); s.pieza(ovalo(38), color, luz={"largo": .2, "dist": s.g * 1.2, "g": s.g * .9}, sombra=0)
        for i in range(semillas): a = i * 2.4; r = 13 + i * 19 / max(1, semillas); s.punto(r * math.cos(a), r * math.sin(a), 2, "#fff6dc", 1.4)
        if cuchara:
            with s.en(9, 5, 1, giro): s.cuchara(cuchara)
    def molca(s, salsa="chile", giro=-40):
        """El molcajete, con su mano adentro."""
        for a in (20, 140, 260): x, y = 57 * math.cos(math.radians(a)), 57 * math.sin(math.radians(a)); s.pieza(ovalo(12, None, x, y), "noche", luz=0, sombra=0)
        s.pieza(ovalo(58), "noche", luz={"largo": .13, "dist": s.g * .7, "g": s.g * .7}, sombra=0)
        for i in range(17): a = i * 2 * math.pi / 17; r = 50 if i % 2 else 53; s.punto(r * math.cos(a), r * math.sin(a), 1.7, "#8d6f66")
        s.pieza(ovalo(43), salsa, luz={"largo": .2, "dist": s.g * 1.2, "g": s.g * .9}, sombra=0)
        for i in range(9): a = i * 2.4 + .5; r = 12 + i * 2.6; s.punto(r * math.cos(a), r * math.sin(a), 2.1, "#fff6dc", 1.4)
        with s.en(14, 10, 1, giro): s.pieza("M-8 -48C-8 -58 8 -58 8 -48L13 4C13 18 -13 18 -13 4Z", "#6a5650", luz=0, sombra=0); s.lente(-4, -4, -3, -46, 1, s.g * .7, "#a89790")
    def cafe(s, liquido="cafe", asa=30, color="barro"):
        """Un jarrito visto desde arriba."""
        with s.en(0, 0, 1, asa): s.linea("M30 -11C58 -18 58 18 30 11", 9 + 2 * s.g); s.linea("M28 -11C58 -18 58 18 28 11", 9, COLOR[color][0])
        s.pieza(ovalo(38), color, luz={"largo": .16, "dist": s.g * .5, "g": s.g * .7}, sombra={"largo": .3, "g": s.g * 1.2}); s.pieza(ovalo(26), COLOR[liquido][1] if liquido == "cafe" else liquido, luz=0, sombra=0); s.lente(-16, -4, -3, -17, 4, s.g * .8, COLOR[liquido][2])
    def agua(s, color="rosa", giro=40):
        """Un vaso de agua fresca con hielos y popote."""
        s.pieza(ovalo(38), "azul-c", luz={"largo": .18, "dist": s.g * .5, "g": s.g * .7}, sombra={"largo": .3, "g": s.g * 1.1}); s.pieza(ovalo(28), color, luz=0, sombra=0)
        for x, y, a in ((-10, 6, 20), (7, 12, -15)):
            with s.en(x, y, 1, a): s.pieza(caja(-7, -7, 14, 14, 3), "azul-c", luz=0, sombra=0, g=s.g * .7)
        with s.en(3, -3, 1, giro): s.tubo("M0 0V-58", 7, "papel", None); s.linea("M-3.5 -16L3.5 -21M-3.5 -32L3.5 -37M-3.5 -48L3.5 -53", s.g * .8, COLOR["chile"][0])
    def compu(s):
        """Una laptop abierta, el lugar del agente."""
        s.pieza(caja(-60, -64, 120, 54, 7), "noche", luz={"largo": .1, "dist": s.g * .8, "g": s.g * .7}, sombra=0); s.linea("M-38 -48L-25 -37L-38 -26", c=COLOR["ambar"][0], punta="round"); s.linea("M-14 -26H6", c=COLOR["azul"][0], punta="round"); s.linea("M20 -48H42M20 -37H34", s.g * .8, "#8d6f66", "round")
        s.pieza(caja(-64, -8, 128, 76, 9), "peltre", luz=0, sombra={"largo": .34, "g": s.g * 1.4})
        for f in range(3):
            for c in range(9): s.o.append(f'<rect x="{n1(-53 + c * 12)}" y="{n1(2 + f * 12)}" width="9" height="8.6" rx="2" fill="{COLOR["papel"][0]}" stroke="{T}" stroke-width="{n1(s.g * .5)}"/>')
        s.pieza(caja(-19, 43, 38, 19, 4), "papel", luz=0, sombra=0, g=s.g * .7)
    def telefono(s):
        s.pieza(caja(-28, -52, 56, 104, 10), "noche", luz=0, sombra=0); s.pieza(caja(-20, -43, 40, 84, 4), "papel", luz=0, sombra=0, g=s.g * .7)
        for x, h, c in ((-11, 24, "azul"), (1, 40, "ambar"), (13, 56, "rosa")): s.pieza(caja(x - 5, 33 - h, 10, h, 3), c, luz=0, sombra=0, g=s.g * .7)
    def servilletero(s):
        s.pieza(caja(-48, -30, 96, 60, 9), "peltre", luz=0, sombra={"largo": .34, "g": s.g * 1.5})
        for i in range(5): s.pieza(caja(-34 + i * 14.5, -39 - i % 2 * 3, 11, 74, 3), "papel", luz=0, sombra=0, g=s.g * .8)
    def salero(s):
        s.pieza(ovalo(22), "peltre", luz={"largo": .2, "dist": s.g * .6, "g": s.g * .8}, sombra={"largo": .3, "g": s.g * 1.1})
        for i in range(6): a = i * math.pi * 2 / 5; r = 9 if i < 5 else 0; s.punto(r * math.cos(a), r * math.sin(a), 2, T)
    def corcholata(s, color="chile"): d = "M" + "L".join(f"{n1((19 if i % 2 else 16) * math.cos(i * math.pi / 14))} {n1((19 if i % 2 else 16) * math.sin(i * math.pi / 14))}" for i in range(28)) + "Z"; s.pieza(d, color, luz=0, sombra=0); s.linea(ovalo(9), s.g * .7); s.lente(-9, -8, 1, -12, 2, s.g * .6)
    def comanda(s):
        """La hoja del pedido, recién arrancada."""
        d = "M-34 -46H34V44" + "".join(f"L{n1(34 - (i + .5) * 68 / 7)} 37L{n1(34 - (i + 1) * 68 / 7)} 44" for i in range(7)) + "Z"; s.pieza(d, "papel", luz=0, sombra=0); s.linea("M-21 -31H14", s.g * 1.1, punta="round"); s.linea("M-21 -16H20M-21 -3H8", s.g * .85, COLOR["papel"][1], "round")
        for y, c, w in ((10, "azul", 38), (20, "ambar", 30), (30, "rosa", 34)): s.linea(f"M-21 {y}h{w}", s.g * .85, COLOR[c][0], "round")
    def rodaja(s, color="nopal", r=22):
        """Una rodaja: verde es pepino; rosa, rábano."""
        s.pieza(ovalo(r), color, luz=0, sombra=0); s.mancha(ovalo(r * .76), "#eef7dc" if color == "nopal" else "#fff6f7")
        for i in range(6): a = i * math.pi / 3; s.linea(f"M{n1(r * .28 * math.cos(a))} {n1(r * .28 * math.sin(a))}L{n1(r * .5 * math.cos(a))} {n1(r * .5 * math.sin(a))}", s.g * .5, COLOR[color][0], "round")
    def aro_cebolla(s, r=16): s.linea(ovalo(r), r * .42 + 1.6 * s.g); s.linea(ovalo(r), r * .42, COLOR["rosa"][0]); s.linea(ovalo(r * 1.02), r * .12, COLOR["rosa-c"][0])
    def tira(s, w=44, h=12): s.pieza(caja(-w / 2, -h / 2, w, h, h / 2), "nopal", luz=0, sombra=0, g=s.g * .8); s.linea(f"M{n1(-w * .3)} {n1(-h * .14)}H{n1(w * .1)}", s.g * .5, COLOR["nopal"][2], "round")
    def pinzas(s): s.tubo("M-5 40C-16 10 -13 -30 -4 -52", 6, "peltre", None); s.tubo("M5 40C16 10 13 -30 4 -52", 6, "peltre", None); s.bola(0, -54, 8, "peltre", luz=0, sombra=0)
