"""El trazo: las reglas con las que se dibujan el logo, las portadas, los gráficos y las escenas.

Son pocas:

1. Una sola línea, gruesa y del mismo ancho en todo el dibujo. Dobla redondo por fuera.
2. Los detalles de adentro van con la misma línea, abiertos y con la punta cortada.
3. Color plano. Cada color tiene una sombra y un brillo, y nada más: sin degradados ni texturas.
4. El brillo es una pincelada con dos puntas que sigue la orilla, arriba a la izquierda.
5. La sombra también es una pincelada, abajo a la derecha, o debajo de lo que se encima.
6. Las formas son redondas, como de barro o de masa. Casi nada termina en esquina viva.

Aquí están la paleta, el brillo y la sombra que se calculan solos, y las piezas que se repiten.
"""
import math, re
from contextlib import contextmanager

T = "#1a0101"                                                        # la tinta: la línea y las letras

# nombre: (base, sombra, brillo)
COLOR = {
    # los tres del sistema
    "azul": ("#6ba3da", "#4479b3", "#ffffff"), "ambar": ("#eb9c22", "#c26f10", "#ffe3a8"), "rosa": ("#e0607f", "#b5385a", "#ffffff"),
    # sus claros
    "azul-c": ("#c5dcf0", "#94b8da", "#ffffff"), "ambar-c": ("#f8d998", "#dfb159", "#fff3d2"), "rosa-c": ("#f5c3cd", "#e094a5", "#ffffff"),
    # la cocina
    "masa": ("#efd097", "#cfa763", "#fff0cd"), "barro": ("#bd7550", "#8f4d2e", "#e8ab88"), "crema": ("#fff1d6", "#e3c99b", "#ffffff"), "papel": ("#fffdf8", "#e2d6c0", "#ffffff"),
    "nopal": ("#7cb865", "#4f8f43", "#e2f4d3"), "hoja": ("#2fa56f", "#18794c", "#ffffff"), "turquesa": ("#84c6ce", "#5b9ba6", "#ffffff"), "yema": ("#ffd24d", "#e6a41f", "#ffffff"), "chile": ("#e8503d", "#b92f2a", "#ffffff"),
    "cafe": ("#a3744a", "#7a5030", "#d9b692"), "noche": ("#3a2723", "#1a0101", "#8d6f66"), "peltre": ("#cfd6d8", "#9fa9ad", "#ffffff"), "bugambilia": ("#d98bbd", "#ad5b90", "#ffffff"),
}

# ---------------------------------------------------------------- De un trazo a sus puntos
def _bez(p, n): return [tuple(sum(math.comb(len(p) - 1, i) * (1 - t) ** (len(p) - 1 - i) * t ** i * q[k] for i, q in enumerate(p)) for k in (0, 1)) for t in [j / n for j in range(1, n + 1)]]
def _arco(x0, y0, rx, ry, g, fa, fs, x, y, n):
    if not rx or not ry or (x0, y0) == (x, y): return [(x, y)]
    c, s = math.cos(math.radians(g)), math.sin(math.radians(g)); dx, dy = (x0 - x) / 2, (y0 - y) / 2; a, b = c * dx + s * dy, -s * dx + c * dy; rx, ry = abs(rx), abs(ry)
    l = a * a / rx / rx + b * b / ry / ry
    if l > 1: rx *= math.sqrt(l); ry *= math.sqrt(l)
    q = max(0, (rx * rx * ry * ry - rx * rx * b * b - ry * ry * a * a) / (rx * rx * b * b + ry * ry * a * a)) ** .5 * (-1 if fa == fs else 1)
    u, v = q * rx * b / ry, -q * ry * a / rx; cx, cy = c * u - s * v + (x0 + x) / 2, s * u + c * v + (y0 + y) / 2
    t0, t1 = math.atan2((b - v) / ry, (a - u) / rx), math.atan2((-b - v) / ry, (-a - u) / rx); d = t1 - t0
    if fs and d < 0: d += 2 * math.pi
    if not fs and d > 0: d -= 2 * math.pi
    return [(cx + rx * math.cos(t0 + d * i / n) * c - ry * math.sin(t0 + d * i / n) * s, cy + rx * math.cos(t0 + d * i / n) * s + ry * math.sin(t0 + d * i / n) * c) for i in range(1, n + 1)]
def puntos(d, n=16):
    """Los puntos de un trazo de SVG (solo el primer tramo cerrado o abierto)."""
    k = re.findall(r"[a-zA-Z]|-?\d*\.?\d+(?:e-?\d+)?", d); i = 0; o = []; x = y = 0; c = None; ult = None
    def num(m):
        nonlocal i; v = [float(j) for j in k[i:i + m]]; i += m; return v
    while i < len(k):
        if k[i].isalpha(): c = k[i]; i += 1
        elif c in "Mm": c = "L" if c == "M" else "l"
        r = c.islower(); C = c.upper(); ox, oy = (x, y) if r else (0, 0)
        if C == "Z": break
        if C == "M":
            if o: break
            v = num(2); x, y = v[0] + ox, v[1] + oy; o.append((x, y)); ult = None
        elif C == "L": v = num(2); x, y = v[0] + ox, v[1] + oy; o.append((x, y)); ult = None
        elif C == "H": x = num(1)[0] + ox; o.append((x, y)); ult = None
        elif C == "V": y = num(1)[0] + oy; o.append((x, y)); ult = None
        elif C in "CSQT":
            v = num({"C": 6, "S": 4, "Q": 4, "T": 2}[C]); p = [(v[j] + ox, v[j + 1] + oy) for j in range(0, len(v), 2)]
            if C in "ST": p = [(2 * x - ult[0], 2 * y - ult[1]) if ult else (x, y)] + p
            ult = p[-2]; o += _bez([(x, y)] + p, n); x, y = p[-1]
        elif C == "A": v = num(7); q = (v[5] + ox, v[6] + oy); o += _arco(x, y, *v[:5], *q, n); x, y = q; ult = None
    return [p for j, p in enumerate(o) if j == 0 or math.dist(p, o[j - 1]) > .01]
def reparte(p, paso, cerrado=True):
    """Los mismos puntos, a la misma distancia uno de otro."""
    q = p + [p[0]] if cerrado and math.dist(p[0], p[-1]) > .01 else p[:]; L = [0]
    for a, b in zip(q, q[1:]): L.append(L[-1] + math.dist(a, b))
    n = max(8, round(L[-1] / paso)); o = []; j = 0
    for i in range(n if cerrado else n + 1):
        t = L[-1] * i / n
        while j < len(L) - 2 and L[j + 1] < t: j += 1
        u = (t - L[j]) / ((L[j + 1] - L[j]) or 1); o.append((q[j][0] + (q[j + 1][0] - q[j][0]) * u, q[j][1] + (q[j + 1][1] - q[j][1]) * u))
    return o
n1 = lambda v: f"{v:.1f}".rstrip("0").rstrip(".").replace("-0", "0") if abs(v) < .05 else f"{v:.1f}".rstrip("0").rstrip(".")
def corto(*v):
    """Los números de un trazo, sin lo que sobra."""
    o = ""
    for i in v: k = n1(i); k = k[1:] if k.startswith("0.") else "-" + k[2:] if k.startswith("-0.") else k; o += k if not o or k[0] == "-" else " " + k
    return o
def curva(p, cerrado=True, k=1 / 6):
    """Una curva que pasa por todos los puntos. Cada tramo va contado desde el anterior, para que pese menos."""
    n = len(p); g = (lambda i: p[i % n]) if cerrado else (lambda i: p[max(0, min(n - 1, i))]); x, y = round(p[0][0], 1), round(p[0][1], 1); o = f"M{n1(x)} {n1(y)}"
    for i in range(n if cerrado else n - 1):
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2); X, Y = round(c[0], 1), round(c[1], 1)
        o += "c" + corto(b[0] + (c[0] - a[0]) * k - x, b[1] + (c[1] - a[1]) * k - y, c[0] - (d[0] - b[0]) * k - x, c[1] - (d[1] - b[1]) * k - y, X - x, Y - y); x, y = X, Y
    return o + ("Z" if cerrado else "")
def adentro(p, r=5):
    """Hacia dónde queda el adentro en cada punto, con las esquinas suavizadas."""
    n = len(p); area = sum(p[i][0] * p[(i + 1) % n][1] - p[(i + 1) % n][0] * p[i][1] for i in range(n)); s = 1 if area > 0 else -1; o = []
    for i in range(n):
        a, b = p[(i - r) % n], p[(i + r) % n]; dx, dy = b[0] - a[0], b[1] - a[1]; m = math.hypot(dx, dy) or 1; o.append((-dy / m * s, dx / m * s))
    return o
def pincelada(d, lado=225, largo=.3, dist=5, g=5, sesgo=1, corre=0):
    """Una pincelada con dos puntas que sigue la orilla de una forma, por dentro y del lado que se le pida.
    lado: 225 es arriba a la izquierda; 45, abajo a la derecha. dist: qué tan lejos de la orilla. corre: la recorre a lo largo."""
    q = puntos(d); per = sum(math.dist(a, b) for a, b in zip(q, q[1:] + q[:1])); p = reparte(q, per / 160); n = len(p); u = adentro(p)
    lx, ly = math.cos(math.radians(lado)), math.sin(math.radians(lado)); w = [-(a * lx + b * ly) for a, b in u]
    w = [sum(w[(i + j) % n] for j in range(-9, 10)) / 19 for i in range(n)]; m = max(w); i0 = w.index(m)                       # la zona que mira a la luz, y su centro
    a = b = 0
    while w[(i0 - a - 1) % n] > m - .12 and a < n // 2: a += 1
    while w[(i0 + b + 1) % n] > m - .12 and b < n // 2: b += 1
    c = i0 + (b - a) / 2 + corre * n; t = largo * n / 2; g = min(g, largo * per * .3); N = max(7, min(14, round(largo * per / 9))); fu, de = [], []
    for j in range(N + 1):
        v = j / N; k = c - t + 2 * t * v; f = int(math.floor(k)); r = k - f; A, B, U, V = p[f % n], p[(f + 1) % n], u[f % n], u[(f + 1) % n]
        x, y = A[0] + (B[0] - A[0]) * r, A[1] + (B[1] - A[1]) * r; nx, ny = U[0] + (V[0] - U[0]) * r, U[1] + (V[1] - U[1]) * r; e = g * math.sin(math.pi * v ** sesgo) ** .8 if 0 < v < 1 else 0
        fu.append((x + nx * dist, y + ny * dist)); de.append((x + nx * (dist + e), y + ny * (dist + e)))
    return curva(fu, False) + "L" + curva(de[::-1], False)[1:] + "Z"

def gordo(k, m): return {**k, "dist": k["dist"] * m, "g": k["g"] * m} if m != 1 else k

class Trazo:
    """El pincel. s.o junta lo dibujado; s.g es el ancho de la línea, siempre el mismo aunque la pieza cambie de tamaño.
    s.m engorda el brillo y la sombra: sirve cuando una pieza chica, como un grano, se dibuja grande y sola."""
    g, m = 4, 1
    def __init__(s): s.o = []
    @contextmanager
    def en(s, x=0, y=0, k=1, giro=0, espejo=False):
        t = f"translate({n1(x)} {n1(y)})" + (f" rotate({n1(giro)})" if giro else "") + (f" scale({'-' if espejo else ''}{k:.4g} {k:.4g})" if k != 1 or espejo else "")
        s.o.append(f'<g transform="{t}">'); g = s.g; s.g = g / k; yield s; s.g = g; s.o.append("</g>")
    def mancha(s, d, c): s.o.append(f'<path d="{d}" fill="{c}"/>')
    def linea(s, d, g=None, c=T, punta="butt", **k): s.o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{n1(g or s.g)}" stroke-linejoin="round" stroke-linecap="{punta}"' + "".join(f' {a.replace("_", "-")}="{v}"' for a, v in k.items()) + "/>")
    def pieza(s, d, color, luz=1, sombra=1, g=None):
        """Una forma: su color, su sombra, su brillo y su línea. luz y sombra son un dict con ajustes, o 0 para no ponerlos."""
        base, osc, cla = COLOR[color] if color in COLOR else (color, None, None); s.mancha(d, base)
        if s.m > 1 and not sombra: sombra = {"largo": .3, "g": s.g * 1.3}
        if sombra and osc: s.mancha(pincelada(d, **gordo({"lado": 45, "largo": .42, "dist": 0, "g": s.g * 2.4, **(sombra if isinstance(sombra, dict) else {})}, s.m)), osc)
        if luz and cla: s.brillo(d, cla, **(luz if isinstance(luz, dict) else {}))
        s.linea(d, g)
    def brillo(s, d, c="#ffffff", **k): s.mancha(pincelada(d, **gordo({"lado": 225, "largo": .2, "dist": s.g * 1.35, "g": s.g * 1.05, **k}, s.m)), c)
    def bola(s, x, y, r, color, ry=None, **k): ry = ry or r; s.pieza(f"M{n1(x - r)} {n1(y)}a{n1(r)} {n1(ry)} 0 1 1 {n1(2 * r)} 0a{n1(r)} {n1(ry)} 0 1 1 {n1(-2 * r)} 0Z", color, **k)
    def punto(s, x, y, r, c="#ffffff", ry=None): s.o.append(f'<ellipse cx="{n1(x)}" cy="{n1(y)}" rx="{n1(r)}" ry="{n1(ry or r)}" fill="{c}"/>')
    def lente(s, x0, y0, x1, y1, comba=6, g=None, c="#ffffff"):
        """Un brillo puesto a mano, de un punto a otro."""
        dx, dy = x1 - x0, y1 - y0; m = math.hypot(dx, dy) or 1; g = min(g or s.g * 1.1, m * .17); nx, ny = -dy / m, dx / m; mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        s.mancha(f"M{n1(x0)} {n1(y0)}Q{n1(mx + nx * comba)} {n1(my + ny * comba)} {n1(x1)} {n1(y1)}Q{n1(mx + nx * (comba - 2 * g))} {n1(my + ny * (comba - 2 * g))} {n1(x0)} {n1(y0)}Z", c)
    def tubo(s, d, ancho, color, brillo=(.06, .3), punta="round", g=None):
        """Una tira redonda: un mango, una tripa, un tallo. brillo: de dónde a dónde, a lo largo."""
        base, osc, cla = COLOR[color]; g = g or s.g; s.linea(d, ancho + 2 * g, T, punta); s.linea(d, ancho, base, punta)
        if brillo:
            p = reparte(puntos(d), 2, False); n = len(p); a, b = int(brillo[0] * (n - 1)), max(int(brillo[0] * (n - 1)) + 3, int(brillo[1] * (n - 1))); q = p[a:b + 1]; N = min(9, len(q) - 1); q = [q[round(i * (len(q) - 1) / N)] for i in range(N + 1)]
            u = []
            for i in range(N + 1):
                A, B = q[max(0, i - 1)], q[min(N, i + 1)]; dx, dy = B[0] - A[0], B[1] - A[1]; m = math.hypot(dx, dy) or 1; nx, ny = -dy / m, dx / m
                if nx + ny * 1.2 > 0: nx, ny = -nx, -ny
                u.append((nx, ny))
            f, w = ancho * .16, ancho * .24; h = lambda i: w * math.sin(math.pi * i / N) ** .7 if 0 < i < N else 0
            s.mancha(curva([(x + k[0] * (f + h(i)), y + k[1] * (f + h(i))) for i, ((x, y), k) in enumerate(zip(q, u))], False) + "L" + curva([(x + k[0] * f, y + k[1] * f) for (x, y), k in zip(q, u)][::-1], False)[1:] + "Z", cla)

def caja(x, y, w, h, r=8, b=1.2):
    """Un rectángulo de barro: esquinas redondas y lados apenas panzones."""
    r = min(r, w / 2, h / 2); e = r * .45; X, Y = x + w, y + h; f = lambda *v: " ".join(n1(i) for i in v)
    return (f"M{f(x + r, y)}Q{f(x + w / 2, y - b, X - r, y)}C{f(X - e, y, X, y + e, X, y + r)}Q{f(X + b, y + h / 2, X, Y - r)}C{f(X, Y - e, X - e, Y, X - r, Y)}Q{f(x + w / 2, Y + b, x + r, Y)}C{f(x + e, Y, x, Y - e, x, Y - r)}Q{f(x - b, y + h / 2, x, y + r)}C{f(x, y + e, x + e, y, x + r, y)}Z")
