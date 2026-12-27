"""Dibuja los gráficos del marco en assets/graficos/ (SVG).

Uso:  pip install fonttools brotli pillow  &&  python3 herramientas/graficos.py

Cada gráfico sale en dos versiones: <nombre>.svg (horizontal, 840 px) y
<nombre>-vertical.svg (350 px, para celular). No llevan colores ni tipografía:
los ponen las clases .g-* de assets/styles.css y .style-* de assets/tipo.css,
así siguen al tema claro u oscuro. En el Markdown se usan como imagen:
![Qué muestra](assets/graficos/<nombre>.svg)
"""
import io, os
from html import escape
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from PIL import ImageFont

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")

def fuente(archivo, peso, px):
    f = TTFont(os.path.join(RAIZ, "fonts", archivo))
    if "fvar" in f: f = instancer.instantiateVariableFont(f, {"wght": peso})
    f.flavor = None
    b = io.BytesIO(); f.save(b)
    return ImageFont.truetype(io.BytesIO(b.getvalue()), px * 10)

# Las letras con las que se mide si un texto cabe. Si cambian en Tipo, se cambian aquí y se vuelve a generar
CUERPO, TITULO = "aleo-latin-wght-normal.woff2", "bungee-latin-400-normal.woff2"
# estilo de Tipo: (fuente, tamaño, espaciado en em, interlínea del gráfico)
EST = {"caption": (fuente(CUERPO, 500, 13.33), 13.33, .008, 18),
       "overline": (fuente(CUERPO, 500, 13.33), 13.33, .065, 18),
       "heading-xs": (fuente(TITULO, 400, 19.2), 19.2, -.012, 25)}

def ancho(s, e="caption"):
    f, px, ls, _ = EST[e]
    return f.getlength(s.upper() if e == "overline" else s) / 10 + ls * px * len(s)

def partir(s, w, e="caption"):
    out = []
    for parrafo in s.split("\n"):
        l = ""
        for p in parrafo.split(" "):
            if l and ancho(l + " " + p, e) > w: out.append(l); l = p
            else: l = (l + " " + p).strip()
        out.append(l)
    return out


class Lienzo:
    def __init__(s, w): s.w, s.o, s.h = w, [], 0

    def baja(s, y): s.h = max(s.h, y)

    def caja(s, x, y, w, h, c, r=8):
        s.o.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" class="{c}"/>'); s.baja(y + h)

    def t(s, x, y, txt, e="caption", c="g-t", a="start", w=None):
        """Texto; y es la línea base de la primera línea. Devuelve la base de la última."""
        lh = EST[e][3]
        ls = partir(txt, w, e) if w else txt.split("\n")
        for i, l in enumerate(ls):
            s.o.append(f'<text x="{x:g}" y="{y + i * lh:g}" class="style-{e} {c}" text-anchor="{a}">{escape(l)}</text>')
        y += (len(ls) - 1) * lh; s.baja(y + 6)
        return y

    def par(s, x, y, tit, txt, e="caption", hueco=14):
        """Un título y, a su derecha, un texto chico. Devuelve dónde termina."""
        s.t(x, y, tit, "heading-xs"); x += ancho(tit, "heading-xs") + hueco
        s.t(x, y - (e == "overline"), txt, e, "g-m"); return x + ancho(txt, e)

    def nodo(s, x, y, w, h, tipo, tit, sub=None):
        """tipo: n neutro · p papel, sobre una franja · d Discovery · v Delivery · x descartado"""
        s.caja(x, y, w, h, "g-" + tipo)
        a, b = partir(tit, w - 8), partir(sub, w - 8) if sub else []
        alto = (len(a) + len(b)) * 18
        assert alto <= h - 6, (tit, sub, alto, h)
        for l in a + b: assert ancho(l) <= w - 6, (l, ancho(l), w)
        yy = y + (h - alto) / 2 + 13.5
        oscuro = "g-tv" if tipo == "v" else "g-t"; claro = "g-mv" if tipo == "v" else "g-m"
        if tipo == "x": oscuro = "g-m"
        s.t(x + w / 2, yy, "\n".join(a), c=oscuro, a="middle")
        if b: s.t(x + w / 2, yy + len(a) * 18, "\n".join(b), c=claro, a="middle")

    def linea(s, pts, dash=False, punta=True, r=10):
        """Trazo por puntos, con esquinas redondeadas y punta de flecha al final."""
        d = f"M{pts[0][0]:g} {pts[0][1]:g}"
        for i in range(1, len(pts) - 1):
            (x0, y0), (x1, y1), (x2, y2) = pts[i - 1:i + 2]
            l1, l2 = abs(x1 - x0) + abs(y1 - y0), abs(x2 - x1) + abs(y2 - y1)
            q = min(r, l1 / 2, l2 / 2); sg = lambda v: (v > 0) - (v < 0)
            d += f"L{x1 - sg(x1 - x0) * q:g} {y1 - sg(y1 - y0) * q:g}Q{x1:g} {y1:g} {x1 + sg(x2 - x1) * q:g} {y1 + sg(y2 - y1) * q:g}"
        x, y = pts[-1]; d += f"L{x:g} {y:g}"
        s.o.append(f'<path d="{d}" class="g-l{" g-b" if dash else ""}"/>')
        if punta:
            x0, y0 = pts[-2]
            if x == x0: k = -5 if y > y0 else 5; s.o.append(f'<path d="M{x - 4.5:g} {y + k:g}L{x:g} {y:g}L{x + 4.5:g} {y + k:g}" class="g-l"/>')
            else: k = -5 if x > x0 else 5; s.o.append(f'<path d="M{x + k:g} {y - 4.5:g}L{x:g} {y:g}L{x + k:g} {y + 4.5:g}" class="g-l"/>')
        for _, yy in pts: s.baja(yy + 2)

    def sobre(s, x, y, txt, fondo="g-bg"):
        """Etiqueta que interrumpe una línea; x, y es el centro."""
        w = ancho(txt) + 16
        s.o.append(f'<rect x="{x - w / 2:g}" y="{y - 10:g}" width="{w:g}" height="20" class="{fondo}"/>')
        s.t(x, y + 4.5, txt, a="middle")

    def raya(s, x1, y1, x2, y2): s.o.append(f'<path d="M{x1:g} {y1:g}L{x2:g} {y2:g}" class="g-r"/>')

    def guarda(s, nombre):
        with open(os.path.join(RAIZ, "graficos", nombre + ".svg"), "w", encoding="utf8") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-1 -1 {s.w + 2} {round(s.h + 2)}">\n' + "\n".join(s.o) + "\n</svg>\n")


# ------------------------------------------------------------ 1 · La gran cascada
def cascada():
    g = Lienzo(840)
    g.par(0, 18, "Visión", "Liderazgo"); g.par(40, 56, "Objetivos de la compañía", "Liderazgo · cada trimestre")
    fin = g.par(80, 94, "Outcome del trimestre", "PM, PD y EM, con Data & Analytics") + 12
    g.linea([(12, 28), (12, 50), (32, 50)]); g.linea([(52, 66), (52, 88), (72, 88)])
    g.caja(132, 150, 547, 124, "g-ld", 12); g.caja(132, 372, 547, 124, "g-lv", 12)
    W = 122; X = [142, 277, 412, 547]; E = X[0] + W / 2; S = X[3] + W / 2     # por dónde entran y salen las flechas
    g.par(X[1], 178, "Discovery", "D2 · Design", "overline"); g.par(X[1], 400, "Delivery", "D3 · Develop", "overline")
    for x, (a, b) in zip(X, [("Discovery board", "por validar"), ("Design Brief", "apuestas"), ("Research", "evidencia"), ("Design Spec", "y RFC")]): g.nodo(x, 200, W, 54, "d", a, b)
    for x, (a, b) in zip(X, [("Delivery board", "por construir"), ("Delivery Planning", "plan"), ("Product Jam", "primera versión"), ("Dev Cycle", "construcción")]): g.nodo(x, 422, W, 54, "v", a, b)
    for y in (227, 449):
        for x in X[:3]: g.linea([(x + W, y), (x + W + 11, y)])
    # D1 y sus dos salidas
    g.linea([(92, 104), (92, 124), (50, 124), (50, 246)])
    g.t(0, 266, "D1 · Discover", "overline", "g-m"); g.nodo(0, 280, 100, 54, "n", "Opportunity Mapping")
    g.linea([(100, 307), (118, 307), (118, 227), (139, 227)]); g.t(128, 303, "Alta incertidumbre")
    g.linea([(50, 334), (50, 419)]); g.t(60, 352, "Baja incertidumbre")
    g.nodo(0, 422, 100, 54, "n", "Design Spec", "y RFC"); g.t(50, 496, "D2 ligero", "overline", "g-m", "middle")
    g.linea([(100, 449), (139, 449)])
    # Discovery entrega a Delivery
    g.linea([(S, 254), (S, 323), (E, 323), (E, 419)], dash=True); g.sobre(420, 323, "Kick-off · solución validada")
    # D4, D5 y lo que regresa
    g.linea([(X[3] + W, 449), (693, 449)])
    g.nodo(696, 422, 120, 54, "n", "Release", "por pasos"); g.t(756, 496, "D4 · Deploy", "overline", "g-m", "middle")
    g.linea([(756, 422), (756, 257)])
    g.nodo(696, 200, 120, 54, "n", "Medir y aprender", "Impact Report"); g.t(756, 188, "D5 · Deliver", "overline", "g-m", "middle")
    g.linea([(776, 170), (776, 88), (fin, 88)], dash=True); g.sobre((776 + fin) / 2, 88, "Valida la estrategia")
    g.linea([(736, 170), (736, 126), (E, 126), (E, 197)], dash=True); g.sobre(460, 126, "Nuevos hallazgos")
    g.linea([(816, 227), (830, 227), (830, 526), (E, 526), (E, 479)], dash=True); g.sobre(460, 526, "Mejora continua")
    g.baja(538); g.guarda("cascada")

    g = Lienzo(350)
    g.par(0, 18, "Visión", "Liderazgo")
    g.t(36, 56, "Objetivos de la compañía", "heading-xs"); g.t(36, 75, "Liderazgo · cada trimestre", c="g-m")
    g.t(72, 114, "Outcome del trimestre", "heading-xs"); g.t(72, 133, "PM, PD y EM, con Data & Analytics", c="g-m")
    g.linea([(12, 28), (12, 50), (30, 50)]); g.linea([(48, 84), (48, 108), (66, 108)])
    g.linea([(84, 143), (84, 160), (175, 160), (175, 178)])
    g.t(175, 198, "D1 · Discover", "overline", "g-m", "middle"); g.nodo(95, 210, 160, 44, "n", "Opportunity Mapping")
    g.linea([(95, 232), (83, 232), (83, 276)], punta=False); g.linea([(255, 232), (267, 232), (267, 276)], punta=False)
    g.t(83, 292, "Alta incertidumbre", a="middle"); g.t(267, 292, "Baja incertidumbre", a="middle")
    g.linea([(83, 300), (83, 317)]); g.linea([(267, 300), (267, 567)])
    g.caja(0, 320, 167, 320, "g-ld", 12)
    g.t(12, 347, "Discovery", "heading-xs"); g.t(12, 366, "D2 · Design", "overline", "g-m")
    for i, (a, b) in enumerate([("Discovery board", "por validar"), ("Design Brief", "apuestas"), ("Research", "evidencia"), ("Design Spec y RFC", "solución")]):
        y = 378 + i * 64; g.nodo(12, y, 143, 50, "d", a, b)
        if i: g.linea([(83, y - 14), (83, y - 2)], r=4)
    g.nodo(195, 570, 144, 50, "n", "Design Spec y RFC", "D2 ligero")
    g.linea([(83, 640), (83, 680), (175, 680), (175, 707)]); g.linea([(267, 620), (267, 680), (175, 680)], punta=False)
    g.sobre(175, 662, "Kick-off")
    g.caja(0, 710, 350, 188, "g-lv", 12); g.par(12, 737, "Delivery", "D3 · Develop", "overline", 12)
    D = [("Delivery board", "por construir"), ("Delivery Planning", "plan"), ("Product Jam", "primera versión"), ("Dev Cycle", "construcción")]
    P = [(12, 752), (187, 752), (12, 832), (187, 832)]
    for (x, y), (a, b) in zip(P, D): g.nodo(x, y, 151, 54, "v", a, b)
    g.linea([(163, 779), (184, 779)]); g.linea([(262, 806), (262, 819), (88, 819), (88, 829)], r=5); g.linea([(163, 859), (184, 859)])
    g.linea([(175, 898), (175, 915)])
    g.nodo(95, 918, 160, 50, "n", "Release por pasos", "D4 · Deploy"); g.linea([(175, 968), (175, 985)])
    g.nodo(95, 988, 160, 50, "n", "Medir y aprender", "D5 · Deliver"); g.linea([(175, 1038), (175, 1055)])
    g.t(175, 1075, "Lo aprendido regresa", a="middle", c="g-t")
    for i, (a, b) in enumerate([("Al Outcome", "valida la estrategia"), ("A Discovery", "nuevos hallazgos"), ("A Delivery", "mejora continua")]):
        x = i * 120; g.caja(x, 1088, 110, 62, "g-x"); g.t(x + 55, 1108, a, a="middle"); g.t(x + 55, 1126, b, c="g-m", a="middle", w=100)
    g.guarda("cascada-vertical")


# ------------------------------------------------------------ 2 · La cadencia
def cadencia():
    def ciclo(g, x, y, s, n, filas=True):
        sp, cd = s * 3 - 6, s - 6
        g.t(x, y + 18, f"Ciclo {n}", "heading-xs")
        g.t(x, y + 42, "Sprint · 3 semanas", c="g-m"); g.t(x + 3 * s, y + 42, "Cooldown", c="g-m")
        yy = y + 82
        for tit, tipo, a, b in (("Discovery", "d", "Validar qué construir", "Insights"), ("Delivery", "v", "Construir bien", "Deuda técnica"), ("Todo el equipo", "n", "Standup diario", "+ 2 retros")):
            if n == 1: g.t(x, yy - 8, tit, "overline", "g-m")
            g.nodo(x, yy, sp, 48, tipo, a); g.nodo(x + 3 * s, yy, cd, 48, "n", b); yy += 82
        return yy - 34

    g = Lienzo(840)
    for n in (1, 2, 3): fin = ciclo(g, (n - 1) * 283, 0, 68.5, n)
    x2, x3 = 283 + 3 * 68.5, 566
    g.linea([(x2 + 31, fin + 34), (x2 + 31, fin + 8)]); g.t(x2 + 62, fin + 52, "Opportunity Mapping", a="end"); g.t(x2 + 62, fin + 70, "del siguiente trimestre", c="g-m", a="end")
    g.linea([(x3 + 12, fin + 34), (x3 + 12, fin + 8)]); g.t(x3, fin + 52, "Checkpoint"); g.t(x3, fin + 70, "¿Las apuestas siguen siendo válidas?", c="g-m")
    g.guarda("cadencia")

    g = Lienzo(350); s = 89
    y = ciclo(g, 0, 0, s, 1) + 34
    for n in (2, 3):
        g.t(0, y + 18, f"Ciclo {n}", "heading-xs"); g.nodo(0, y + 32, s * 3 - 6, 40, "n", "Sprint"); g.nodo(3 * s, y + 32, s - 6, 40, "n", "Cooldown")
        if n == 2:
            g.linea([(3 * s + 41, y + 98), (3 * s + 41, y + 78)]); g.t(350, y + 116, "Opportunity Mapping", a="end"); g.t(350, y + 134, "del siguiente trimestre", c="g-m", a="end")
        else:
            g.linea([(14, y + 98), (14, y + 78)]); g.t(0, y + 116, "Checkpoint"); g.t(0, y + 134, "¿Las apuestas siguen siendo válidas?", c="g-m")
        y += 164
    g.guarda("cadencia-vertical")


# ------------------------------------------------------------ 3 · Anatomía del árbol
NIV = [("North Star Metric", "Es contexto, no un nivel del árbol. Mide a toda la compañía y confirma tarde."),
       ("Outcome", "Cambio de comportamiento que Producto se compromete a mover. Uno por trimestre."),
       ("Oportunidades", "Problemas del usuario que, si se resuelven, mueven el Outcome."),
       ("Soluciones", "Mínimo dos por oportunidad. Con borde naranja van a Discovery; en oscuro, a Delivery."),
       ("Experimentos", "La prueba más chica que valida una solución de Discovery. Uno a la vez.")]
def rama(g, xs, y0, y1):
    """Une un padre (xs[0]) con sus hijos (xs[1:])."""
    m, p = y1 - 16, xs[0]
    g.linea([(p, y0), (p, y1 - 3 if p in xs[1:] else m - 8)], punta=p in xs[1:])
    for x in xs[1:]:
        if x != p: g.linea([(p, m - 8), (p, m), (x, m), (x, y1 - 3)], r=8)

def anatomia():
    g = Lienzo(840); H = 118
    for i, (a, b) in enumerate(NIV):
        y = i * H
        if i: g.raya(0, y, 840, y)
        g.t(0, y + 38, a, "heading-xs"); g.t(0, y + 60, b, c="g-m", w=226)
    n = lambda i: i * H + 32
    g.nodo(475, n(0), 140, 54, "n", "Cuentas activas", "indicador rezagado")
    g.linea([(545, n(1) - 3), (545, n(0) + 57)], dash=True)
    g.nodo(475, n(1), 140, 54, "n", "Outcome", "indicador adelantado")
    O = [348, 545, 742]; rama(g, [545] + O, n(1) + 54, n(2))
    for i, x in enumerate(O): g.nodo(x - 68, n(2), 136, 54, "n", f"Oportunidad {i + 1}", "+ hipótesis causal")
    S = [("d", "A", "a probar"), ("x", "B", "no elegida"), ("v", "C", "a construir"), ("x", "D", "no elegida"), ("d", "E", "a probar"), ("x", "F", "no elegida")]
    for i, x in enumerate(O):
        rama(g, [x, x - 49, x + 49], n(2) + 54, n(3))
        for k in (0, 1): t, l, e = S[i * 2 + k]; g.nodo(x - 49 - 45 + 98 * k, n(3), 90, 54, t, "Solución " + l, e)
    for k, x in enumerate((O[0] - 49, O[2] - 49)):
        g.linea([(x, n(3) + 54), (x, n(4) - 3)]); g.nodo(x - 60, n(4), 120, 54, "d", f"Experimento {k + 1}", "hipótesis y meta")
    g.baja(5 * H - 4); g.guarda("anatomia-del-arbol")

    g = Lienzo(350); Y = []; y = 0
    for i, (a, b) in enumerate(NIV):
        if i: g.raya(0, y, 350, y)
        g.t(0, y + 30, a, "heading-xs"); f = g.t(0, y + 51, b, c="g-m", w=345); Y.append(f + 26); y = f + 26 + 54 + 18
    cx = 175
    g.nodo(105, Y[0], 140, 54, "n", "Cuentas activas", "indicador rezagado"); g.nodo(105, Y[1], 140, 54, "n", "Outcome", "indicador adelantado")
    for i, x in enumerate((86, 264)): g.nodo(x - 76, Y[2], 152, 54, "n", f"Oportunidad {i + 1}", "+ hipótesis causal")
    for i, x in enumerate((43, 131, 219, 307)): t, l, e = S[i]; g.nodo(x - 41, Y[3], 82, 54, t, "Solución " + l, e)
    g.nodo(0, Y[4], 120, 54, "d", "Experimento 1", "hipótesis y meta")
    g.guarda("anatomia-del-arbol-vertical")


# ------------------------------------------------------------ 4 · Solicitud contra problema
def solicitud():
    L = [("Lanzar el módulo de pagos", "ya es una solución"), ("Mejorar la experiencia", "no se puede medir"), ("Hacer lo que pidió el cliente", "no es estrategia")]
    R = [("No entiende su reporte de cobro", "problema"), ("Tarda en ver los adeudos vencidos", "fricción"), ("No sabe cómo reportar a su mesa directiva", "necesidad")]
    def col(g, x, y, w, tit, tipo, L, abajo, lane, ver, det):
        g.t(x, y + 20, tit, "heading-xs"); c = x + w / 2; n = (w - 16) / 3; X = [x + n / 2 + i * (n + 8) for i in range(3)]
        g.nodo(c - 75, y + 40, 150, 40, "n", "Outcome del trimestre"); rama(g, [c] + X, y + 80, y + 116)
        for q, (a, b) in zip(X, L):
            g.nodo(q - n / 2, y + 116, n, 104, tipo, a, b); g.linea([(q, y + 220), (q, y + 239)]); g.t(q, y + 258, abajo, a="middle", c="g-m" if tipo == "x" else "g-t")
        g.caja(x, y + 276, w, 84, lane, 12); g.t(x + 16, y + 302, "¿Qué experimento lo valida?", c="g-m"); g.t(x + 16, y + 322, ver); g.t(x + 16, y + 342, det, c="g-m", w=w - 30)
    A = ("Solicitudes de feature", "x", L, "¿?", "g-lv", "No se puede definir.", "No hay problema ni hipótesis que probar.")
    B = ("Problemas del usuario", "n", R, "Soluciones", "g-ld", "Se define fácil.", "Hay un problema y una hipótesis causal.")
    g = Lienzo(840); col(g, 0, 0, 404, *A); col(g, 436, 0, 404, *B); g.guarda("solicitud-o-problema")
    g = Lienzo(350); col(g, 0, 0, 350, *A); col(g, 0, 392, 350, *B); g.guarda("solicitud-o-problema-vertical")


# ------------------------------------------------------------ 5 · Los pasos de la sesión
def pasos():
    PRE = [("PM define el Outcome", "con Liderazgo"), ("Cada rol prepara", "sus oportunidades, con evidencia")]
    SES = [("PM presenta el Outcome", "Solo se hacen preguntas para aclararlo."), ("El equipo mapea oportunidades", "Sin filtro inicial: se trata de abrir el espacio."),
           ("PM prioriza las oportunidades", "Por su impacto en el Outcome y su evidencia."), ("El equipo propone soluciones", "Mínimo dos por oportunidad."),
           ("PM define la bifurcación", "Alta incertidumbre, a Discovery. Baja, a Delivery.")]
    POS = [("El árbol del trimestre", ""), ("La lista de iniciativas", ""), ("Un resumen de las apuestas", "para todo el equipo")]
    def lista(g, x, y, w, L):
        for a, b in L:
            y = g.t(x, y, a, w=w)
            if b: y = g.t(x, y + 18, b, c="g-m", w=w)
            y += 32
        return y
    def sesion(g, x, y, w):
        for i, (a, b) in enumerate(SES):
            if i: g.raya(x + 18, y - 26, x + w - 18, y - 26)
            g.t(x + 20, y + 3, str(i + 1), "heading-xs", "g-a"); y = g.t(x + 48, y, a, w=w - 60); y = g.t(x + 48, y + 18, b, c="g-m", w=w - 60) + 44
        return y
    g = Lienzo(840)
    g.caja(0, 88, 204, 174, "g-lv", 12); g.caja(236, 0, 368, 350, "g-ld", 12); g.caja(636, 88, 204, 174, "g-lv", 12)
    for x, y, t in ((18, 122, "Antes"), (256, 34, "En la sesión"), (654, 122, "Entregable")): g.t(x, y, t, "heading-xs")
    lista(g, 18, 152, 172, PRE); sesion(g, 236, 66, 368); lista(g, 654, 152, 172, POS)
    g.linea([(204, 175), (233, 175)]); g.linea([(604, 175), (633, 175)]); g.guarda("pasos-de-la-sesion")
    g = Lienzo(350)
    g.caja(0, 0, 350, 144, "g-lv", 12); g.t(18, 34, "Antes", "heading-xs"); lista(g, 18, 62, 310, PRE)
    g.linea([(175, 144), (175, 161)]); g.caja(0, 164, 350, 366, "g-ld", 12); g.t(18, 198, "En la sesión", "heading-xs"); f = sesion(g, 0, 230, 350)
    y = 530; g.linea([(175, y), (175, y + 23)]); g.caja(0, y + 26, 350, 158, "g-lv", 12); g.t(18, y + 60, "Entregable", "heading-xs"); lista(g, 18, y + 88, 310, POS)
    g.guarda("pasos-de-la-sesion-vertical")


# ------------------------------------------------------------ 6 · Matriz de incertidumbre
def rutas():
    """Qué tanto sabemos contra qué pasa si nos equivocamos: cuatro rutas en dos carriles."""
    D = [("Lanzar para aprender", "Versión chica, grupo chico, umbral y fecha de cierre."), ("Discovery completo", "Brief, research y Design Spec antes de construir.")]
    V = [("Directo", "Se hace, se anota y se audita una muestra."), ("D2 ligero", "RFC y Design Spec aprobados en el Kick-off.")]
    def cel(g, x, y, w, h, tipo, a, b):
        g.caja(x, y, w, h, "g-" + tipo, 12)
        c1, c2 = {"v": ("g-tv", "g-mv"), "x": ("g-m", "g-m")}.get(tipo, ("g-t", "g-m"))
        la, lb = partir(a, w - 24, "heading-xs"), partir(b, w - 28); alto = len(la) * 25 + 4 + len(lb) * 18; yy = y + (h - alto) / 2 + 19
        assert alto <= h - 16, (a, alto, h)
        g.t(x + w / 2, yy, "\n".join(la), "heading-xs", c1, "middle")
        g.t(x + w / 2, yy + len(la) * 25 + 2, "\n".join(lb), c=c2, a="middle")
    def ejes(g, x0, y0, y1, x1, alto):
        g.linea([(x0 - 12, y1), (x0 - 12, y0)]); g.linea([(x0 - 12, y1), (x1, y1)])
        g.o.append(f'<text transform="translate({x0 - 20:g} {(y0 + y1) / 2:g}) rotate(-90)" class="style-caption g-t" text-anchor="middle">Incertidumbre</text>')
    # horizontal
    g = Lienzo(840); x0, izq, m, h, top = 34, 190, 12, 134, 30; w = (840 - x0 - izq - 2 * m - 8) / 2; y1 = top + 2 * h + m + 12
    ejes(g, x0, 2, y1, 838, h)
    cel(g, x0, top, izq, 2 * h + m, "x", "No entra", "No mueve el Outcome o no hay evidencia.")
    for i, (tit, d, v) in enumerate(zip(("Fácil de arreglar", "Cuesta caro"), D, V)):
        x = x0 + izq + m + i * (w + m); g.t(x + w / 2, 18, tit, "overline", "g-m", "middle")
        cel(g, x, top, w, h, "d", *d); cel(g, x, top + h + m, w, h, "v", *v)
    g.t(x0 + izq + m + w + m / 2, y1 + 24, "Qué pasa si nos equivocamos", a="middle"); g.guarda("rutas")
    # vertical
    g = Lienzo(350); x0, m, h, top = 34, 8, 170, 30; w = (350 - x0 - m - 6) / 2; y1 = top + 2 * h + m + 10
    ejes(g, x0, 2, y1, 348, h)
    for i, (tit, d, v) in enumerate(zip(("Se arregla", "Cuesta caro"), D, V)):
        x = x0 + i * (w + m); g.t(x + w / 2, 18, tit, "overline", "g-m", "middle")
        cel(g, x, top, w, h, "d", *d); cel(g, x, top + h + m, w, h, "v", *v)
    g.t(x0 + w + m / 2, y1 + 24, "Qué pasa si nos equivocamos", a="middle")
    cel(g, 0, y1 + 48, 350, 84, "x", "No entra", "No mueve el Outcome o no hay evidencia."); g.guarda("rutas-vertical")


# ------------------------------------------- 7b · El marco, Fiel y Ephemeris
def pinza():
    P = [("De Cabeza, Tripa y Corazón", "Cómo se decide y quién vota."), ("Fiel", "Qué se decidió, quién y por qué."), ("Ephemeris", "Qué pasó, junto a lo que se había planeado.")]
    F = ["el plan y el voto", "el contexto para todos"]
    def cel(g, x, y, w, h, a, b):
        g.caja(x, y, w, h, "g-n", 12); la, lb = partir(a, w - 28, "heading-xs"), partir(b, w - 32); alto = len(la) * 25 + 4 + len(lb) * 18; yy = y + (h - alto) / 2 + 19
        g.t(x + w / 2, yy, "\n".join(la), "heading-xs", "g-t", "middle"); g.t(x + w / 2, yy + len(la) * 25 + 2, "\n".join(lb), c="g-m", a="middle")
    g = Lienzo(840); w, h, s = 220, 124, 90
    for i, (a, b) in enumerate(P): cel(g, i * (w + s), 0, w, h, a, b)
    for i, f in enumerate(F):
        x = w + i * (w + s); g.linea([(x + 6, h / 2), (x + s - 6, h / 2)]); ls = partir(f, s - 14)
        g.t(x + s / 2, h / 2 - 10 - (len(ls) - 1) * 18, "\n".join(ls), c="g-t", a="middle")
    c = lambda i: i * (w + s) + w / 2
    g.linea([(c(2), h + 8), (c(2), h + 52), (c(0), h + 52), (c(0), h + 10)], dash=True); g.sobre(c(1), h + 52, "la deriva regresa como evidencia"); g.baja(h + 66); g.guarda("tres-piezas")
    g = Lienzo(350); w, h, s = 268, 104, 56
    for i, (a, b) in enumerate(P): cel(g, 82, i * (h + s), w, h, a, b)
    for i, f in enumerate(F):
        y = h + i * (h + s); g.linea([(82 + 20, y + 6), (82 + 20, y + s - 6)]); ls = partir(f, w - 44)
        g.t(82 + 34, y + s / 2 + 5 - (len(ls) - 1) * 9, "\n".join(ls))
    y = 2 * (h + s) + h / 2; g.linea([(76, y), (46, y), (46, h / 2), (74, h / 2)], dash=True)
    g.o.append(f'<text transform="translate(34 {(y + h / 2) / 2:g}) rotate(-90)" class="style-caption g-t" text-anchor="middle">la deriva regresa como evidencia</text>'); g.guarda("tres-piezas-vertical")


# ------------------------------------------------------------ 7 · Ejemplo del árbol
def ejemplo():
    OUT = "Del 40 % al 60 % de administradores nuevos generan su primer reporte en 14 días"
    R = [dict(op="Activación incompleta", de="El administrador nuevo no termina de configurar sin ayuda.", sub=[("Pasos poco claros", None), ("Se bloquea en la estructura", "sin soluciones aún")],
              sol=[("v", "Checklist de onboarding"), ("d", "Guía interactiva")], exp=[None, "70 % de quienes la ven completan el paso (hoy, 55 %)"]),
         dict(op="Desconfianza en los datos", de="No entiende cómo se calcula su reporte de cobro.", sub=[("Pendiente vs. vencido", None), ("La gráfica engaña", "sin soluciones aún")],
              sol=[("v", "Tooltips en cada campo"), ("v", "«¿Cómo se calcula esto?»")], exp=[None, None]),
         dict(op="Baja adopción de módulos", de="Lleva más de 6 meses y no usa módulos que le ahorrarían tiempo.", sub=None,
              sol=[("d", "Campaña de re-engagement"), ("d", "Feature highlights")], exp=["30 % abre el módulo en una semana", "25 % hace clic en 7 días"])]
    alto = lambda a, b, w: (len(partir(a, w - 8)) + (len(partir(b, w - 8)) if b else 0)) * 18 + 16
    def medidas(L, w):
        m = (w - 10) / 2
        return dict(op=max(alto(r["op"], r["de"], w) for r in L), sub=max([alto(a, b, m) for r in L for a, b in r["sub"] or []] or [0]),
                    sol=max(alto(a, None, m) for r in L for _, a in r["sol"]), exp=max([alto(e, None, m) for r in L for e in r["exp"] if e] or [0]))
    S = 34
    def bloque(g, x, y, w, r, A):
        c = x + w / 2; m = (w - 10) / 2; X = [x + m / 2, x + w - m / 2]
        g.nodo(x, y, w, A["op"], "n", r["op"], r["de"]); y0 = y + A["op"]; y = y0 + S; p = c
        if r["sub"]:
            rama(g, [c] + X, y0, y)
            for q, (a, b) in zip(X, r["sub"]): g.nodo(q - m / 2, y, m, A["sub"], "x" if b else "n", a, b)
            y0 = y + A["sub"]; p = X[0]
        if A["sub"]: y += A["sub"] + S
        rama(g, [p] + X, y0, y)
        for q, (t, a) in zip(X, r["sol"]): g.nodo(q - m / 2, y, m, A["sol"], t, a)
        y0 = y + A["sol"]; y = y0 + S - 10
        for q, e in zip(X, r["exp"]):
            if e: g.linea([(q, y0), (q, y - 3)]); g.nodo(q - m / 2, y, m, A["exp"], "d", e)
        return y + (A["exp"] if any(r["exp"]) else 10 - S)
    g = Lienzo(840); w = 266
    g.nodo(230, 0, 380, 70, "n", "Outcome del Q2 2026", OUT); rama(g, [420, w / 2, 420, 840 - w / 2], 70, 110)
    for i, r in enumerate(R): bloque(g, i * (w + 21), 110, w, r, medidas(R, w))
    g.guarda("ejemplo-del-arbol")
    g = Lienzo(350); g.nodo(0, 0, 350, 70, "n", "Outcome del Q2 2026", OUT); y = 70
    for i, r in enumerate(R):
        if i: g.raya(0, y + 18, 350, y + 18); y += 36
        else: g.linea([(175, 70), (175, 95)]); y = 98
        y = bloque(g, 0, y, 350, r, medidas([r], 350))
    g.guarda("ejemplo-del-arbol-vertical")


# ------------------------------------------------------------ 8 · La célula fractal
def celula():
    DIS = ["Producto", "Diseño", "Ingeniería"]
    CEL = [("Célula A", "mueve el Outcome 1"), ("Célula B", "mueve el Outcome 2"), ("Otra célula", "mismo sistema, otro Outcome")]
    def dib(W, ancha, nombre):
        g = Lienzo(W); gap = 12 if ancha else 8; izq = 214 if ancha else 10
        n = (W - izq - (12 if ancha else 10) - 2 * gap) / 3; X = [izq + i * (n + gap) for i in range(3)]
        # lo que comparten
        g.caja(0, 0, W, 116, "g-lv", 12); g.t(18, 34, "Lo que comparten todas", "heading-xs")
        m = (W - 36 - 12) / 2
        for i, (a, b) in enumerate([("Evidencia", "lo que sabemos"), ("Estrategia", "NSM y Outcomes")]): g.nodo(18 + i * (m + 12), 48, m, 52, "p", a, b)
        g.linea([(W / 2, 116), (W / 2, 145)])
        # gremios: franjas verticales detrás de las células
        y0 = 148; alto = 84 if ancha else 118; paso = alto + 14; fin = y0 + 3 * paso - 14
        for x, d in zip(X, DIS):
            g.caja(x, y0 - 0, n, fin - y0 + (58 if ancha else 62), "g-lv", 12)
            if ancha: g.t(x + n / 2, fin + 34, "Gremio de " + d, a="middle")
            else: g.t(x + n / 2, fin + 26, "Gremio de\n" + d, a="middle")
        for i, (a, b) in enumerate(CEL):
            y = y0 + i * paso; otra = i == 2
            g.caja(0, y, W, alto, "g-c" if not otra else "g-c g-b", 12)
            if ancha: g.t(18, y + 38, a, "heading-xs", "g-m" if otra else "g-t"); g.t(18, y + 60, b, c="g-m")
            else: g.caja(1, y + 1, W - 2, 44, "g-bg", 11); g.t(12, y + 28, a, "heading-xs", "g-m" if otra else "g-t"); g.t(W - 12, y + 28, b, c="g-m", a="end")
            for x, d in zip(X, DIS):
                yy = y + (alto - 48) / 2 if ancha else y + 56
                if otra: g.caja(x + 10 if ancha else x + 4, yy, n - (20 if ancha else 8), 48, "g-p g-b")
                else: g.nodo(x + 10 if ancha else x + 4, yy, n - (20 if ancha else 8), 48, "p", d)
        g.guarda(nombre)
    dib(840, True, "celula-fractal"); dib(350, False, "celula-fractal-vertical")


# ------------------------------------------- 9 · Las dos líneas, para la portada
def lineas():
    """Un mapa de metro: Investigar y Lanzar corren juntas y se conectan. Las líneas salen del
    dibujo por los dos lados; las clases .k-* de styles.css les ponen color y grosor."""
    def dib(nombre, caja, trazos, nombres, est):
        o = [f'<path d="{d}" class="{c}" pathLength="1"/>' for d, c in trazos]
        for x, y, txt in nombres: o.append(f'<text x="{x}" y="{y}" class="style-heading-xs g-t">{txt}</text>')
        for x, y, c, txt, tx, ty, a in est:
            o.append(f'<circle cx="{x}" cy="{y}" r="8" class="{c}"/>')
            o.append(f'<text x="{tx}" y="{ty}" class="style-caption {"g-m" if c == "k-sx" else "g-t"}" text-anchor="{a}">{txt}</text>')
        with open(os.path.join(RAIZ, "graficos", nombre + ".svg"), "w", encoding="utf8") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{caja}">\n' + "\n".join(o) + "\n</svg>\n")
    A, B = 96, 216                                               # altura de cada línea
    arriba = lambda x, c, t: (x, A, c, t, x, A - 24, "middle")
    abajo = lambda x, c, t: (x, B, c, t, x, B + 38, "middle")
    dib("dos-lineas", "0 0 1200 270",
        [(f"M-900 {A}H630", "k-i"), (f"M638 {A}H710", "k-x"), (f"M710 {A - 13}V{A + 13}", "k-x"),
         (f"M630 {A}C710 {A} 710 {B} 790 {B}", "k-i"), (f"M-900 {B}H2100", "k-l"),
         (f"M1112 {B}C1176 {B} 1176 {A} 1240 {A}H2100", "k-i")],
        [(0, A - 24, "Investigar"), (0, B + 40, "Lanzar")],
        [arriba(184, "k-si", "Entrevistas"), arriba(312, "k-si", "Prototipo"), arriba(472, "k-si", "Prueba con usuarios"), arriba(630, "k-si", "Veredicto"),
         abajo(790, "k-s", "Kick-off"), abajo(900, "k-s", "Sprint"), abajo(1000, "k-s", "Release"), abajo(1112, "k-s", "Impact Report")])
    o = os.path.join(RAIZ, "graficos", "dos-lineas.svg"); s = open(o, encoding="utf8").read()
    s = s.replace("</svg>", f'<text x="728" y="{A + 6}" class="style-caption g-m">Se queda fuera</text>\n</svg>'); open(o, "w", encoding="utf8").write(s)
    I, L = 12, 200                                               # en el teléfono bajan en lugar de avanzar
    der = lambda x, y, c, t: (x, y, c, t, x + 22, y + 6, "start")
    dib("dos-lineas-vertical", "0 0 350 560",
        [(f"M{I} 44V214", "k-i"), (f"M{I} 222V272", "k-x"), (f"M{I - 11} 272H{I + 11}", "k-x"),
         (f"M{I} 214C{I} 270 {L} 240 {L} 306", "k-i"), (f"M{L} 44V900", "k-l"),
         (f"M{L} 462C{L} 520 {I} 490 {I} 548V900", "k-i")],
        [(0, 22, "Investigar"), (L - 10, 22, "Lanzar")],
        [der(I, 76, "k-si", "Entrevistas"), der(I, 122, "k-si", "Prototipo"), der(I, 168, "k-si", "Prueba con usuarios"), der(I, 214, "k-si", "Veredicto"),
         der(L, 306, "k-s", "Kick-off"), der(L, 358, "k-s", "Sprint"), der(L, 410, "k-s", "Release"), der(L, 462, "k-s", "Impact Report")])
    o = os.path.join(RAIZ, "graficos", "dos-lineas-vertical.svg"); s = open(o, encoding="utf8").read()
    s = s.replace("</svg>", f'<text x="{I + 22}" y="292" class="style-caption g-m">Se queda fuera</text>\n</svg>'); open(o, "w", encoding="utf8").write(s)


if __name__ == "__main__":
    for f in (lineas, cascada, cadencia, anatomia, solicitud, pasos, rutas, pinza, ejemplo, celula): f()
    print(sorted(os.listdir(os.path.join(RAIZ, "graficos"))))
