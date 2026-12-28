"""Dibuja los gráficos del sistema en assets/graficos/ (SVG), como rótulos pintados a mano.

Uso:  pip install fonttools brotli pillow  &&  python3 herramientas/graficos.py

Cada gráfico sale en dos versiones: <nombre>.svg (horizontal) y <nombre>-vertical.svg
(para celular). Un rótulo es un letrero de papel: conserva sus colores en claro y en
oscuro. El azul es exploración; el ámbar, construcción; el rosa, el resultado y lo que se aprende.
Los dibujos sueltos están en herramientas/ilustraciones/ y aquí se les cambia el color.
En el Markdown se usan como imagen: ![Qué muestra](assets/graficos/<nombre>.svg)
"""
import io, math, os, re, sys
from html import escape
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from PIL import ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.join(AQUI, "..", "assets")

def fuente(archivo, peso, px):
    f = TTFont(os.path.join(RAIZ, "fonts", archivo))
    if "fvar" in f: f = instancer.instantiateVariableFont(f, {"wght": peso})
    f.flavor = None
    b = io.BytesIO(); f.save(b)
    return ImageFont.truetype(io.BytesIO(b.getvalue()), px * 10)

# Las letras con las que se mide si un texto cabe. Si cambian en Tipo, se cambian aquí y se vuelve a generar
CUERPO, TITULO = "aleo-latin-wght-normal.woff2", "bungee-latin-400-normal.woff2"
PX, LH = 14.4, 18
# estilo: (fuente, tamaño, espaciado en em, interlínea)
EST = {"caption": (fuente(CUERPO, 500, PX), PX, .004, LH), "fuerte": (fuente(CUERPO, 700, PX), PX, 0, LH),
       "etiqueta": (fuente(TITULO, 400, 12.5), 12.5, .01, LH), "heading-xs": (fuente(TITULO, 400, 19.2), 19.2, -.012, 23)}
LETRA = fuente(TITULO, 400, 20)
CUADRADOS = ("brujula", "foco", "matraz", "objetivo", "sirena")      # los demás dibujos son más anchos que altos

T, P, M, B = "#1a0101", "#f2efe8", "#574640", "#fffdf8"             # tinta, papel, texto secundario, blanco de la pintura
AZ, AZC, AM, AMC, RO, ROC, ROT = "#6089b8", "#c9d8e7", "#d78b15", "#f3d9a4", "#cf677d", "#f0cfd5", "#a23450"
TIPO = {"n": B, "p": B, "d": AZ, "v": AM, "e": AZC, "o": RO, "q": ROC}   # neutro, sobre una franja, exploración, construcción, experimento, resultado, oportunidad
CLASE = {"g-t": T, "g-m": M, "g-a": ROT, "r": ROT}

EN, SALE, FALTA = {}, {"carpeta": "graficos"}, set()                 # en inglés: qué dice cada texto y a dónde va. Lo llena graficos_en.py
def tr(s):
    if not EN or s in EN: return EN.get(s, s)
    if re.search("[a-zA-Z]", s) and not any(s.replace("\n", " ") in v.replace("\n", " ") for v in EN.values()): FALTA.add(s)
    return s
def ancho(s, e="caption"):
    s = tr(s); f, px, ls, _ = EST[e]
    return f.getlength(s) / f.size * px + ls * px * len(s)
def largo(s, px, ls=-.01): s = tr(s); return LETRA.getlength(s) / 200 * px + ls * px * len(s)

def partir(s, w, e="caption"):
    s = tr(s); out = []
    for parrafo in s.split("\n"):
        l = ""
        for p in parrafo.split(" "):
            if l and ancho(l + " " + p, e) > w: out.append(l); l = p
            else: l = (l + " " + p).strip()
        out.append(l)
    return out


class Lienzo:
    """Donde se dibuja lo de adentro. guarda() le pone el marco, el título y su dibujo."""
    def __init__(s, w): s.w, s.o, s.h, s.k = w, [], 0, 0

    # ---- pincel
    def baja(s, y): s.h = max(s.h, y)
    def d(s, d, c, **k): s.o.append(f'<path d="{d}" fill="{c}"' + "".join(f' {a.replace("_", "-")}="{v}"' for a, v in k.items()) + "/>")
    def trazo(s, d, w=2.6, c=T, **k): s.d(d, "none", stroke=c, stroke_width=w, stroke_linecap="round", stroke_linejoin="round", **k)
    def letra(s, x, y, txt, px, c=T, a="middle", extra=""):
        s.o.append(f'<text x="{x:g}" y="{y:g}" text-anchor="{a}" fill="{c}" style="font:400 {px:g}px Bungee,sans-serif;letter-spacing:-.01em"{extra}>{escape(tr(txt))}</text>')
    def talla(s, x, y, txt, px, c, hondo=5, giro=0):
        """Letra pintada con su sombra tallada, hacia abajo y a la izquierda."""
        b = f' stroke="{T}" stroke-width="{px * .07:.1f}" stroke-linejoin="round"'
        s.o.append(f'<g transform="translate({x:g} {y:g}) rotate({giro})">')
        for i in range(hondo, 0, -1): s.letra(-i, i, txt, px, T, extra=b + ' aria-hidden="true"')
        s.letra(0, 0, txt, px, c, extra=b + ' paint-order="stroke"'); s.o.append("</g>")
    def tabla(s, x, y, w, h, c, hondo=4, borde=2.2):
        """Una tabla pintada: cantos un poco chuecos, como cortados a mano. Cada una sale distinta."""
        j = [(2, 0, -1, 2, 0, -2, 1, 1), (0, 2, 1, 0, -2, 1, 1, -1), (1, 1, -2, 0, 1, -1, -1, 1), (1, 0, 0, 1, -1, 0, 2, -1)][s.k % 4]; s.k += 1
        q = [(x + j[0], y + j[1]), (x + w + j[2], y + j[3]), (x + w + j[4], y + h + j[5]), (x + j[6], y + h + j[7])]
        a, b, e, f = q; n = lambda p: f"{p[0]:g} {p[1]:g}"; som = lambda p: f"{p[0] - hondo:g} {p[1] + hondo:g}"
        if hondo: s.d(f"M{n(a)}L{som(a)}L{som(f)}L{som(e)}L{n(e)}L{n(f)}Z", T, stroke=T, stroke_width=borde, stroke_linejoin="round")
        s.d("M" + "L".join(n(p) for p in q) + "Z", c, stroke=T if borde else "none", stroke_width=borde, stroke_linejoin="round"); s.baja(y + h + hondo)
    def franja(s, x, y, w, h, c):
        """Una mano de pintura: orillas de brocha a los lados."""
        n = max(3, round(h / 13)); p = h / n; dx = [0, 5, 1, 7, 2, 4, 0, 6]
        izq = [f"L{x + dx[i % 8]:g} {y + h - i * p:g}L{x + dx[(i + 3) % 8]:g} {y + h - (i + .5) * p:g}" for i in range(n)]
        der = [f"L{x + w - dx[(i + 2) % 8]:g} {y + i * p:g}L{x + w - dx[(i + 5) % 8]:g} {y + (i + .5) * p:g}" for i in range(n)]
        s.d(f"M{x:g} {y:g}" + "".join(der) + f"L{x + w:g} {y + h:g}" + "".join(izq) + "Z", c); s.baja(y + h)
    def dibujo(s, n, x, y, w, mancha=AM, acento=RO):
        t = open(os.path.join(AQUI, "ilustraciones", n + ".svg"), encoding="utf8").read()
        _, _, vw, vh = map(float, re.search(r'viewBox="([^"]+)"', t)[1].split())
        t = re.sub(r"^.*?<svg[^>]*>|</svg>\s*$", "", t, flags=re.S).strip()
        for de, por in (("#112C86", T), ("#FFCF19", mancha), ("#DF2026", acento), ('"white"', f'"{B}"'), ('"#fff"', f'"{B}"')): t = t.replace(de, por)
        s.o.append(f'<g transform="translate({x:g} {y:g}) scale({w / vw:.4g})">{t}</g>'); return vh * w / vw
    def petalo(s, x, y, g, r, a, c):
        s.o.append(f'<path transform="translate({x:g} {y:g}) rotate({g:g})" d="M0 0C{a} {-r * .35:.1f} {a * .9:.1f} {-r * .8:.1f} 0 {-r:.1f}C{-a * .9:.1f} {-r * .8:.1f} {-a} {-r * .35:.1f} 0 0Z" fill="{c}"/>')
    def brinco(s, x, y, lado, k=1):
        """Las gotas de pintura que saltan a los lados del título."""
        for g, r, c in ((62, 26, AZ), (88, 20, AM), (112, 14, RO)): s.petalo(x + lado * 4 * k, y + (g - 88) * .35 * k, lado * g, r * k, 4.2 * k, c)
    def tache(s, x, y, k=1): s.o.append(f'<path transform="translate({x:g} {y:g}) scale({k:g})" d="M-9 -11Q-2 -5 1 -2Q6 -9 12 -13Q6 -5 4 1Q9 7 11 12Q4 8 0 4Q-5 10 -11 13Q-6 5 -3 0Q-7 -6 -9 -11Z" fill="{ROT}" stroke="{T}" stroke-width="1.6" stroke-linejoin="round"/>')
    def palomita(s, x, y, k=1): s.o.append(f'<path transform="translate({x:g} {y:g}) scale({k:g})" d="M-13 0Q-9 -3 -7 -3Q-5 2 -3 5Q4 -9 14 -14Q6 -4 -1 13Q-4 13 -5 12Q-8 5 -13 0Z" fill="{AZ}" stroke="{T}" stroke-width="1.6" stroke-linejoin="round"/>')
    def rayo(s, x, y, k=1): s.o.append(f'<path transform="translate({x:g} {y:g}) scale({k:g})" d="M3 -11L-7 2L-1 1L-4 11L7 -3L1 -2Z" fill="{AM}" stroke="{T}" stroke-width="1.6" stroke-linejoin="round"/>')
    def copo(s, x, y, k=1):
        a = "".join(f"M0 0L{9 * math.sin(t):.1f} {-9 * math.cos(t):.1f}M{6 * math.sin(t) - 2.6 * math.cos(t):.1f} {-6 * math.cos(t) - 2.6 * math.sin(t):.1f}L{4 * math.sin(t):.1f} {-4 * math.cos(t):.1f}L{6 * math.sin(t) + 2.6 * math.cos(t):.1f} {-6 * math.cos(t) + 2.6 * math.sin(t):.1f}" for t in [i * math.pi / 3 for i in range(6)])
        s.o.append(f'<path transform="translate({x:g} {y:g}) scale({k:g})" d="{a}" fill="none" stroke="#2f5a8c" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/>')
    def letrero(s, x, y, k=1):
        """Un poste con dos flechas: la bifurcación."""
        s.o.append(f'<g transform="translate({x:g} {y:g}) scale({k:g})">')
        s.d("M-26 76Q0 68 30 75Q2 80 -26 76Z", T)
        s.d("M-5 -6L5 -7L6 75L-4 76Z", B, stroke=T, stroke_width=3, stroke_linejoin="round"); s.d("M-3 24L-1 74L-4 74Z", T)
        for d, som, c in (("M-14 3L33 -1L47 12L34 25L-13 24Z", "M-14 3L-18 8L-17 29L30 30L34 25L-13 24Z", AZ), ("M14 33L-32 30L-46 43L-31 55L15 56Z", "M-31 55L-35 60L11 61L15 56ZM-46 43L-35 60L-31 55Z", AM)):
            s.d(som, T, stroke=T, stroke_width=3, stroke_linejoin="round"); s.d(d, c, stroke=T, stroke_width=3, stroke_linejoin="round")
        s.trazo("M-7 9L30 6", 2.6, B); s.trazo("M-26 38L6 40", 2.6, B); s.o.append("</g>")

    # ---- piezas de un diagrama
    def t(s, x, y, txt, e="caption", c="g-t", a="start", w=None):
        """Texto; y es la línea base de la primera línea. Devuelve la base de la última."""
        txt = tr(txt); _, px, ls, lh = EST[e]; c = CLASE.get(c, c)
        lineas = partir(txt, w, e) if w else txt.split("\n")
        for i, l in enumerate(lineas):
            if e in ("heading-xs", "etiqueta"): est = f'style="font:400 {px}px Bungee,sans-serif;letter-spacing:{ls}em"'
            else: est = f'class="style-caption" style="font-size:{px}px;font-weight:{700 if e == "fuerte" else 500};letter-spacing:{ls}em"'
            s.o.append(f'<text x="{x:g}" y="{y + i * lh:g}" text-anchor="{a}" fill="{c}" {est}>{escape(l)}</text>')
        y += (len(lineas) - 1) * lh; s.baja(y + 6); return y
    def par(s, x, y, tit, txt, e="caption", hueco=12):
        """Un título y, a su derecha, un texto chico. Devuelve dónde termina."""
        s.t(x, y, tit, "heading-xs"); x += ancho(tit, "heading-xs") + hueco
        s.t(x, y - (e == "etiqueta"), txt, e, "g-m"); return x + ancho(txt, e)
    def nodo(s, x, y, w, h, tipo, tit, sub=None):
        """tipo: una letra de TIPO, o x si se descartó"""
        a, b = partir(tit, w - 10, "fuerte"), partir(sub, w - 10) if sub else []
        alto = (len(a) + len(b)) * LH
        assert alto <= h - 4, (tit, sub, alto, h)
        for l, e in [(l, "fuerte") for l in a] + [(l, "caption") for l in b]: assert ancho(l, e) <= w - 5, (l, ancho(l, e), w)
        if tipo == "x": s.punteada(x, y, w, h)
        else: s.tabla(x, y, w, h, TIPO[tipo])
        yy = y + (h - alto) / 2 + 13.6; c = M if tipo == "x" else T
        s.t(x + w / 2, yy, "\n".join(a), "fuerte", c, "middle")
        if b: s.t(x + w / 2, yy + len(a) * LH, "\n".join(b), c=M if tipo in "npx" else T, a="middle")
    def punteada(s, x, y, w, h): s.trazo(f"M{x:g} {y:g}H{x + w:g}V{y + h:g}H{x:g}Z", 2, M, stroke_dasharray="1 6"); s.baja(y + h)
    def linea(s, pts, dash=False, punta=True, r=10):
        """Trazo por puntos, con esquinas redondeadas y punta de flecha. Punteado: algo que regresa."""
        c = ROT if dash else T; d = f"M{pts[0][0]:g} {pts[0][1]:g}"
        for i in range(1, len(pts) - 1):
            (x0, y0), (x1, y1), (x2, y2) = pts[i - 1:i + 2]
            l1, l2 = abs(x1 - x0) + abs(y1 - y0), abs(x2 - x1) + abs(y2 - y1)
            q = min(r, l1 / 2, l2 / 2); sg = lambda v: (v > 0) - (v < 0)
            d += f"L{x1 - sg(x1 - x0) * q:g} {y1 - sg(y1 - y0) * q:g}Q{x1:g} {y1:g} {x1 + sg(x2 - x1) * q:g} {y1 + sg(y2 - y1) * q:g}"
        x, y = pts[-1]; d += f"L{x:g} {y:g}"
        s.trazo(d, 2.4, c, **({"stroke_dasharray": "6 6"} if dash else {}))
        if punta:
            x0, y0 = pts[-2]
            if x == x0: k = -6 if y > y0 else 6; s.trazo(f"M{x - 5:g} {y + k:g}L{x:g} {y:g}L{x + 5:g} {y + k:g}", 2.4, c)
            else: k = -6 if x > x0 else 6; s.trazo(f"M{x + k:g} {y - 5:g}L{x:g} {y:g}L{x + k:g} {y + 5:g}", 2.4, c)
        for _, yy in pts: s.baja(yy + 2)
    def sobre(s, x, y, txt, c=ROT):
        """Etiqueta que interrumpe una línea; x, y es el centro."""
        w = ancho(txt, "fuerte") + 16
        s.o.append(f'<rect x="{x - w / 2:g}" y="{y - 10:g}" width="{w:g}" height="20" fill="{P}"/>'); s.t(x, y + 4.8, txt, "fuerte", c, "middle")
    def raya(s, x1, y1, x2, y2): s.trazo(f"M{x1:g} {y1:g}L{x2:g} {y2:g}", 1.6, "#b9ab95", stroke_dasharray="1 6")
    def rama(s, xs, y0, y1):
        """Une un padre (xs[0]) con sus hijos (xs[1:])."""
        m, p = y1 - 17, xs[0]; recto = p in xs[1:]
        s.linea([(p, y0), (p, y1 - 4 if recto else m - 8)], punta=recto)
        for x in xs[1:]:
            if x != p: s.linea([(p, m - 8), (p, m), (x, m), (x, y1 - 4)], r=8)

    # ---- marco y título
    def guarda(s, nombre, titulo, dibujo=None, color=AM, px=None):
        ancha = s.w > 500; m = 28 if ancha else 20; W = s.w + 2 * m; px = px or (46 if ancha else 30); r = 24 if ancha else 17
        filas = tr(titulo).split("\n"); alto = (74 if ancha else 0) + (len(filas) - 1) * px; arriba = [] ; g = Lienzo(s.w); cx = W / 2
        if ancha:
            l = max(largo(f, px) for f in filas); dw = 0 if not dibujo else 70 if dibujo == "letrero" else 74 if dibujo in CUADRADOS else 96; x0 = (W - l - dw - (14 if dw else 0)) / 2; cx = x0 + dw + (14 if dw else 0) + l / 2; y0 = 74
            if dibujo == "letrero": g.letrero(x0 + 34, 26, .74)
            elif dibujo: g.dibujo(dibujo, x0 - 4, 18, dw)
            g.brinco(cx + l / 2 + 16, y0 - 16, 1)
            if not dw: g.brinco(cx - l / 2 - 16, y0 - 16, -1)
        else:
            y0 = 124 if dibujo else 62; px = min(px, (s.w - 14) / max(largo(f, 1) for f in filas)); l = max(largo(f, px) for f in filas)
            if dibujo == "letrero": g.letrero(cx, 28, .72)
            elif dibujo: dw = 74 if dibujo in CUADRADOS else 100; g.dibujo(dibujo, cx - dw / 2, 18, dw)
            if dibujo: g.brinco(cx + 62, 56, 1, .8); g.brinco(cx - 62, 56, -1, .8)
        for i, f in enumerate(filas): g.talla(cx, y0 + i * px * 1.12, f, px, color, 6 if ancha else 4, -1.2)
        y1 = y0 + (len(filas) - 1) * px * 1.12; g.trazo(f"M{cx - l / 2 + 6:g} {y1 + px * .42:.1f}Q{cx:g} {y1 + px * .24:.1f} {cx + l / 2 - 4:g} {y1 + px * .28:.1f}", 4 if ancha else 3, RO if color != RO else AZ)
        y1 += 46 if ancha else 38; H = round(y1 + s.h + (30 if ancha else 28)); f = Lienzo(1)
        def orilla(d, r): a, b, w, h = 7 + d, 7 + d, W - 7 - d, H - 7 - d; return f"M{a + r} {b}H{w - r}Q{w - r} {b + r} {w} {b + r}V{h - r}Q{w - r} {h - r} {w - r} {h}H{a + r}Q{a + r} {h - r} {a} {h - r}V{b + r}Q{a + r} {b + r} {a + r} {b}Z"
        f.d(f"M0 0H{W}V{H}H0Z", P); f.trazo(orilla(0, r), 4 if ancha else 3); f.trazo(orilla(6 if ancha else 5, r - 1), 1.3)
        for x, y, a in ((7, 7, 135), (W - 7, 7, 225), (W - 7, H - 7, 315), (7, H - 7, 45)):
            for i, c in ((-44, AZ), (-22, AM), (0, RO), (22, AM), (44, AZ)): f.petalo(x, y, a + i, r * .92, 3.6, c)
        with open(os.path.join(RAIZ, SALE["carpeta"], nombre + ".svg"), "w", encoding="utf8") as arch:
            arch.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">\n' + "\n".join(f.o + g.o) + f'\n<g transform="translate({m} {y1:g})">\n' + "\n".join(s.o) + "\n</g>\n</svg>\n")


# ------------------------------------------------------------ 1 · La gran cascada
def cascada():
    g = Lienzo(840)
    g.par(0, 18, "Visión", "Liderazgo"); g.par(40, 56, "Objetivos de la compañía", "Liderazgo · cada trimestre")
    fin = g.par(80, 94, "Resultado del trimestre", "PM, PD y EM, con Data y Analítica") + 12
    g.linea([(12, 28), (12, 50), (32, 50)]); g.linea([(52, 66), (52, 88), (72, 88)])
    g.franja(130, 152, 556, 136, AZC); g.franja(130, 392, 556, 136, AMC)
    W = 120; X = [146, 282, 418, 554]; E = X[0] + W / 2; S = X[3] + W / 2; yd, yv, h = 204, 444, 66; cd, cv = yd + h / 2, yv + h / 2
    g.par(X[1], 184, "Exploración", "D2 · Diseñar", "etiqueta"); g.par(X[1], 424, "Construcción", "D3 · Desarrollar", "etiqueta")
    for x, (a, b) in zip(X, [("Tablero", "por validar"), ("Resumen de Diseño", "apuestas"), ("Investigación", "evidencia"), ("Especificación de Diseño", "y RFC")]): g.nodo(x, yd, W, h, "d", a, b)
    for x, (a, b) in zip(X, [("Tablero", "por construir"), ("Planeación", "de la construcción"), ("Taller de Producto", "primera versión"), ("Ciclo de desarrollo", "construcción")]): g.nodo(x, yv, W, h, "v", a, b)
    for y in (cd, cv):
        for x in X[:3]: g.linea([(x + W + 3, y), (x + W + 13, y)], r=0)
    # D1 y sus dos salidas
    g.linea([(92, 104), (92, 124), (50, 124), (50, 256)])
    g.t(0, 276, "D1 · Descubrir", "etiqueta", "g-m"); g.nodo(1, 288, 115, 54, "o", "Mapeo de Oportunidades")
    g.linea([(118, 306), (125, 306), (125, cd), (X[0] - 8, cd)]); g.t(134, 317, "Alta incertidumbre", "fuerte")
    g.linea([(54, 347), (54, yv - 5)]); g.t(66, 366, "Baja\nincertidumbre", "fuerte")
    g.nodo(1, yv, 115, h, "v", "Especificación", "y RFC"); g.t(52, yv + h + 22, "D2 ligero", "etiqueta", "g-m", "middle")
    g.linea([(120, cv), (X[0] - 8, cv)])
    # exploración entrega a construcción
    g.linea([(S, yd + h + 6), (S, 344), (E, 344), (E, yv - 5)], dash=True); g.sobre(440, 344, "Arranque · solución validada")
    # D4, D5 y lo que regresa
    x4 = 706; c4 = x4 + 60
    g.linea([(X[3] + W + 3, cv), (x4 - 8, cv)])
    g.nodo(x4, yv, 120, h, "n", "Lanzamiento", "por pasos"); g.t(c4, yv + h + 22, "D4 · Desplegar", "etiqueta", "g-m", "middle")
    g.linea([(c4, yv - 4), (c4, yd + h + 17)])
    g.nodo(x4, yd - 8, 120, h + 16, "o", "Medir y aprender", "Reporte de Impacto"); g.t(c4, yd - 18, "D5 · Demostrar", "etiqueta", "g-m", "middle")
    g.linea([(c4 + 22, 170), (c4 + 22, 88), (fin, 88)], dash=True); g.sobre((c4 + 22 + fin) / 2, 88, "Valida la estrategia")
    g.linea([(c4 - 18, 170), (c4 - 18, 126), (E, 126), (E, yd - 5)], dash=True); g.sobre(470, 126, "Nuevos hallazgos")
    g.linea([(x4 + 123, cd), (839, cd), (839, 560), (E, 560), (E, yv + h + 9)], dash=True); g.sobre(470, 560, "Mejora continua")
    g.baja(572); g.guarda("cascada", "La gran cascada", "cascada")

    g = Lienzo(350)
    g.par(0, 18, "Visión", "Liderazgo")
    g.t(34, 56, "Objetivos de la compañía", "heading-xs"); g.t(34, 75, "Liderazgo · cada trimestre", c="g-m")
    g.letra(68, 114, "Resultado del trimestre", 17.4, a="start"); g.t(68, 133, "PM, PD y EM, con Data y Analítica", c="g-m")
    g.linea([(12, 28), (12, 50), (28, 50)]); g.linea([(46, 84), (46, 108), (62, 108)])
    g.linea([(84, 143), (84, 160), (175, 160), (175, 176)])
    g.t(175, 196, "D1 · Descubrir", "etiqueta", "g-m", "middle"); g.nodo(92, 206, 166, 44, "o", "Mapeo de Oportunidades")
    g.linea([(86, 228), (76, 228), (76, 272)], punta=False); g.linea([(260, 228), (276, 228), (276, 272)], punta=False)
    g.t(76, 290, "Alta incertidumbre", "fuerte", a="middle"); g.t(276, 290, "Baja incertidumbre", "fuerte", a="middle")
    g.linea([(76, 298), (76, 316)]); g.linea([(276, 298), (276, 565)])
    g.franja(0, 320, 168, 334, AZC); g.t(14, 346, "Exploración", "heading-xs"); g.t(14, 364, "D2 · Diseñar", "etiqueta", "g-m")
    for i, (a, b) in enumerate([("Tablero", "por validar"), ("Resumen de Diseño", "apuestas"), ("Investigación", "evidencia"), ("Especificación", "y RFC")]):
        y = 376 + i * 68; g.nodo(11, y, 146, 48, "d", a, b)
        if i: g.linea([(84, y - 13), (84, y - 4)], r=4)
    g.nodo(202, 572, 146, 60, "v", "Especificación y RFC", "D2 ligero")
    g.linea([(84, 656), (84, 694), (175, 694), (175, 720)]); g.linea([(276, 640), (276, 694), (175, 694)], punta=False); g.sobre(175, 672, "Arranque")
    g.franja(0, 726, 350, 196, AMC); g.par(14, 754, "Construcción", "D3 · Desarrollar", "etiqueta")
    D = [("Tablero", "por construir"), ("Planeación", "de la construcción"), ("Taller de Producto", "primera versión"), ("Ciclo de desarrollo", "construcción")]
    for (x, y), (a, b) in zip([(16, 768), (194, 768), (16, 850), (194, 850)], D): g.nodo(x, y, 144, 52, "v", a, b)
    g.linea([(163, 794), (184, 794)]); g.linea([(266, 827), (266, 836), (88, 836), (88, 846)], r=4); g.linea([(163, 876), (184, 876)])
    g.linea([(175, 926), (175, 942)]); g.nodo(92, 948, 166, 50, "n", "Lanzamiento por pasos", "D4 · Desplegar"); g.linea([(175, 1005), (175, 1022)])
    g.nodo(92, 1028, 166, 50, "o", "Medir y aprender", "D5 · Demostrar"); g.linea([(175, 1085), (175, 1102)], dash=True)
    g.t(175, 1122, "Lo aprendido regresa", "fuerte", "r", "middle")
    for i, (a, b) in enumerate([("Al resultado", "valida la estrategia"), ("A explorar", "nuevos hallazgos"), ("A construir", "mejora continua")]): g.nodo(i * 120, 1136, 110, 64, "x", a, b)
    g.guarda("cascada-vertical", "La gran cascada", "cascada")


# ------------------------------------------------------------ 2 · La cadencia
def cadencia():
    def ciclo(g, x, y, sp, cd, n):
        xc = x + sp + 14
        g.t(x, y + 18, f"Ciclo {n}", "heading-xs")
        g.rayo(x + 6, y + 39); g.t(x + 18, y + 44, "Sprint · 3 semanas", c="g-m"); g.t(xc - 2, y + 44, "Cierre", c="g-m")
        yy = y + 84
        for tit, tipo, a, b in (("Exploración", "d", "Validar qué construir", "Aprendizajes"), ("Construcción", "v", "Construir bien", "Deuda técnica"), ("Todo el equipo", "n", "Junta diaria", "+ 2 retros")):
            if n == 1: g.t(x, yy - 9, tit, "etiqueta", "g-m")
            g.nodo(x + 4, yy, sp - 4, 48, tipo, a); g.nodo(xc, yy, cd, 48, "e" if tipo == "d" else "n", b); yy += 86
        return yy - 34
    g = Lienzo(840)
    for n in (1, 2, 3): fin = ciclo(g, (n - 1) * 286, 0, 154, 100, n)
    x2, x3 = 286 + 168 + 50, 572 + 16
    for x in (277, 563): g.raya(x, 4, x, fin + 2)
    g.linea([(x2, fin + 34), (x2, fin + 10)]); g.t(x2 + 38, fin + 54, "Mapeo de Oportunidades", "fuerte", a="end"); g.t(x2 + 38, fin + 72, "del siguiente trimestre", c="g-m", a="end")
    g.linea([(x3, fin + 34), (x3, fin + 10)]); g.t(576, fin + 54, "Punto de control", "fuerte"); g.t(576, fin + 72, "¿Las apuestas siguen siendo válidas?", c="g-m", w=262)
    g.copo(794, 11); g.copo(222, 11); g.copo(508, 11); g.guarda("cadencia", "Ciclos del trimestre")
    g = Lienzo(350); y = ciclo(g, 0, 0, 236, 100, 1) + 34; g.copo(300, 11)
    for n in (2, 3):
        g.t(0, y + 18, f"Ciclo {n}", "heading-xs"); g.nodo(4, y + 32, 232, 40, "n", "Sprint"); g.nodo(250, y + 32, 100, 40, "e", "Cierre")
        if n == 2: g.linea([(308, y + 102), (308, y + 82)]); g.t(350, y + 122, "Mapeo de Oportunidades", "fuerte", a="end"); g.t(350, y + 140, "del siguiente trimestre", c="g-m", a="end")
        else: g.linea([(18, y + 102), (18, y + 82)]); g.t(0, y + 122, "Punto de control", "fuerte"); g.t(0, y + 140, "¿Las apuestas siguen siendo válidas?", c="g-m")
        y += 170
    g.guarda("cadencia-vertical", "Ciclos del\ntrimestre")


# ------------------------------------------------------------ 3 · Anatomía del árbol
NIV = [("Métrica Norte", "Es contexto, no un nivel del árbol. Mide a toda la compañía y confirma tarde.", "brujula"),
       ("Resultado", "Cambio de comportamiento que Producto se compromete a mover. Uno por trimestre.", "objetivo"),
       ("Oportunidades", "Problemas del usuario que, si se resuelven, mueven el resultado.", "sirena"),
       ("Soluciones", "Mínimo dos por oportunidad. En azul van a exploración; en ámbar, a construcción.", "foco"),
       ("Experimentos", "La prueba más chica que valida una solución en exploración. Uno a la vez.", "matraz")]
SOL = [("d", "A", "a probar"), ("x", "B", "no elegida"), ("v", "C", "a construir"), ("x", "D", "no elegida"), ("d", "E", "a probar"), ("x", "F", "no elegida")]
def dib(g, n, x, y, alto):
    """Un dibujo por su alto, centrado en x."""
    w = alto if n in CUADRADOS else alto * 200 / 150
    g.dibujo(n, x - w / 2, y, w)

def anatomia():
    g = Lienzo(840); H = 122
    for i, (a, b, d) in enumerate(NIV):
        y = i * H
        if i: g.raya(0, y, 840, y)
        dib(g, d, 30, y + 12, 44); g.t(66, y + 41, a, "heading-xs", w=170) if i else (g.t(66, y + 31, "Métrica\nNorte", "heading-xs"))
        g.t(0, y + 74, b, c="g-m", w=236 if i < 4 else 222)
    n = lambda i: i * H + 34
    g.nodo(469, n(0), 152, 54, "v", "Cuentas activas", "indicador rezagado")
    g.linea([(545, n(1) - 4), (545, n(0) + 62)], dash=True)
    g.nodo(469, n(1), 152, 54, "o", "Resultado", "indicador adelantado")
    O = [350, 546, 742]; g.rama([545] + O[:1] + [545] + O[2:], n(1) + 58, n(2)); O[1] = 545
    for i, x in enumerate(O): g.nodo(x - 68, n(2), 136, 54, "q", f"Oportunidad {i + 1}", "+ hipótesis causal")
    for i, x in enumerate(O):
        g.rama([x, x - 49, x + 49], n(2) + 58, n(3))
        for k in (0, 1): t, l, e = SOL[i * 2 + k]; g.nodo(x - 49 - 43 + 98 * k, n(3), 86, 54, t, "Solución " + l, e)
    for k, x in enumerate((O[0] - 49, O[2] - 49)):
        g.linea([(x, n(3) + 58), (x, n(4) - 4)]); g.nodo(x - 60, n(4), 120, 54, "e", f"Experimento {k + 1}", "hipótesis y meta")
    g.baja(5 * H - 2); g.guarda("anatomia-del-arbol", "Árbol de oportunidades")

    g = Lienzo(350); Y = []; y = 0
    for i, (a, b, d) in enumerate(NIV):
        if i: g.raya(0, y, 350, y)
        dib(g, d, 28, y + 10, 40); g.t(62, y + 36, a, "heading-xs"); f = g.t(0, y + 70, b, c="g-m", w=345); Y.append(f + 22); y = f + 22 + (114 if i == 3 else 54) + 24
    g.nodo(99, Y[0], 152, 54, "v", "Cuentas activas", "indicador rezagado"); g.nodo(99, Y[1], 152, 54, "o", "Resultado", "indicador adelantado")
    for i, x in enumerate((86, 264)): g.nodo(x - 76, Y[2], 152, 54, "q", f"Oportunidad {i + 1}", "+ hipótesis causal")
    for i in range(4): t, l, e = SOL[i]; g.nodo((10, 188)[i // 2], Y[3] + i % 2 * 64, 152, 50, t, "Solución " + l, e)      # cada columna es una oportunidad
    g.nodo(4, Y[4], 124, 54, "e", "Experimento 1", "hipótesis y meta")
    g.guarda("anatomia-del-arbol-vertical", "Árbol de\noportunidades")


# ------------------------------------------------------------ 4 · Solicitud contra problema
def solicitud():
    L = [("Lanzar el módulo de pagos", "ya es una solución"), ("Mejorar la experiencia", "no se puede medir"), ("Hacer lo que pidió el cliente", "no es estrategia")]
    R = [("No entiende su reporte de cobro", "problema"), ("Tarda en ver los adeudos vencidos", "fricción"), ("No sabe cómo reportar a su mesa directiva", "necesidad")]
    def col(g, x, w, y, tit, tipo, L, abajo, color, ver, det):
        c = x + w / 2; n = (w - 32) / 3; X = [x + 4 + n / 2 + i * (n + 14) for i in range(3)]; H = 118
        (g.tache if tipo == "x" else g.palomita)(x + 14, y + 13, 1.05); g.t(x + 36, y + 20, tit, "heading-xs")
        g.nodo(c - 98, y + 42, 196, 40, "o", "Resultado del trimestre"); g.rama([c] + X, y + 86, y + 122)
        for q, (a, b) in zip(X, L):
            g.nodo(q - n / 2, y + 122, n, H, tipo, a, b); g.linea([(q, y + 126 + H), (q, y + 146 + H)])
            g.t(q, y + 168 + H, abajo, "heading-xs" if tipo == "x" else "fuerte", "r" if tipo == "x" else "g-t", "middle")
        yy = y + 188 + H; g.tabla(x + 4, yy, w - 4, 88, color); g.t(x + 20, yy + 27, "¿Qué experimento lo valida?"); g.t(x + 20, yy + 47, ver, "fuerte"); g.t(x + 20, yy + 67, det)
    A = ("Solicitudes", "x", L, "¿?", ROC, "No se puede definir.", "No hay problema ni hipótesis que probar.")
    Z = ("Problemas del usuario", "q", R, "Soluciones", AZC, "Se define fácil.", "Hay un problema y una hipótesis causal.")
    g = Lienzo(840); col(g, 0, 404, 0, *A); col(g, 436, 404, 0, *Z); g.raya(421, 4, 421, 392); g.guarda("solicitud-o-problema", "¿Qué es una oportunidad?", px=42)
    g = Lienzo(350); col(g, 0, 350, 0, *A); g.raya(4, 418, 346, 418); col(g, 0, 350, 444, *Z); g.guarda("solicitud-o-problema-vertical", "¿Qué es una\noportunidad?")


# ------------------------------------------------------------ 5 · Los pasos de la sesión
def pasos():
    PRE = [("PM define el resultado", "con Liderazgo"), ("Cada rol prepara", "sus oportunidades, con evidencia")]
    SES = [("PM presenta el resultado", "Solo se hacen preguntas para aclararlo."), ("El equipo mapea oportunidades", "Sin filtro inicial: se trata de abrir el espacio."),
           ("PM prioriza las oportunidades", "Por su impacto en el resultado y su evidencia."), ("El equipo propone soluciones", "Mínimo dos por oportunidad."),
           ("PM define la bifurcación", "Alta incertidumbre, a exploración. Baja, a construcción.")]
    POS = [("El árbol del trimestre", ""), ("La lista de iniciativas", ""), ("Un resumen de las apuestas", "para todo el equipo")]
    def lista(g, x, y, w, L):
        for a, b in L:
            y = g.t(x, y, a, "fuerte", w=w)
            if b: y = g.t(x, y + 18, b, w=w)
            y += 30
        return y
    def sesion(g, x, y, w, alto=66):
        """Cinco letreros, uno por paso, con una flecha entre ellos."""
        for i, (a, b) in enumerate(SES):
            pm = a.startswith("PM"); g.tabla(x, y, w, alto, ROC if pm else AZC); g.talla(x + 28, y + alto / 2 + 11, str(i + 1), 30, RO if pm else AZ, 3)
            n = len(partir(b, w - 70)); yy = y + (alto - (1 + n) * 18) / 2 + 13.6; g.t(x + 58, yy, a, "fuerte"); g.t(x + 58, yy + 18, b, w=w - 70)
            if i < 4: g.linea([(x + w / 2, y + alto + 5), (x + w / 2, y + alto + 14)])
            y += alto + 20
        return y - 20
    g = Lienzo(840); X = 238; W = 364
    f = sesion(g, X, 34, W); m = (34 + f) / 2; g.t(X + W / 2, 18, "En la sesión", "heading-xs", a="middle")
    g.tabla(4, m - 92, 196, 184, B); g.t(20, m - 60, "Antes", "heading-xs"); lista(g, 20, m - 32, 170, PRE)
    g.tabla(642, m - 92, 196, 184, AM); g.t(658, m - 60, "Entregable", "heading-xs"); lista(g, 658, m - 32, 170, POS)
    g.dibujo("cohete", 676, m + 112, 126); g.dibujo("lupa", 42, m + 112, 116)
    g.linea([(203, m), (X - 9, m)]); g.linea([(X + W + 3, m), (633, m)]); g.guarda("pasos-de-la-sesion", "Mapeo de oportunidades", px=42)
    g = Lienzo(350)
    g.tabla(4, 0, 346, 142, B); g.t(20, 32, "Antes", "heading-xs"); lista(g, 20, 60, 310, PRE); g.linea([(175, 147), (175, 160)])
    g.t(175, 186, "En la sesión", "heading-xs", a="middle"); f = sesion(g, 4, 200, 346, 68); g.linea([(175, f + 6), (175, f + 22)])
    y = f + 28; g.tabla(4, y, 346, 154, AM); g.t(20, y + 32, "Entregable", "heading-xs"); lista(g, 20, y + 60, 310, POS); g.dibujo("cohete", 226, y + 6, 116)
    g.guarda("pasos-de-la-sesion-vertical", "Mapeo de\noportunidades")


# ------------------------------------------------------------ 6 · La Bifurcación
RUTAS = [("Lanzar para aprender", "Versión chica, grupo chico, umbral y fecha de cierre.", "matraz", AZC, AM, RO), ("Exploración completa", "Resumen, investigación y especificación antes de construir.", "lupa", AZ, AM, RO),
         ("Directo", "Se hace, se anota y se audita una muestra.", "cohete", AMC, AM, RO), ("D2 ligero", "RFC y Especificación de Diseño aprobados en el arranque.", "herramientas", AM, "#f6dfae", AZ)]
def rutas():
    """Qué tanto sabemos contra qué pasa si nos equivocamos: cuatro rutas en dos carriles."""
    def celda(g, x, y, w, h, i, px, dw):
        n, txt, di, c, m, a = RUTAS[i]; g.tabla(x, y, w, h, c, 7, 2.5)
        alto = dw * .75; dw *= .62 if di == "matraz" else 1; g.dibujo(di, x + w / 2 - dw / 2, y + 12, dw, m, a)
        ls, l = [], ""
        for p in n.split():
            if l and largo(l + " " + p, px) > w - 18: ls.append(l); l = p
            else: l = (l + " " + p).strip()
        yy = y + 12 + alto + px + 6
        for q in ls + [l]: g.letra(x + w / 2, yy, q, px); yy += px * 1.12
        g.t(x + w / 2, yy + 3, txt, a="middle", w=w - 22)
    def eje(g, x0, y0, x1, y1):
        g.trazo(f"M{x0} {y1}Q{x0 - 1.5} {(y0 + y1) / 2} {x0} {y0}M{x0 - 7} {y0 + 10}L{x0} {y0}L{x0 + 7} {y0 + 10}", 4)
        g.trazo(f"M{x0} {y1}Q{(x0 + x1) / 2} {y1 + 1.5} {x1} {y1}M{x1 - 10} {y1 - 7}L{x1} {y1}L{x1 - 10} {y1 + 7}", 4)
    def vertical(g, x, y, px): g.o.append(f'<g transform="translate({x} {y:g}) rotate(-90)">'); g.letra(0, 0, "Incertidumbre", px); g.o.append("</g>")
    no = "No mueve el resultado o no hay evidencia."
    g = Lienzo(840); x, y, w, h, s = 220, 28, 290, 204, 22
    for i in range(4): celda(g, x + i % 2 * (w + s), y + i // 2 * (h + s), w, h, i, 20, 132)
    for i, t in enumerate(("Fácil de arreglar", "Cuesta caro")): g.letra(x + i * (w + s) + w / 2, y - 12, t, 14.5)
    X, W = 46, 150; g.punteada(X, y, W, 2 * h + s); g.dibujo("descartar", X + 17, y + 122, 116, ROC, RO); g.letra(X + W / 2, y + 236, "No entra", 20); g.t(X + W / 2, y + 260, no, a="middle", w=W - 20)
    eje(g, 26, y - 14, 836, y + 2 * h + s + 24); vertical(g, 12, y + h + s / 2, 16)
    g.letra(430, y + 2 * h + s + 50, "Qué pasa si nos equivocamos", 16); g.baja(y + 2 * h + s + 54); g.guarda("rutas", "La Bifurcación", "letrero")
    g = Lienzo(350); x, y, w, h, s = 38, 26, 146, 236, 16
    for i in range(4): celda(g, x + i % 2 * (w + s), y + i // 2 * (h + s), w, h, i, 15.6, 104)
    for i, t in enumerate(("Se arregla", "Cuesta caro")): g.letra(x + i * (w + s) + w / 2, y - 10, t, 13)
    b = y + 2 * h + s; eje(g, 18, y - 10, 348, b + 20); vertical(g, 8, y + h + s / 2, 13); g.letra(186, b + 42, "Qué pasa si nos equivocamos", 13)
    g.punteada(4, b + 62, 342, 100); g.dibujo("descartar", 16, b + 72, 104, ROC, RO); g.letra(232, b + 100, "No entra", 18); g.t(232, b + 122, no, a="middle", w=190)
    g.guarda("rutas-vertical", "La Bifurcación", "letrero")


# ------------------------------------------------------------ 7 · El sistema, Fiel y Ephemeris
def pinza():
    Q = [("Cabeza, Tripa y Corazón", "Cómo se decide y quién vota.", AM), ("Fiel", "Qué se decidió, quién y por qué.", AZ), ("Ephemeris", "Qué pasó, junto a lo que se había planeado.", RO)]
    F = ["el plan y el voto", "el contexto para todos"]
    def cel(g, x, y, w, h, a, b, c):
        g.tabla(x, y, w, h, c, 7, 2.5); la, lb = partir(a, w - 24, "heading-xs"), partir(b, w - 28); alto = len(la) * 23 + 4 + len(lb) * 18; yy = y + (h - alto) / 2 + 18
        g.t(x + w / 2, yy, "\n".join(la), "heading-xs", a="middle"); g.t(x + w / 2, yy + len(la) * 23 + 2, "\n".join(lb), a="middle")
    g = Lienzo(840); w, h, s = 218, 124, 90
    for i, q in enumerate(Q): cel(g, 6 + i * (w + s), 0, w, h, *q)
    for i, f in enumerate(F):
        x = 6 + w + i * (w + s); g.linea([(x + 6, h / 2), (x + s - 16, h / 2)]); ls = partir(f, s - 16, "fuerte"); g.t(x + s / 2 - 4, h / 2 - 12 - (len(ls) - 1) * 18, "\n".join(ls), "fuerte", a="middle")
    c = lambda i: 6 + i * (w + s) + w / 2
    g.linea([(c(2), h + 14), (c(2), h + 54), (c(0), h + 54), (c(0), h + 16)], dash=True); g.sobre(c(1), h + 54, "la deriva regresa como evidencia"); g.baja(h + 66); g.guarda("tres-piezas", "Las tres piezas")
    g = Lienzo(350); w, h, s = 268, 104, 58
    for i, q in enumerate(Q): cel(g, 82, i * (h + s), w, h, *q)
    for i, f in enumerate(F): y = h + i * (h + s); g.linea([(104, y + 13), (104, y + s - 7)]); g.t(118, y + s / 2 + 8, f, "fuerte")
    y = 2 * (h + s) + h / 2; g.linea([(68, y), (40, y), (40, h / 2), (68, h / 2)], dash=True)
    g.o.append(f'<g transform="translate(26 {(y + h / 2) / 2:g}) rotate(-90)">'); g.t(0, 0, "la deriva regresa como evidencia", "fuerte", "r", "middle"); g.o.append("</g>"); g.guarda("tres-piezas-vertical", "Las tres piezas")


# ------------------------------------------------------------ 8 · Ejemplo del árbol
def ejemplo():
    OUT = "Del 40 % al 60 % de administradores nuevos generan su primer reporte en 14 días"
    R = [dict(op="Activación incompleta", de="El administrador nuevo no termina de configurar sin ayuda.", sub=[("Pasos poco claros", None), ("Se bloquea en la estructura", "sin soluciones aún")],
              sol=[("v", "Lista de primeros pasos"), ("d", "Guía interactiva")], exp=[None, "70 % de quienes la ven completan el paso (hoy, 55 %)"]),
         dict(op="Desconfianza en los datos", de="No entiende cómo se calcula su reporte de cobro.", sub=[("Pendiente vs. vencido", None), ("La gráfica engaña", "sin soluciones aún")],
              sol=[("v", "Globos de ayuda en cada campo"), ("v", "“¿Cómo se calcula esto?”")], exp=[None, None]),
         dict(op="Baja adopción de módulos", de="Lleva más de 6 meses y no usa módulos que le ahorrarían tiempo.", sub=None,
              sol=[("d", "Campaña de reactivación"), ("d", "Avisos de funciones")], exp=["30 % abre el módulo en una semana", "25 % hace clic en 7 días"])]
    alto = lambda a, b, w: (len(partir(a, w - 10, "fuerte")) + (len(partir(b, w - 10)) if b else 0)) * 18 + 16
    lado = lambda w: (w - 18) / 2
    def medidas(L, w):
        m = lado(w)
        return dict(op=max(alto(r["op"], r["de"], w - 4) for r in L), sub=max([alto(a, b, m) for r in L for a, b in r["sub"] or []] or [0]),
                    sol=max(alto(a, None, m) for r in L for _, a in r["sol"]), exp=max([alto("", e, m) - 18 for r in L for e in r["exp"] if e] or [0]))
    S = 38
    def bloque(g, x, y, w, r, A):
        c = x + 2 + w / 2; m = lado(w); X = [x + 4 + m / 2, x + w - m / 2]
        g.nodo(x + 4, y, w - 4, A["op"], "q", r["op"], r["de"]); y0 = y + A["op"] + 4; y = y0 - 4 + S; p = c
        if r["sub"]:
            g.rama([c] + X, y0, y)
            for q, (a, b) in zip(X, r["sub"]): g.nodo(q - m / 2, y, m, A["sub"], "x" if b else "q", a, b)
            y0 = y + A["sub"] + 4; p = X[0]
        if A["sub"]: y += A["sub"] + S
        g.rama([p] + X, y0, y)
        for q, (t, a) in zip(X, r["sol"]): g.nodo(q - m / 2, y, m, A["sol"], t, a)
        y0 = y + A["sol"] + 4; y = y0 + S - 14
        for q, e in zip(X, r["exp"]):
            if e:
                g.linea([(q, y0 + 1), (q, y - 4)]); g.tabla(q - m / 2, y, m, A["exp"], AZC); n = len(partir(e, m - 10)); g.t(q, y + (A["exp"] - n * 18) / 2 + 13.6, e, a="middle", w=m - 10)
        return y + (A["exp"] + 4 if any(r["exp"]) else 14 - S)
    g = Lienzo(840); w = 268
    g.nodo(220, 0, 400, 66, "o", "Resultado del Q2 2026", OUT); g.rama([420, 2 + w / 2, 420, 840 - w / 2 + 2], 70, 110)
    for i, r in enumerate(R): bloque(g, i * 286, 110, w, r, medidas(R, w))
    g.guarda("ejemplo-del-arbol", "Activación en 14 días", "objetivo", px=42)
    g = Lienzo(350); g.nodo(4, 0, 346, 68, "o", "Resultado del Q2 2026", OUT); y = 72
    for i, r in enumerate(R):
        if i: g.raya(4, y + 20, 346, y + 20); y += 40
        else: g.linea([(177, 73), (177, 94)]); y = 100
        y = bloque(g, 0, y, 350, r, medidas([r], 350))
    g.guarda("ejemplo-del-arbol-vertical", "Activación\nen 14 días", "objetivo")


# ------------------------------------------------------------ 9 · La célula fractal
def celula():
    DIS = ["Producto", "Diseño", "Ingeniería"]
    CEL = [("Célula A", "mueve el resultado 1"), ("Célula B", "mueve el resultado 2"), ("Otra célula", "mismo sistema, otro resultado")]
    def dibuja(W, ancha, nombre, titulo):
        g = Lienzo(W); gap = 12 if ancha else 8; izq = 230 if ancha else 10
        n = (W - izq - (12 if ancha else 10) - 2 * gap) / 3; X = [izq + i * (n + gap) for i in range(3)]
        g.tabla(4, 0, W - 4, 116, AMC); g.t(20, 32, "Lo que comparten todas", "heading-xs"); m = (W - 40 - 14) / 2
        for i, (a, b, t) in enumerate([("Evidencia", "lo que sabemos", "d"), ("Estrategia", "NSM y resultados", "v")]): g.nodo(22 + i * (m + 14), 48, m, 50, t, a, b)
        g.linea([(W / 2, 122), (W / 2, 143)])
        y0 = 150; alto = 84 if ancha else 118; paso = alto + 16; fin = y0 + 3 * paso - 16
        for x, d in zip(X, DIS):                                 # los gremios cruzan las células
            g.d(f"M{x:g} {y0 - 1:g}H{x + n:g}V{fin + (56 if ancha else 60):g}L{x + n * .84:g} {fin + (50 if ancha else 55):g}L{x + n * .66:g} {fin + (57 if ancha else 61):g}L{x + n * .4:g} {fin + (51 if ancha else 55):g}L{x + n * .2:g} {fin + (57 if ancha else 61):g}L{x:g} {fin + (52 if ancha else 56):g}Z", ROC)
            g.t(x + n / 2, fin + (32 if ancha else 26), "Gremio de " + d if ancha else "Gremio de\n" + d, "fuerte", a="middle")
        g.baja(fin + 60)
        for i, (a, b) in enumerate(CEL):
            y = y0 + i * paso; otra = i == 2
            if otra: g.punteada(2, y, W - 4, alto)
            else: g.trazo(f"M3 {y + 1:g}L{W - 3} {y:g}L{W - 2} {y + alto - 1:g}L2 {y + alto:g}Z", 2.4)
            c = "g-m" if otra else "g-t"
            if ancha: g.t(18, y + 38, a, "heading-xs", c); g.t(18, y + 60, b, c="g-m")
            else: g.o.append(f'<rect x="5" y="{y + 4:g}" width="{W - 10}" height="40" fill="{P}"/>'); g.t(12, y + 30, a, "heading-xs", c); g.t(W - 10, y + 30, b if not otra else "otro resultado", c="g-m", a="end")
            for x, d in zip(X, DIS):
                yy = y + (alto - 48) / 2 if ancha else y + 56; q = 12 if ancha else 6
                if otra: g.punteada(x + q, yy, n - 2 * q, 48)
                else: g.nodo(x + q, yy, n - 2 * q, 46, "p", d)
        g.guarda(nombre, titulo, color=RO)
    dibuja(840, True, "celula-fractal", "La célula fractal"); dibuja(350, False, "celula-fractal-vertical", "La célula fractal")


# ------------------------------------------------------------ 10 · La jerarquía de métricas
def jerarquia():
    N = [("v", "Métrica Norte", "resultado de negocio", "brujula"), ("o", "Resultado del trimestre", "comportamiento del usuario", "objetivo")]
    def dibuja(W, w, xs, h, nombre, titulo):
        g = Lienzo(W); c = W / 2
        for i, (t, a, b, d) in enumerate(N):
            y = i * 124; g.nodo(c - w / 2, y, w, 72, t, a, b); dib(g, d, c - w / 2 - 34, y + 8, 56)
            if not i: g.linea([(c, y + 77), (c, y + 120)])
        o = (W - 2 * 16 - 8) / 3 if W < 500 else 180
        g.rama([c] + xs, 201, 262)
        for x in xs: g.nodo(x - o / 2, 262, o, h, "q", "Oportunidad", "un problema del usuario")
        g.guarda(nombre, titulo)
    dibuja(840, 280, [190, 420, 650], 64, "jerarquia-de-metricas", "Jerarquía de métricas"); dibuja(350, 222, [57, 175, 293], 78, "jerarquia-de-metricas-vertical", "Jerarquía de\nmétricas")


# ------------------------------------------------------------ 11 · El ciclo de las 5Ds
CINCO = [("D1", "Descubrir", "el problema, con evidencia", "lupa", AZC), ("D2", "Diseñar", "las apuestas y la solución", "foco", AZ), ("D3", "Desarrollar", "construir con poco riesgo", "herramientas", AMC),
         ("D4", "Desplegar", "lanzar por pasos", "cohete", AM), ("D5", "Demostrar", "medir qué cambió", "objetivo", RO)]
def ciclo5():
    g = Lienzo(840); w = 144
    for i, (n, a, b, d, c) in enumerate(CINCO):
        x = 6 + i * 173; g.tabla(x, 0, w, 176, c, 6, 2.5); g.talla(x + 32, 38, n, 24, B, 3); dib(g, d, x + w / 2, 46, 58); g.letra(x + w / 2, 130, a, 17); g.t(x + w / 2, 150, b, a="middle", w=w - 14)
        if i < 4: g.linea([(x + w + 4, 88), (x + 164, 88)])
    x0, x4 = 6 + w / 2, 6 + 4 * 173 + w / 2
    g.linea([(x4, 188), (x4, 216), (x0, 216), (x0, 190)], dash=True); g.sobre(420, 216, "lo aprendido regresa"); g.baja(228); g.guarda("ciclo-5ds", "El ciclo de las 5Ds")
    g = Lienzo(350)
    for i, (n, a, b, d, c) in enumerate(CINCO):
        y = i * 110; g.tabla(46, y, 302, 84, c, 5, 2.5); g.talla(80, y + 52, n, 26, B, 3); g.t(112, y + 38, a, "heading-xs"); g.t(112, y + 60, b); dib(g, d, 316, y + 18, 46 if d in CUADRADOS else 34)
        if i < 4: g.linea([(196, y + 91), (196, y + 104)])
    g.linea([(38, 482), (18, 482), (18, 42), (38, 42)], dash=True); g.o.append('<g transform="translate(8 262) rotate(-90)">'); g.t(0, 0, "lo aprendido regresa", "fuerte", "r", "middle"); g.o.append("</g>"); g.guarda("ciclo-5ds-vertical", "El ciclo de las 5Ds")


# ------------------------------------------------------------ 12 · Evidencia y las 5D
def evidencia():
    D = [("D1 · Descubrir", "el problema"), ("D2 · Diseñar", "la solución"), ("D5 · Demostrar", "lo que cambió")]
    g = Lienzo(840); g.nodo(220, 0, 400, 76, "d", "Motor de Evidencia", "investigación continua"); g.dibujo("lupa", 92, -6, 112); g.rama([420, 190, 420, 650], 81, 150)
    for x, (a, b) in zip((190, 420, 650), D): g.nodo(x - 92, 150, 184, 66, "e", a, b)
    g.guarda("evidencia-y-fases", "Evidencia todo el tiempo", px=40)
    g = Lienzo(350); g.nodo(4, 0, 344, 66, "d", "Motor de Evidencia", "investigación continua"); g.rama([175, 58, 175, 292], 71, 134)
    for x, (a, b) in zip((58, 175, 292), D): g.nodo(x - 54, 134, 106, 84, "e", a.replace(" · ", "\n"), b)
    g.guarda("evidencia-y-fases-vertical", "Evidencia\ntodo el tiempo", "lupa")


# ------------------------------------------------------------ 13 · Generativo o evaluativo
def tipos():
    R = [("Generativo", "espacio del problema", "¿Qué vale la pena resolver?", "lupa", AZC), ("Evaluativo", "espacio de la solución", "¿Esta solución resuelve?", "matraz", AMC)]
    def hoja(g, x, y, w, a, b, c, d, col): g.tabla(x, y, w, 176, col, 7, 2.5); dib(g, d, x + w / 2, y + 14, 66); g.t(x + w / 2, y + 108, a, "heading-xs", a="middle"); g.t(x + w / 2, y + 130, b, a="middle"); g.t(x + w / 2, y + 152, c, "fuerte", a="middle")
    g = Lienzo(840); g.nodo(280, 0, 280, 54, "n", "¿Qué necesito saber?"); g.rama([420, 212, 628], 59, 118)
    for x, q in zip((52, 468), R): hoja(g, x, 118, 320, *q)
    g.guarda("tipos-de-research", "Dos tipos de investigación")
    g = Lienzo(350); g.nodo(65, 0, 220, 50, "n", "¿Qué necesito saber?"); g.linea([(175, 55), (175, 76)])
    for i, q in enumerate(R): hoja(g, 24, 82 + i * 200, 306, *q)
    g.guarda("tipos-de-research-vertical", "Dos tipos de\ninvestigación")


# ------------------------------------------------------------ 14 · De datos a aprendizajes
def piramide():
    Q = [("Aprendizajes", "implicación que permite decidir", RO), ("Hallazgos", "patrones con N≥3", AM), ("Datos", "observaciones crudas: citas, métricas", AZ)]
    def dibuja(W, cx, base, alto, nombre, titulo, lado):
        g = Lienzo(W); n = 3; tope = base * (.36 if lado else .54)
        for i, (a, b, c) in enumerate(Q):
            y = i * (alto + 14); f = lambda q: tope + (base - tope) * q / (3 * alto + 28); w0, w1 = f(y), f(y + alto)
            d = f"M{cx - w0 / 2:g} {y}H{cx + w0 / 2:g}L{cx + w1 / 2:g} {y + alto}H{cx - w1 / 2:g}Z"
            g.o.append(f'<path transform="translate(-6 6)" d="{d}" fill="{T}" stroke="{T}" stroke-width="2.5" stroke-linejoin="round"/>'); g.d(d, c, stroke=T, stroke_width=2.5, stroke_linejoin="round"); g.baja(y + alto + 6)
            m = y + alto / 2 + 7; g.t(cx, m if lado else m - 12, a, "heading-xs", a="middle")
            if lado: g.trazo(f"M{cx + (w0 + w1) / 4 + 8:g} {y + alto / 2}H{lado - 12}", 2, M, stroke_dasharray="1 6"); g.t(lado, y + alto / 2 + 5, b, "fuerte")
            else: g.t(cx, m + 9, b, a="middle", w=(w0 + w1) / 2 - 26)
        return g, nombre, titulo
    g, n, t = dibuja(840, 270, 480, 82, "datos-a-insights", "De datos a aprendizajes", 560)
    g.guarda(n, t)
    g, n, t = dibuja(350, 178, 334, 104, "datos-a-insights-vertical", "De datos a\naprendizajes", 0); g.guarda(n, t)


# ------------------------------------------------------------ 15 · Growth y Data, y la voz del cliente
def fila(nombre, titulo, pasos, alimenta=False):
    """Una fila de pasos. En el celular baja. alimenta: el último paso se nutre del anterior."""
    n = len(pasos); g = Lienzo(840); s = 34; u = 96 if alimenta else s; w = (840 - 6 - s * (n - 2) - u) / n; x = 6
    for i, (t, a, b) in enumerate(pasos):
        g.nodo(x, 0, w, 78, t, a, b); ult = i == n - 2 and alimenta; q = u if i == n - 2 else s
        if i < n - 1: g.linea([(x + w + 5, 39), (x + w + q - 9, 39)], dash=ult)
        if ult: g.t(x + w + q / 2 - 2, 27, "alimenta", "fuerte", "r", "middle")
        x += w + q
    g.guarda(nombre, titulo, px=42)
    g = Lienzo(350); y = 0
    for i, (t, a, b) in enumerate(pasos):
        g.nodo(4, y, 344, 62, t, a, b); ult = i == n - 2 and alimenta; q = 48 if ult else 28
        if i < n - 1: g.linea([(176, y + 69), (176, y + 62 + q - 5)], dash=ult)
        if ult: g.t(190, y + 62 + q / 2 + 6, "alimenta", "fuerte", "r")
        y += 62 + q
    g.guarda(nombre + "-vertical", titulo.replace(" al ", "\nal ").replace(" del ", "\ndel "))
def disciplinas():
    fila("metrica-al-arbol", "De la métrica al árbol", [("v", "NSM", None), ("o", "Resultado del trimestre", None), ("e", "Métricas y experimentos", None), ("d", "Reporte de Impacto", None), ("q", "Árbol de oportunidades", None)], alimenta=True)
    fila("voz-del-cliente", "La voz del cliente", [("n", "Tickets y conversaciones", None), ("q", "Categorización etnográfica", None), ("e", "Evidencia cualitativa", None), ("d", "Motor de Evidencia", None)])


# ------------------------------------------------------------ 16 · Las plantillas de investigación
def papeles():
    H = [("e", "Ficha de Prueba", "una por cada prueba"), ("e", "Estrategia de Análisis", "cómo se procesa el dato"), ("o", "Reporte de Hallazgos", "se anexa a la iniciativa")]
    g = Lienzo(840); g.nodo(250, 0, 340, 66, "d", "Plan de Investigación", "documento padre, por iniciativa"); X = [142, 420, 698]; g.rama([420] + X, 71, 130)
    for x, (t, a, b) in zip(X, H): g.nodo(x - 118, 130, 236, 64, t, a, b)
    g.linea([(142, 199), (142, 226)]); g.nodo(24, 232, 236, 64, "n", "Notas de Sesión", "una por sesión moderada"); g.guarda("plantillas-de-research", "Un plan y sus anexos")
    g = Lienzo(350); g.nodo(4, 0, 344, 62, "d", "Plan de Investigación", "documento padre, por iniciativa"); g.linea([(20, 67), (20, 336)], punta=False)
    for y, x, (t, a, b) in zip((86, 236, 310), (48, 48, 48), H): g.linea([(20, y + 26), (42, y + 26)], r=0); g.nodo(x, y, 300, 56, t, a, b)
    g.linea([(76, 147), (76, 188), (96, 188)]); g.nodo(102, 160, 246, 56, "n", "Notas de Sesión", "una por sesión moderada"); g.guarda("plantillas-de-research-vertical", "Un plan y\nsus anexos")


if __name__ == "__main__":
    for f in (cascada, cadencia, anatomia, solicitud, pasos, rutas, pinza, ejemplo, celula, jerarquia, ciclo5, evidencia, tipos, piramide, disciplinas, papeles): f()
    sys.path.insert(0, AQUI); import graficos_marco                  # los 26 que siguen usan estas mismas piezas y las portadas
    for f in graficos_marco.TODOS: f()
    print(sum(n.endswith(".svg") for n in os.listdir(os.path.join(RAIZ, "graficos"))), "archivos en assets/graficos")
