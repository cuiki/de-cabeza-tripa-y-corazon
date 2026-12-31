"""Los gráficos G1 a G26 del sistema. Los corre graficos.py; usa sus mismas piezas.

G1 a G26 son los números de la propuesta que aprobó Cuiki el 2026-12-27. Cada función dibuja la
versión horizontal y la vertical. Si un texto no cabe, caja() se detiene y dice cuál.
"""
import math, os, re
from graficos import *
from graficos import dib, CINCO, CUADRADOS
from piezas import Piezas

QUIEN = ("lupe", "memo", "sol", "raul", "ines", "teo", "nadia", "beto")
class L(Lienzo):
    """El lienzo con las piezas que se piden por su centro y su tamaño."""
    n = 0
    def bola(s, x, y, r, c, g=None): s.p.bola(x, y, r, CLAVE.get(c, c), luz={"largo": .18, "dist": s.g * .7, "g": s.g * .7} if r > 10 and c not in (B, P) else 0, sombra={"largo": .3, "g": s.g} if r > 10 else 0, g=s.g if g is None or g > 1.5 else g or .01)
    def renglones(s, x, y, w, n, paso=11, c="#cbbda2", g=None): s.p.renglones(x, y, w, n, paso, c, g or s.g * .85)
    def chip(s, x, y, w, h, c): s.p.pieza(barro(x, y, w, h, 4, .5), CLAVE.get(c, c), luz=0, sombra=0, g=s.g * .9)
    def toldo(s, x, y, w, c, n=6, h=34):
        """Un toldo de puesto, con sus ondas."""
        a, b = (w - 20) / n, w / n
        for i in range(n): x0, x1 = x + 10 + i * a, x + i * b; s.p.pieza(f"M{n1(x0)} {n1(y)}H{n1(x0 + a)}L{n1(x1 + b)} {n1(y + h)}C{n1(x1 + b)} {n1(y + h + b * .66)} {n1(x1)} {n1(y + h + b * .66)} {n1(x1)} {n1(y + h)}Z", CLAVE.get(c, c) if i % 2 == 0 else "papel", luz=0, sombra=0)
        s.p.linea(f"M{n1(x)} {n1(y + h)}H{n1(x + w)}", s.g * .8)
    def guion(s, d, w=None): s.trazo(d, w or s.g, T, stroke_dasharray="0.1 6.6")
    def lupa(s, x, y, r, c=AZC):
        with s.p.en(x, y, r / 25):
            with s.p.en(12, 12): s.p.lupa(CLAVE.get(c))
    def burbuja(s, x, y, w, h, c, lado=1): s.p.burbuja(w, h, CLAVE.get(c, "papel"), lado, 15, x + w / 2, y + h / 2)
def cara(g, x, y, r, c=B, ojos=1, boca="s"):
    """Una persona de hombros para arriba. x, y es el centro de la cabeza y r, su tamaño; cada una sale distinta."""
    q = QUIEN[L.n % 8]; L.n += 1; k = r / 23
    with g.p.en(x, y + 3.1 * r, k): g.p.gente(q, CLAVE.get(c, c), {"s": "feliz", "n": "seria", "t": "triste"}[boca])
def mano(g, x, y, txt, px=24, c=T, a="start", giro=0): g.o.append(f'<text transform="translate({x:g} {y:g}) rotate({giro})" text-anchor="{a}" fill="{c}" style="font:400 {px}px \'Swanky and Moo Moo\',cursive">{escape(tr(txt))}</text>')
def portada(g, n, x, y, w):
    t = open(os.path.join(RAIZ, "portadas", n + ".svg"), encoding="utf8").read(); t = re.sub(r"^.*?<svg[^>]*>|</svg>\s*$", "", t, flags=re.S).strip()
    g.o.append(f'<g transform="translate({x:g} {y:g}) scale({w / 320:.4g})">{t}</g>')
def caja(g, x, y, w, h, c, tit=None, *txt, a="middle", hondo=5, m=12, arriba=False, dy=0):
    """Una tabla con título en Bungee y textos debajo. Un texto es una cadena, o (cadena, estilo[, clase])."""
    if c == "punteada": g.punteada(x, y, w, h)
    elif c: g.tabla(x, y, w, h, c, hondo, 2.5)
    lt = partir(tit, w - 2 * m, "heading-xs") if tit else []; B_ = []
    for q in txt:
        if q: q = (q,) if isinstance(q, str) else q; e = q[1] if len(q) > 1 else "caption"; B_.append((partir(q[0], w - 2 * m, e), e, q[2] if len(q) > 2 else "g-t"))
    for l, e in [(l, "heading-xs") for l in lt] + [(l, e) for ls, e, _ in B_ for l in ls]: assert ancho(l, e) <= w - 2 * m + 6, ("no cabe a lo ancho", l, ancho(l, e), w)
    alto = len(lt) * 23 + sum(len(ls) * EST[e][3] + 5 for ls, e, _ in B_); assert alto <= h - 8, ("no cabe a lo alto", tit, txt, alto, h)
    yy = y + (m + 4 if arriba else (h - alto) / 2) + dy; X = x + w / 2 if a == "middle" else x + m + 2
    for l in lt: yy += 23; g.t(X, yy - 5, l, "heading-xs", a=a)
    if lt: yy += 1
    for ls, e, k in B_:
        yy += 5
        for l in ls: yy += EST[e][3]; g.t(X, yy - 4.5, l, e, k, a)
    return yy
def num(g, x, y, n, c=AZ, px=26): g.talla(x, y, str(n), px, c, 0)
def gente(g, x, y, k=1, cs=(AMC, AZC, ROC)):
    for i, c in enumerate(cs): cara(g, x + (i - (len(cs) - 1) / 2) * 46 * k, y, 13 * k, c)

# ------------------------------------------------------------ G1 · ¿Solo o con voto?
def g1():
    Q = ["¿Se puede deshacer hoy mismo?", "Si sale mal, ¿afecta a poca gente?", "¿Hay una regla escrita para saber si quedó bien?"]
    D = "Si toca dinero, datos personales o algo legal"
    g = L(840); w, h, s = 150, 150, 34; X = [146 + i * (w + s) for i in range(3)]; yb = 256
    caja(g, 4, 30, 106, 78, B, None, ("Un trabajo nuevo", "fuerte")); g.linea([(116, 69), (X[0] - 10, 69)])
    for i, q in enumerate(Q):
        caja(g, X[i], 0, w, h, (AZC, AMC, ROC)[i], None, (q, "fuerte"), dy=16); num(g, X[i] + w / 2, 38, i + 1, (AZ, AM, RO)[i]); x = X[i] + w
        g.linea([(x + 4, 69), (x + s - 10, 69)]); g.t(x + s / 2 - 1, 58, "sí", "fuerte", a="middle"); g.linea([(X[i] + w / 2, h + 9), (X[i] + w / 2, yb - 8)]); g.t(X[i] + w / 2 + 12, h + 58, "no", "fuerte", "r")
    x = X[2] + w + s; caja(g, x, 0, 836 - x, h, AZ, "Solo", "Lo hace el agente. Revisas una muestra después.")
    g.linea([(57, 117), (57, yb - 8)]); g.t(70, 148, D, "fuerte", w=76)
    caja(g, 4, yb, X[2] + w - 4, 74, AM, "Con voto", "El agente lo prepara completo, con opciones. Decide una persona, con su nombre."); g.guarda("solo-o-con-voto", "¿Solo o con voto?")
    g = L(350); w, h, s = 206, 88, 30; y0 = 84; fin = y0 + 3 * (h + s)
    caja(g, 4, 0, 132, 52, B, None, ("Un trabajo nuevo", "fuerte")); g.linea([(70, 58), (70, y0 - 7)]); g.linea([(143, 14), (322, 14), (322, y0 - 7)]); g.t(312, 36, "Si toca dinero, datos\npersonales o algo legal", "fuerte", "r", "end")
    for i, q in enumerate(Q):
        y = y0 + i * (h + s); caja(g, 4, y, w, h, (AZC, AMC, ROC)[i], None, (q, "fuerte"), a="start", m=44); num(g, 26, y + h / 2 + 9, i + 1, (AZ, AM, RO)[i])
        g.linea([(107, y + h + 8), (107, y + h + s - 6)]); g.t(120, y + h + 20, "sí", "fuerte"); g.linea([(214, y + h / 2), (238, y + h / 2)]); g.t(225, y + h / 2 - 8, "no", "fuerte", "r", "middle")
    caja(g, 246, y0, 102, fin - y0 - s, AM, "Con voto", "El agente lo prepara completo.", "Decide una persona, con su nombre.", m=9)
    caja(g, 4, fin, 344, 82, AZ, "Solo", "Lo hace el agente y deja registro. Revisas una muestra después."); g.guarda("solo-o-con-voto-vertical", "¿Solo o\ncon voto?")

# ------------------------------------------------------------ G2 · El voto completo
def g2():
    R = [("En qué se apoya", "9 de 12 administradores ya mandan ese aviso a mano. Entrevistas de marzo, confirmado.", AZ, "Lo puede preparar un agente"), ("A qué compromete", "Contestar las dudas que lleguen por ese canal. Se apaga desde configuración el mismo día.", AM, "Lo escribes tú"),
         ("A quién afecta", "Los comerciantes con adeudo. Soporte habló con cinco.", RO, "Lo escribes tú")]
    tema = "Avisar por mensaje a los comerciantes con más de 30 días de adeudo"
    def comanda(g, x, w, lado):
        alto = [23 + len(partir(b, w - 60)) * 18 + (24 if not lado else 0) + 22 for _, b, _, _ in R]; ta = partir(tema, w - 40, "fuerte"); top = 40 + len(ta) * 18 + 18; H = top + sum(alto) + 62
        n = 14; d = f"M{x} 0H{x + w}V{H}" + "".join(f"L{x + w - (i + .5) * w / n:g} {H - 9}L{x + w - (i + 1) * w / n:g} {H}" for i in range(n)) + "Z"; g.forma(d, B, 7); g.baja(H + 8)
        g.t(x + 20, 32, "Voto", "heading-xs"); g.t(x + 20, 54, "\n".join(ta), "fuerte"); y = top; g.trazo(f"M{x + 18} {y - 8}H{x + w - 18}", 3)
        for (a, b, c, q), h in zip(R, alto):
            g.tabla(x + 18, y + 8, 18, h - 22, c, 0, 2.2); g.t(x + 48, y + 24, a, "heading-xs"); f = g.t(x + 48, y + 46, b, w=w - 60)
            if lado: g.linea([(x + w + 8, y + h / 2), (lado - 12, y + h / 2)], punta=False); g.t(lado, y + h / 2 + 5, q, "fuerte", "g-t" if c == AZ else "r")
            else: g.t(x + 48, f + 23, q, "fuerte", "g-m" if c == AZ else "r")
            y += h; g.raya(x + 18, y - 4, x + w - 18, y - 4)
        g.t(x + 20, y + 26, "Vota", "etiqueta", "g-m"); mano(g, x + max(70, 34 + ancho("Vota", "etiqueta")), y + 31, "Laura, PM · 14 de abril", 27, giro=-2)
    g = L(840); comanda(g, 30, 530, 624); g.guarda("voto-completo", "Un voto completo"); g = L(350); comanda(g, 6, 342, 0); g.guarda("voto-completo-vertical", "Un voto\ncompleto")

# ------------------------------------------------------------ G3 · El método científico
def g3():
    C = [("Observar", "lo que pasa de verdad", "lupa", AZC), ("Escribir una hipótesis", "de forma que se pueda probar", "foco", AMC), ("Probar", "contra la realidad", "matraz", ROC), ("Aprender", "y volver a empezar", "objetivo", B)]
    U = [("Investigación", "Evidencia lo usa para saber qué construir.", AZ), ("X-Workflow", "Ingeniería lo usa para construir bien.", AM), ("Diseño científico", "Diseño lo usa para equilibrar lo que debería ser con lo que es.", RO)]
    g = L(840); w, h = 188, 152; P_ = [(4, 0), (252, 0), (252, 196), (4, 196)]
    for (x, y), (a, b, d, c) in zip(P_, C): caja(g, x, y, w, h, c, a, b, dy=22, m=8); dib(g, d, x + w / 2, y + 8, 40)
    g.linea([(198, 76), (244, 76)]); g.linea([(346, 162), (346, 189)]); g.linea([(244, 272), (202, 272)]); g.linea([(98, 190), (98, 164)])
    g.t(222, 181, "El mismo ciclo", "fuerte", "r", "middle"); g.raya(470, 0, 470, 348)
    for i, (a, b, c) in enumerate(U): caja(g, 500, i * 122, 336, 104, c, a, b)
    g.guarda("metodo-cientifico", "El método científico", px=42)
    g = L(350); w, h = 152, 126; P_ = [(4, 0), (194, 0), (194, 172), (4, 172)]
    V = [C[0], ("Hipótesis", "escrita para poder probarla", "foco", AMC), C[2], C[3]]
    for (x, y), (a, b, d, c) in zip(P_, V): caja(g, x, y, w, h, c, a, b, dy=18, m=5); dib(g, d, x + w / 2, y + 6, 34)
    g.linea([(162, 63), (187, 63)]); g.linea([(270, 137), (270, 165)]); g.linea([(187, 235), (166, 235)]); g.linea([(80, 166), (80, 138)])
    for i, (a, b, c) in enumerate(U): caja(g, 4, 334 + i * 98, 344, 84, c, a, b)
    g.guarda("metodo-cientifico-vertical", "El método\ncientífico")

# ------------------------------------------------------------ G4 · Doble diamante y capas
def g4():
    D = [("Problema", "construir la cosa correcta", "Generativos: entrevistas, etnografía, análisis de tickets", AZC), ("Solución", "construirla correctamente", "Evaluativos: concepto, usabilidad, A/B tests", AMC)]
    K = ["Estrategia", "Alcance", "Estructura", "Contenido", "Visual"]
    def diamante(g, cx, cy, rx, ry, q, w):
        a, b, m, c = q; g.forma(f"M{cx - rx} {cy}L{cx} {cy - ry}L{cx + rx} {cy}L{cx} {cy + ry}Z", c, 7); g.baja(cy + ry + 8); lm = partir(m, w); y = cy - (len(lm) * 18 + 32) / 2 + 6
        g.t(cx, y, a, "heading-xs", a="middle"); g.t(cx, y + 21, b, "fuerte", a="middle"); g.t(cx, y + 44, "\n".join(lm), a="middle")
    g = L(840); diamante(g, 214, 142, 206, 138, D[0], 250); diamante(g, 630, 142, 206, 138, D[1], 220)
    y = 336; g.t(420, y, "Las capas del diseño: cada una sostiene a la que sigue, y la investigación alimenta a todas", "fuerte", a="middle"); w = 142
    for i, k in enumerate(K): x = 4 + i * 173; caja(g, x, y + 20, w, 46, (AZ, AZC, B, AMC, AM)[i], None, (k, "fuerte")); (g.linea([(x + w + 5, y + 43), (x + 165, y + 43)]) if i < 4 else None)
    g.guarda("doble-diamante", "El doble diamante")
    g = L(350); diamante(g, 178, 124, 170, 122, D[0], 190); diamante(g, 178, 386, 170, 122, D[1], 180); y = 552
    g.t(176, y, "Las capas del diseño", "heading-xs", a="middle"); g.t(176, y + 22, "Cada una sostiene a la de arriba, y la investigación alimenta a todas.", a="middle", w=320)
    for i, k in enumerate(K[::-1]): m = (4 - i) * 26; caja(g, 6 + m, y + 58 + i * 46, 340 - 2 * m, 38, (AM, AMC, B, AZC, AZ)[i], None, (k, "fuerte"), hondo=4)
    g.guarda("doble-diamante-vertical", "El doble\ndiamante")

# ------------------------------------------------------------ G5 · Los dos ejes, cruzados
def g5():
    C = [("Entrevista exploratoria", "metodo-entrevista", AZC), ("Prueba de concepto", "metodo-concepto", AMC), ("Encuesta abierta", "metodo-encuestas", AZ), ("A/B test", "metodo-ab", AM)]
    N = ["para entender el problema", "para saber si resuena", "a base masiva, para ver patrones nuevos", "para saber cuál gana"]
    def tabla(g, x, y, w, h, s, iw, col, fil):
        for i, (a, p, c) in enumerate(C):
            if w < 200: a = ("Entrevista", "Prueba de concepto", "Encuesta abierta", "A/B test")[i]
            X, Y = x + i % 2 * (w + s), y + i // 2 * (h + s); g.tabla(X, Y, w, h, c, 6, 2.5); portada(g, p, X + w / 2 - iw / 2, Y + 4, iw); ls = partir(a, w - 16, "heading-xs"); yy = Y + iw * .875 + 26
            g.t(X + w / 2, yy, "\n".join(ls), "heading-xs", a="middle"); g.t(X + w / 2, yy + len(ls) * 23 - 3, "para ver patrones" if w < 200 and i == 2 else N[i], a="middle", w=w - 16)
        for i, (a, b) in enumerate(col): X = x + i * (w + s) + w / 2; g.letra(X, y - 30, a, 17); g.t(X, y - 11, b, c="g-m", a="middle")
        for i, (a, b) in enumerate(fil): g.o.append(f'<g transform="translate({x - 34} {y + i * (h + s) + h / 2}) rotate(-90)">'); g.letra(0, 0, a, 17); g.t(0, 19, b, c="g-m", a="middle"); g.o.append("</g>")
    g = L(840); tabla(g, 80, 48, 366, 194, 22, 138, [("Generativo", "produce información nueva"), ("Evaluativo", "confirma o rechaza")], [("Descriptivo", "cómo lo hacen"), ("Analítico", "cuántos lo hacen")]); g.guarda("ejes-de-research", "Los dos ejes, cruzados", px=42)
    g = L(350); tabla(g, 50, 48, 140, 196, 14, 112, [("Generativo", "algo nuevo"), ("Evaluativo", "¿funciona?")], [("Descriptivo", "cómo lo hacen"), ("Analítico", "cuántos lo hacen")]); g.guarda("ejes-de-research-vertical", "Los dos ejes,\ncruzados")

# ------------------------------------------------------------ G6 · Análisis a ciegas
def g6():
    E = (AM, AZ, None, RO, AM); F = (AM, AZ, RO, None, AM)
    def notas(g, x, y, w, h, tit, L_):
        g.tabla(x, y, w, h, B, 6, 2.6); g.t(x + 16, y + 28, tit, "fuerte"); p = (h - 46) / len(L_)
        for i, c in enumerate(L_): Y = y + 42 + i * p; g.chip(x + 15, Y - 1, 18, 16, c or B); g.trazo(f"M{x + 43} {Y + 7}h{(w - 62) * (1 - i % 3 * .16):g}", 3, "#cbbda2")
    g = L(840); g.tabla(4, 62, 150, 132, AMC, 6, 2.6); g.t(79, 92, "Las mismas\ntranscripciones", "fuerte", a="middle"); g.renglones(26, 132, 106, 4, 13, T)
    g.linea([(162, 110), (184, 110), (184, 58), (212, 58)]); g.linea([(162, 150), (184, 150), (184, 214), (212, 214)])
    notas(g, 222, 0, 196, 122, "Facilitador", E); notas(g, 222, 152, 196, 122, "Observador o tercero", F); g.trazo("M206 137H434", 6); g.sobre(320, 137, "sin verse", T)
    g.linea([(426, 60), (454, 60), (454, 137), (474, 137)], punta=False); g.linea([(426, 214), (454, 214), (454, 137), (474, 137)]); g.bola(506, 137, 27, AM, 3.4); g.trazo("M494 131H518M494 143H518", 5)
    g.linea([(539, 124), (560, 124), (560, 58), (586, 58)]); g.linea([(539, 150), (560, 150), (560, 214), (586, 214)])
    caja(g, 596, 0, 240, 118, AZ, "Coinciden", "El código es confiable y pasa al hallazgo."); caja(g, 596, 154, 240, 118, ROC, "Difieren", "Es ambiguo. Se reporta así, o sale del veredicto."); g.guarda("analisis-a-ciegas", "Análisis a ciegas")
    g = L(350); caja(g, 66, 0, 220, 44, AMC, None, ("Las mismas transcripciones", "fuerte")); g.rama([176, 86, 266], 50, 86); notas(g, 6, 88, 160, 150, "Facilitador", E); notas(g, 186, 88, 160, 150, "Observador", F); g.trazo("M174 78V252", 6)
    g.linea([(86, 252), (86, 284), (140, 284)]); g.linea([(266, 252), (266, 284), (212, 284)]); g.bola(176, 284, 25, AM, 3.4); g.trazo("M165 279H187M165 290H187", 5); g.rama([176, 86, 266], 314, 352)
    caja(g, 6, 356, 160, 124, AZ, "Coinciden", "El código es confiable y pasa al hallazgo."); caja(g, 186, 356, 160, 124, ROC, "Difieren", "Es ambiguo. Se reporta así, o sale del veredicto."); g.guarda("analisis-a-ciegas-vertical", "Análisis\na ciegas")

def muro(g, x, y, w, h):
    """Hiladas de tabique que sostienen lo de arriba: mientras más hay, más confiable."""
    n = int(h // 17); y += h - n * 17
    for i in range(n):
        g.trazo(f"M{x + 2} {y + i * 17:g}H{x + w - 2}", 1.8)
        for k in range(5): X = x + (22 if i % 2 else 41) + k * 39; (g.trazo(f"M{X} {y + i * 17:g}v17", 1.8) if X < x + w - 6 else None)

# ------------------------------------------------------------ G7 · Qué tan confiable es
def g7():
    N = [("Confirmado", "Alcanza para comprometerse.", AZ), ("Respaldado", "Para comprometerse con algo que se puede deshacer.", AZC), ("Direccional", "Para decidir qué investigar.", AMC), ("Supuesto", "Para avanzar con la duda escrita.", ROC), ("Simulado", "Para ensayar. Nunca se presenta como real.", "punteada")]
    g = L(840); w = 156; H = (264, 224, 184, 144, 104)
    for i, ((a, b, c), h) in enumerate(zip(N, H)): x = 6 + i * 169; fin = caja(g, x, 264 - h, w, h, c, a, b, arriba=True, m=6) + 14; muro(g, x, fin, w, 262 - fin)
    g.trazo("M0 274H840", 5); g.t(4, 298, "Más confiable", "fuerte"); g.t(836, 298, "Menos confiable", "fuerte", a="end"); g.linea([(18 + ancho("Más confiable", "fuerte"), 293), (822 - ancho("Menos confiable", "fuerte"), 293)]); g.guarda("que-tan-firme", "¿Qué tan confiable es?")
    g = L(350)
    for i, (a, b, c) in enumerate(N): caja(g, 6, i * 90, 340 - i * 26, 78, c, a, b, a="start", m=10)
    g.guarda("que-tan-firme-vertical", "¿Qué tan\nconfiable es?")

# ------------------------------------------------------------ G8 · El expediente
FASES = [("D1", "Descubrir", ["PRD"], AZC), ("D2", "Diseñar", ["Resumen de Diseño", "Plan de Investigación", "Reporte de Hallazgos", "RFC", "Especificación de Diseño"], AZ), ("D3", "Desarrollar", ["ADR, si aplica"], AMC), ("D4", "Desplegar", ["Lista de Lanzamiento"], AM), ("D5", "Demostrar", ["Reporte de Impacto", "Post Mortem, si aplica"], RO)]
def g8():
    g = L(840); g.forma("M4 26H20L30 6H282L294 26H836V372H4Z", AMC, 8); g.baja(384); g.t(42, 25, "Especificación de Iniciativa", "etiqueta")
    caja(g, 24, 44, 792, 58, B, None, ("Página raíz", "fuerte"), "Resumen ejecutivo, bitácora y estado actual de la iniciativa"); x = 24; WX = (124, 222, 130, 134, 142)
    for (n, a, D, c), w in zip(FASES, WX):
        g.d(f"M{x + 6} 158V124H{x + 74}V158Z", c, stroke=T, stroke_width=2.5, stroke_linejoin="round"); g.tabla(x, 154, w, 200, c, 5, 2.5); g.d(f"M{x + 8} 150H{x + 72}V160H{x + 8}Z", c); g.talla(x + 40, 150, n, 21, B, 3); g.letra(x + w / 2, 180, a, 15); y = 192
        for d in D: ls = partir(d, w - 26); h = len(ls) * 18 + 7; g.tabla(x + 9, y, w - 18, h, B, 3, 2); g.t(x + w / 2, y + 17, "\n".join(ls), a="middle"); y += h + 7
        x += w + 10
    g.guarda("initiative-spec", "El expediente")
    g = L(350); alto = [44 + sum(len(partir(d, 176)) * 18 + 16 for d in D) for _, _, D, _ in FASES]; alto = [max(56, 14 + sum(len(partir(d, 176)) * 18 + 15 for d in D)) for _, _, D, _ in FASES]; H = 130 + sum(alto) + 5 * 12
    g.forma(f"M4 24H12L20 6H190L200 24H346V{H}H4Z", AMC, 7); g.baja(H + 9); g.t(24, 24, "Especificación de Iniciativa" if EN else "Especificación", "etiqueta"); caja(g, 16, 40, 318, 72, B, None, ("Página raíz", "fuerte"), "Resumen ejecutivo, bitácora y estado actual"); y = 128
    izq = max(112, *(ancho(f[1], "fuerte") + 32 for f in FASES))                                  # deja lugar para el nombre más largo
    for (n, a, D, c), h in zip(FASES, alto):
        g.tabla(16, y, 318, h, c, 5, 2.5); g.talla(44, y + 32, n, 22, B, 3); g.t(24, y + 50, a, "fuerte"); yy = y + (h - sum(len(partir(d, 176)) * 18 + 8 for d in D) - 7 * (len(D) - 1)) / 2
        for d in D: hh = len(partir(d, 176)) * 18 + 8; g.tabla(izq, yy, 322 - izq, hh, B, 3, 2); g.t((izq + 322) / 2, yy + 18, d, a="middle", w=190); yy += hh + 7
        y += h + 12
    g.guarda("initiative-spec-vertical", "El expediente")

# ------------------------------------------------------------ G9 · Tres ventanillas
def g9():
    V = [("Producto", "Qué debe hacer", "PM", "PRD", AZ), ("Diseño", "Cómo lo usa la gente", "PD", "Resumen y Especificación", RO), ("Técnico", "Cómo se construye", "EM", "RFC", AM)]
    def puesto(g, x, y, w, h, q):
        a, b, r, d, c = q; g.tabla(x + 8, y + 40, w - 16, h - 40, B, 6, 2.6); n = 6; p = w / n
        g.toldo(x, y, w, c, n)
        g.t(x + w / 2, y + 74, a, "heading-xs", a="middle"); g.t(x + w / 2, y + 95, b, "fuerte", a="middle"); g.tabla(x + 24, y + 108, w - 48, 30, c, 3, 2.2); g.t(x + w / 2, y + 128, "Decide " + r, "fuerte", a="middle"); g.t(x + w / 2, y + 158, d, c="g-m", a="middle")
    g = L(840); w, s = 218, 90
    for i, q in enumerate(V): puesto(g, 4 + i * (w + s), 0, w, 172, q)
    for i in range(2): x = 4 + w + i * (w + s); g.linea([(x + 4, 80), (x + s - 6, 80)]); g.t(x + s / 2 - 2, 68, "guía a", "fuerte", a="middle"); g.linea([(x + s - 6, 132), (x + 6, 132)], dash=True); g.t(x + s / 2, 152, "informa", "fuerte", "r", "middle")
    caja(g, 150, 206, 540, 46, AMC, None, ("Todos aportan. Cada quien tiene la última palabra en lo suyo.", "fuerte")); g.guarda("tres-ventanillas", "Tres ventanillas")
    g = L(350)
    for i, q in enumerate(V):
        y = i * 232; puesto(g, 56, y, 238, 172, q)
        if i < 2: g.linea([(130, y + 184), (130, y + 224)]); g.t(120, y + 209, "guía a", "fuerte", a="end"); g.linea([(220, y + 224), (220, y + 186)], dash=True); g.t(230, y + 209, "informa", "fuerte", "r")
    caja(g, 6, 660, 340, 58, AMC, None, ("Todos aportan. Cada quien tiene la última palabra en lo suyo.", "fuerte")); g.guarda("tres-ventanillas-vertical", "Tres\nventanillas")

# ------------------------------------------------------------ G10 · El camino y sus controles
def caseta(g, x, y, c):
    """Una pluma de paso: el poste y la barra levantada."""
    g.o.append(f'<g transform="translate({x:g} {y:g})">'); g.d("M-9 0H9V34H-9Z", c, stroke=T, stroke_width=2.6, stroke_linejoin="round")
    g.o.append('<g transform="rotate(-38 0 4)">'); g.d("M-4 -1H52V8H-4Z", B, stroke=T, stroke_width=2.6)
    for i in range(3): g.d(f"M{6 + i * 16} 0h8v7h-8Z", RO)
    g.o.append("</g>"); g.bola(0, 4, 5, B, 2.4); g.o.append("</g>")
def g10():
    K = [("PRD aprobado", "Hay evidencia del problema.", "Vota PM"), ("Arranque", "Resumen, Reporte de Hallazgos, RFC y Especificación publicados.", "Vota PM"), ("Dos revisiones", "Se respetó lo que se diseñó.", "Las conduce PD"), ("Datos de uso", "Lanzar no cierra el proyecto. Los datos dicen si se resolvió.", "Mide Data y Analítica")]
    A = [("D2 ligero", "Al arranque llegan solo el RFC y la Especificación de Diseño.", AMC), ("Lanzar para aprender", "PM aprueba el plan: grupo, umbral y fecha de cierre.", AZC), ("Directo", "Sin arranque. Se revisa contra su regla y se audita una muestra.", B)]
    w = max(92, *(ancho(c[1], "fuerte") + 14 for c in CINCO)); s = (840 - 5 * w) / 4                 # una palabra larga ensancha las cinco casillas
    g = L(840); g.trazo("M10 62H830", 26, T); g.trazo("M10 62H830", 20, "#d9cfbc"); g.o.append(f'<path d="M14 62H826" stroke="{B}" stroke-width="3" stroke-dasharray="12 10" fill="none"/>')
    for i, (n, a, _, _, c) in enumerate(CINCO): x = 4 + i * (w + s); g.tabla(x, 22, w - 1, 78, c, 5, 2.5); g.talla(x + w / 2, 58, n, 27, B, 3); g.t(x + w / 2, 84, a, "fuerte", a="middle")
    for i, (a, b, q) in enumerate(K):
        x = 4 + w + s / 2 + i * (w + s); caseta(g, x - 6, 40, AM); g.raya(x, 84, x, 126); caja(g, x - 86, 128, 172, 142, B, a, b, (q, "fuerte", "r"), m=9)
    g.linea([(796, 108), (796, 298), (780, 298)]) ; caja(g, 470, 284, 302, 58, RO, None, ("Voto de cierre de PM:", "fuerte"), "sigue, se ajusta o se retira")
    g.t(4, 340, "Las rutas cortas pasan distinto", "heading-xs"); wa = 268
    for i, (a, b, c) in enumerate(A): caja(g, 4 + i * 283, 362, wa, 98, c, a, b)
    g.guarda("controles", "Los controles del camino", px=40)
    g = L(350); y = 0; g.trazo("M52 20V790", 26, T); g.trazo("M52 20V790", 20, "#d9cfbc"); g.o.append(f'<path d="M52 24V786" stroke="{B}" stroke-width="3" stroke-dasharray="12 10" fill="none"/>')
    for i, (n, a, _, _, c) in enumerate(CINCO):
        g.tabla(52 - w / 2, y, w, 66, c, 5, 2.5); g.talla(52, y + 32, n, 25, B, 3); g.t(52, y + 55, a, "fuerte", a="middle")
        if i < 4: q = K[i]; h = 118 if i in (1, 3) else 100; caseta(g, 44, y + 104, AM); caja(g, 118, y + 62, 228, h, B, q[0], q[1], (q[2], "fuerte", "r"), m=9)
        y += 187
    caja(g, 118, 748, 228, 66, RO, None, ("Voto de cierre de PM:", "fuerte"), "sigue, se ajusta o se retira"); g.t(176, 862, "Las rutas cortas", "heading-xs", a="middle")
    for i, (a, b, c) in enumerate(A): caja(g, 6, 880 + i * 94, 340, 80, c, a, b)
    g.guarda("controles-vertical", "Los controles\ndel camino")

# ------------------------------------------------------------ G11 · Abrir por pasos
def g11():
    P_ = [("El equipo", "en el ambiente de pruebas", "Lo abre EM, o un agente", AZC, 2), ("Un grupo chico", "que aceptó probar", "Lo abre EM", AMC, 6), ("Todos", "", "Lo abre PM, con EM y Data y Analítica", RO, 19)]
    S = ["La sección técnica de la lista está completa", "Lo usaron de verdad y el regreso se probó"]
    def bulto(g, cx, cy, r, c, n):
        g.bola(cx, cy, r, c, 3); k = 0
        for i in range(60):
            if k >= n: break
            a = i * 2.39996; q = 12.5 * math.sqrt(i + (.35 if n > 2 else 1));
            if q < r - 12: g.bola(cx + q * math.cos(a), cy + q * math.sin(a), 6.4, B, 2.2); k += 1
        g.baja(cy + r + 8)
    g = L(840); X, R = (110, 392, 700), (42, 66, 98)
    for i, (x, r, (a, b, d, c, n)) in enumerate(zip(X, R, P_)):
        bulto(g, x, 200 - r, r, c, n); y = 234; num(g, x - ancho(a, "heading-xs") / 2 - 20, y + 3, i + 1, (AZ, AM, RO)[i], 24); y = g.t(x + 4, y, a, "heading-xs", a="middle")
        if b: y = g.t(x, y + 21, b, a="middle")
        g.t(x, y + 23, d, "fuerte", a="middle", w=210)
    for i, (x0, x1) in enumerate(((160, 316), (466, 592))): g.linea([(x0, 150), (x1, 150)]); ls = partir(S[i], 136 if not i else 118); g.t((x0 + x1) / 2 - 3, 138 - (len(ls) - 1) * 18, "\n".join(ls), a="middle")
    g.guarda("abrir-por-pasos", "Abrir por pasos")
    g = L(350); y = 0
    for i, (r, (a, b, d, c, n)) in enumerate(zip((34, 48, 62), P_)):
        cy = y + r + 2; bulto(g, 78, cy, r, c, n); yy = cy - 22; num(g, 166, yy + 3, i + 1, (AZ, AM, RO)[i], 22); yy = g.t(184, yy, a, "heading-xs")
        if b: yy = g.t(160, yy + 21, b)
        g.t(160, yy + 22, d, "fuerte", w=184); y = cy + r
        if i < 2: g.linea([(78, y + 14), (78, y + 56)]); g.t(96, y + 32, S[i], w=246); y += 66
    g.guarda("abrir-por-pasos-vertical", "Abrir\npor pasos")

# ------------------------------------------------------------ G12 · Los cuatro niveles
def g12():
    N = [("PD I", "Aprende el oficio, con supervisión.", "una función", AZC), ("PD II", "Ejecuta de forma autónoma y decide con criterio.", "su área del producto", AZ), ("Senior PD", "Influye sin autoridad.", "el producto completo", AM), ("Lead PD", "Define la estrategia y construye músculo en otros.", "el negocio completo", RO)]
    g = L(840); w = 196; H = (142, 190, 238, 286)
    for i, ((a, b, q, c), h) in enumerate(zip(N, H)):
        x = 6 + i * 210; y = 356 - h; g.tabla(x, y, w, h, c, 6, 2.6); cara(g, x + w / 2, y - 51, 16, (AMC, ROC, AZC, AMC)[i]); fin = caja(g, x, y, w, 142, None, a, b, ("Alcanza " + q, "fuerte"), arriba=True, dy=-8) + 14; muro(g, x, fin, w, 354 - fin)
    g.trazo("M0 366H840", 5); g.baja(372); g.guarda("cuatro-niveles", "Cuatro niveles")
    g = L(350)
    for i, (a, b, q, c) in enumerate(N): y = (3 - i) * 120; w = 226 + i * 38; g.tabla(6, y, w, 106, c, 5, 2.5); caja(g, 6, y, w, 106, None, a, b, ("Alcanza " + q, "fuerte"), a="start", m=9)
    g.t(344, 446, "Se sube desde aquí", "fuerte", "r", "end", w=90); g.guarda("cuatro-niveles-vertical", "Cuatro\nniveles")

# ------------------------------------------------------------ G13 · Cuántos abrir
def g13():
    N = [("Todos", "Tarea nueva", range(10), AZC), ("1 de cada 5", "Con diez seguidos bien", (2, 8), AMC), ("1 de cada 10", "Con otros diez sin fallas", (6,), ROC)]
    def lote(g, x, y, on):
        for i in range(10):
            X, Y = x + i % 5 * 34, y + i // 5 * 40; g.tabla(X, Y, 25, 31, B, 3, 2.2); g.renglones(X + 5, Y + 9, 15, 3, 7, "#b9ab95", 2)
            if i in on: g.palomita(X + 14, Y + 15, .85)
    g = L(840); w, s = 224, 76
    for i, (a, b, on, c) in enumerate(N):
        x = 6 + i * (w + s); g.tabla(x, 0, w, 178, c, 6, 2.6); g.t(x + w / 2, 32, a, "heading-xs", a="middle"); g.t(x + w / 2, 53, b, a="middle"); lote(g, x + (w - 161) / 2, 74, on)
        if i < 2: g.linea([(x + w + 8, 92), (x + w + s - 10, 92)])
    g.linea([(720, 192), (720, 226), (118, 226), (118, 194)], dash=True); g.linea([(418, 192), (418, 226)], dash=True, punta=False); g.sobre(268, 226, "con un “no pasa”, otra vez todos"); g.baja(240); g.guarda("cuantos-abrir", "¿Cuántos abrir?")
    g = L(350)
    for i, (a, b, on, c) in enumerate(N):
        y = i * 206; g.tabla(56, y, 290, 170, c, 6, 2.6); g.t(201, y + 30, a, "heading-xs", a="middle"); g.t(201, y + 51, b, a="middle"); lote(g, 120, y + 72, on)
        if i < 2: g.linea([(201, y + 180), (201, y + 199)])
    g.linea([(48, 497), (22, 497), (22, 85), (46, 85)], dash=True); g.linea([(48, 291), (22, 291)], dash=True, punta=False); g.o.append('<g transform="translate(12 190) rotate(-90)">'); g.t(0, 0, "con un “no pasa”, otra vez todos", "fuerte", "r", "middle"); g.o.append("</g>"); g.guarda("cuantos-abrir-vertical", "¿Cuántos\nabrir?")

# ------------------------------------------------------------ G14 · El ciclo completo de la evidencia
def g14():
    P_ = [("D1", "Aprendizajes", "de la investigación generativa", AZC), ("D2", "Concepto", "reporte y veredicto por apuesta", AZ), ("D3", "Usabilidad", "la interfaz, con gente", AMC), ("D4", "Beta", "o lanzamiento discreto", AM), ("D5", "Impacto", "lo que pasó de verdad", RO)]
    NO, SI = ("No", "Es una señal de alerta. La práctica se revisa en la semana de cierre."), ("Sí", "Se guarda como conocimiento en el repositorio de evidencia.")
    g = L(840); w = 146
    for i, (n, a, b, c) in enumerate(P_):
        x = 6 + i * 172; g.tabla(x, 0, w, 146, c, 5, 2.5); g.talla(x + w / 2, 34, n, 23, B, 3); ls = partir(a, (w - 8) * 1.18, "heading-xs"); [g.letra(x + w / 2, 60 + k * 20, l, 16.2) for k, l in enumerate(ls)]; g.t(x + w / 2, 62 + len(ls) * 20, b, a="middle", w=w - 12)
        if i < 4: g.linea([(x + w + 4, 73), (x + 164, 73)])
    caja(g, 262, 200, 320, 66, B, None, ("¿Se cumplió lo que predijo la investigación?", "fuerte")); g.linea([(767, 158), (767, 233), (592, 233)])
    caja(g, 6, 188, 212, 92, ROC, *NO); caja(g, 262, 316, 320, 82, AZ, *SI); g.linea([(254, 233), (228, 233)]); g.linea([(422, 276), (422, 308)])
    g.linea([(112, 180), (112, 158)], dash=True); g.t(124, 174, "y el ciclo vuelve a empezar", "fuerte", "r"); g.guarda("ciclo-de-la-evidencia", "¿Predice o adivina?")
    g = L(350)
    for i, (n, a, b, c) in enumerate(P_):
        y = i * 88; g.tabla(6, y, 340, 64, c, 5, 2.5); g.talla(38, y + 41, n, 25, B, 3); g.t(76, y + 28, a, "heading-xs"); g.t(76, y + 49, b); g.linea([(176, y + 71), (176, y + 82)])
    caja(g, 6, 440, 340, 48, B, None, ("¿Se cumplió lo que predijo la investigación?", "fuerte")); g.rama([176, 88, 264], 493, 530); caja(g, 6, 534, 162, 138, ROC, *NO); caja(g, 184, 534, 162, 138, AZ, *SI); g.guarda("ciclo-de-la-evidencia-vertical", "¿Predice\no adivina?")

# ------------------------------------------------------------ G15 · De cerca y de lejos
def g15():
    U = ("Usuarios", "De cerca: la persona", "¿Cómo usa el producto? ¿Por qué actúa así?", AZC); M_ = ("Mercado", "De lejos: la industria", "¿Quién es quién? ¿Qué oportunidades y amenazas hay?", AMC)
    def cerca(g, x, y): g.lupa(x - 6, y - 6, 39, B); cara(g, x - 6, y - 14, 14, AM)
    def lejos(g, x, y):
        g.trazo(f"M{x - 84} {y + 50}H{x + 84}", 4)
        for i, (h, c) in enumerate(((34, B), (58, AM), (44, AZC), (76, RO), (50, B), (30, AMC))): X = x - 78 + i * 27; g.tabla(X, y + 48 - h, 21, h, c, 3, 2.3); g.d(f"M{X + 6} {y + 56 - h}h9v7h-9Z", T)
    def panel(g, x, y, w, q, f): a, b, t, c = q; g.tabla(x, y, w, 268, c, 7, 2.6); f(g, x + w / 2 - (12 if f is cerca else 0), y + 72); caja(g, x, y + 140, w, 124, None, a, (b, "fuerte"), t, hondo=0)
    g = L(840); panel(g, 6, 0, 370, U, cerca); panel(g, 464, 0, 370, M_, lejos); g.talla(422, 152, "+", 56, AM, 4); g.trazo("M190 292Q190 312 220 312H620Q650 312 650 292M420 312V326", 3)
    caja(g, 220, 332, 400, 62, RO, "Investigación de Producto"); g.guarda("usuarios-y-mercado", "Dos alturas")
    g = L(350); panel(g, 6, 0, 340, U, cerca); g.talla(176, 322, "+", 48, AM, 4); panel(g, 6, 334, 340, M_, lejos); g.linea([(176, 616), (176, 636)]); caja(g, 6, 642, 340, 70, RO, "Investigación de Producto"); g.guarda("usuarios-y-mercado-vertical", "Dos alturas")

# ------------------------------------------------------------ G16 · La fórmula del objetivo
def g16():
    F = [("Qué", "Qué queremos hacer", "Explorar", AZC), ("Pregunta", "La pregunta clave", "cuáles son los pasos que sigue el usuario para registrar el cobro de cuota de plaza", AZ), ("De quién", "Los participantes", "en administraciones de mercados medianos y grandes", AMC), ("Para qué", "Lo que se va a decidir", "para identificar oportunidades de simplificación del flujo", RO)]
    Z = "La prueba: si lo puedes terminar con “y según lo que descubramos, vamos a decidir si X o Y”, está bien escrito."
    def pieza(g, x, y, w, h, c, d, sig):
        """Una pieza de rompecabezas: la saliente entra en la que sigue."""
        k = f"M{x} {y}H{x + w}V{y + h / 2 - 14}C{x + w + 26} {y + h / 2 - 26} {x + w + 26} {y + h / 2 + 26} {x + w} {y + h / 2 + 14}V{y + h}H{x}Z" if d == "h" and sig else f"M{x} {y}H{x + w}V{y + h}H{x + w / 2 + 14}C{x + w / 2 + 26} {y + h + 24} {x + w / 2 - 26} {y + h + 24} {x + w / 2 - 14} {y + h}H{x}Z" if sig else f"M{x} {y}H{x + w}V{y + h}H{x}Z"
        g.forma(k, c, 6); g.baja(y + h + 8)
    g = L(840); w = 204; h = 196
    for i in (3, 2, 1, 0): a, b, t, c = F[i]; x = 8 + i * 208; pieza(g, x, 0, w, h, c, "h", i < 3); caja(g, x + (12 if i else 0), 0, w - (12 if i else 0), h, None, a, (b, "caption"), ("“" + t + "”", "fuerte"), m=10)
    caja(g, 40, 228, 760, 58, B, None, (Z, "fuerte")); g.guarda("formula-del-objetivo", "La fórmula del objetivo", px=42)
    g = L(350); H = (92, 128, 110, 110); Y = [0, 98, 232, 348]
    for i in (3, 2, 1, 0): a, b, t, c = F[i]; pieza(g, 8, Y[i], 336, H[i], c, "v", i < 3); caja(g, 8, Y[i] + (10 if i else 0), 336, H[i] - (10 if i else 0), None, a, b, ("“" + t + "”", "fuerte"), m=14)
    caja(g, 8, 480, 336, 88, B, None, (Z, "fuerte")); g.guarda("formula-del-objetivo-vertical", "La fórmula\ndel objetivo")

# ------------------------------------------------------------ G17 · Qué tan cerca está la fuente
def g17():
    F = [("Primaria", "La oyes y la ves tú, en su contexto o en una sesión.", "Calidad máxima", "Con esto se validan hipótesis.", AZ), ("Secundaria", "Te la cuenta quien trata con ella: Customer Success, gerentes, Legal.", "Calidad media", "Complementa. Trae los sesgos de quien cuenta.", AMC), ("Terciaria", "La lees en un reporte de la industria.", "Calidad baja para decidir producto", "Sirve de contexto de mercado.", ROC)]
    g = L(840); cara(g, 56, 74, 24, AM); g.t(56, 172, "La persona que usa el producto", "fuerte", a="middle", w=112); g.trazo("M112 100H836", 3)
    for i in range(24): X = 122 + i * 30; g.trazo(f"M{X} {94 if i % 4 else 88}V{106 if i % 4 else 112}", 2)
    for i, (a, b, q, d, c) in enumerate(F): x = (140, 376, 612)[i]; g.bola(x + 108, 100, 9, c, 3); g.linea([(x + 108, 114), (x + 108, 128)], punta=False); caja(g, x, 130, 216, 176, c, a, b, (q, "fuerte"), d, m=10)
    g.t(140, 74, "más cerca", "fuerte"); g.t(832, 74, "más lejos", "fuerte", a="end"); g.linea([(222, 69), (748, 69)]); g.guarda("que-tan-cerca", "¿Qué tan cerca está?", px=42)
    g = L(350); cara(g, 40, 22, 19, AM); g.t(84, 40, "La persona que usa el producto", "fuerte", w=240); g.trazo("M40 84V566", 3)
    for i in range(15): g.trazo(f"M{34 if i % 5 else 28} {98 + i * 33}H{46 if i % 5 else 52}", 2)
    for i, (a, b, q, d, c) in enumerate(F): y = 92 + i * 164; g.bola(40, y + 74, 9, c, 3); g.linea([(52, y + 74), (68, y + 74)], punta=False); caja(g, 72, y, 274, 148, c, a, b, (q, "fuerte"), d, m=9)
    g.t(40, 588, "más lejos", "fuerte", a="middle"); g.guarda("que-tan-cerca-vertical", "¿Qué tan\ncerca está?")

# ------------------------------------------------------------ G18 · Del veredicto a la decisión
def g18():
    Q = [("Pasa", "la evidencia la respalda", "p"), ("Ambiguo", "es mixta o no alcanza", "a"), ("No pasa", "la evidencia la contradice", "t")]; S = [("Rojo", "2 o menos pasan", "descartar", COLOR["chile"][0]), ("Ámbar", "3 o 4 pasan", "cambio acotado", AM), ("Verde", "5 o más pasan", "construir", VE)]
    def marca(g, x, y, k): g.palomita(x, y, 1.2) if k == "p" else g.tache(x, y, 1.2) if k == "t" else g.letra(x, y + 9, "?", 27, "#875200")
    def lista(g, x, y, w, p):
        for i, (a, b, k) in enumerate(Q): Y = y + i * p; g.tabla(x, Y, w, p - 16, B, 5, 2.5); marca(g, x + 34, Y + (p - 16) / 2, k); g.t(x + 66, Y + (p - 16) / 2 - 3, a, "heading-xs"); g.t(x + 66, Y + (p - 16) / 2 + 17, b)
    def semaforo(g, x, y, p, tx, w):
        g.tabla(x, y, 78, 3 * p, T, 6, 3)
        for i, (a, b, d, c) in enumerate(S): Y = y + p / 2 + i * p; g.bola(x + 39, Y, 25, c, 2); g.t(tx, Y - 6, a, "heading-xs"); g.t(tx, Y + 15, b + ": " + d if w > 200 else b, "fuerte" if w > 200 else "caption"); (g.t(tx, Y + 33, d, "fuerte") if w <= 200 else None)
    g = L(840); g.t(6, 14, "Cada apuesta recibe un veredicto", "fuerte"); lista(g, 6, 30, 292, 88); g.linea([(308, 152), (344, 152)]); caja(g, 354, 104, 112, 96, AMC, None, ("Se cuenta cuántas pasan", "fuerte")); g.linea([(476, 152), (512, 152)])
    semaforo(g, 526, 28, 84, 622, 240); g.t(526, 14, "Y el estudio, un color", "fuerte"); g.t(420, 316, "Los umbrales se escriben antes de ver los datos. Estos son un ejemplo.", c="g-m", a="middle"); g.guarda("veredicto", "Del dato a la decisión", px=42)
    g = L(350); g.t(176, 14, "Cada apuesta recibe un veredicto", "fuerte", a="middle"); lista(g, 6, 28, 340, 80); g.linea([(176, 262), (176, 280)]); caja(g, 66, 286, 220, 44, AMC, None, ("Se cuenta cuántas pasan", "fuerte")); g.linea([(176, 338), (176, 356)])
    semaforo(g, 40, 364, 84, 140, 200); g.t(176, 650, "Los umbrales se escriben antes de ver los datos. Estos son un ejemplo.", c="g-m", a="middle", w=310); g.guarda("veredicto-vertical", "Del dato\na la decisión")

# ------------------------------------------------------------ G19 · Avisa antes, confirma después
def g19():
    N = [("Oportunidad", "Lo que se resuelve", "El administrador nuevo no sabe qué pasos le faltan.", ROC), ("Resultado", "Avisa antes: es adelantado", "% de administradores nuevos que completan la activación en 14 días.", RO), ("NSM", "Confirma después: es rezagado", "Número de cuentas activas.", AM)]
    g = L(840); w = 236; g.trazo("M6 196H832M820 184L834 196L820 208", 6)
    for i, (a, b, t, c) in enumerate(N): x = 6 + i * 292; caja(g, x, 0, w, 146, c, a, (b, "fuerte"), t); g.linea([(x + w / 2, 156), (x + w / 2, 180)], punta=False); g.bola(x + w / 2, 196, 11, c, 3.4); (g.linea([(x + w + 6, 73), (x + 282, 73)]) if i < 2 else None)
    g.t(832, 232, "el tiempo", "fuerte", a="end")
    g.guarda("antes-y-despues", "Avisa antes o confirma", px=42)
    g = L(350); g.trazo("M22 6V436M10 424L22 438L34 424", 6)
    for i, (a, b, t, c) in enumerate(N): y = i * 148; caja(g, 62, y, 284, 122, c, a, (b, "fuerte"), t); g.bola(22, y + 61, 11, c, 3.4); g.linea([(36, y + 61), (54, y + 61)], punta=False)
    g.t(8, 462, "el tiempo", "fuerte"); g.guarda("antes-y-despues-vertical", "Avisa antes\no confirma")

# ------------------------------------------------------------ G20 · El trío y su mesa
def g20():
    P_ = [("PM", "¿Tiene sentido para el negocio?", AZ), ("PD", "¿La gente lo necesita o lo quiere?", RO), ("EM", "¿Podemos construirlo y que escale?", AM)]
    O = [("Data y Analítica", "pone los números que sostienen las tres respuestas", AZC), ("Customer Success", "está adentro desde el principio, con la voz del cliente", ROC)]
    def burb(g, x, y, w, t, c): ls = partir(t, w - 22, "fuerte"); h = len(ls) * 18 + 22; g.burbuja(x, y - h, w, h, B); g.t(x + w / 2, y - h + 26, "\n".join(ls), "fuerte", a="middle")
    g = L(840)
    for i, (a, t, c) in enumerate(P_): x = 210 + i * 210; burb(g, x - 84, 78, 176, t, c); cara(g, x, 134, 25, c)
    for x, (a, t, c) in zip((66, 774), O): cara(g, x, 150, 20, c)
    g.tabla(6, 206, 828, 52, AMC, 9, 3)
    for i, (a, _, c) in enumerate(P_): g.t(210 + i * 210, 239, a, "heading-xs", a="middle")
    for x, (a, t, c) in zip((6, 834), O): e = "start" if x < 99 else "end"; g.t(x, 296, a, "heading-xs", a=e); g.t(x, 317, t, w=370, a=e)
    g.guarda("el-trio", "El trío y su mesa")
    g = L(350)
    for i, (a, t, c) in enumerate(P_): y = i * 104; cara(g, 46, y + 26, 21, c); g.t(46, y + 81, a, "fuerte", a="middle"); g.tabla(98, y + 8, 248, 56, B, 5, 2.5); g.d(f"M99 {y + 28}L82 {y + 38}L99 {y + 46}Z", B, stroke=T, stroke_width=2.5, stroke_linejoin="round"); g.d(f"M97 {y + 30}h6v14h-6Z", B); ls = partir(t, 226, "fuerte"); g.t(222, y + 41 - (len(ls) - 1) * 9, "\n".join(ls), "fuerte", a="middle")
    g.tabla(6, 306, 340, 34, AMC, 7, 3); g.t(176, 328, "En la misma mesa", "fuerte", a="middle")
    for i, (a, t, c) in enumerate(O): y = 366 + i * 92; cara(g, 40, y + 12, 16, c); g.t(80, y + 14, a, "heading-xs"); g.t(80, y + 35, t, w=264)
    g.guarda("el-trio-vertical", "El trío\ny su mesa")

# ------------------------------------------------------------ G21 · ¿Es urgencia?
def g21():
    C = ["El sistema falla en algo crítico para cuentas activas", "Hay riesgo de dinero para los usuarios", "Hay riesgo legal o de seguridad de datos", "Lleva caído más de 10 minutos"]
    P_ = [("EM evalúa", "si cumple un criterio"), ("PM autoriza", "o Liderazgo, si no está"), ("EM ejecuta", "y deja un registro"), ("Post Mortem", "de 30 minutos")]
    def lista(g, x, y, w, h):
        g.tabla(x, y, w, h, B, 6, 2.6); g.t(x + 18, y + 32, "¿Cumple al menos uno?", "heading-xs"); yy = y + 60
        for c in C: g.d(f"M{x + 18} {yy - 12}h14v14h-14Z", AMC, stroke=T, stroke_width=2.2); yy = g.t(x + 44, yy, c, w=w - 60) + 26
    g = L(840); lista(g, 6, 0, 316, 230); g.linea([(332, 70), (396, 70)]); g.t(360, 60, "sí", "fuerte", a="middle"); g.linea([(332, 196), (396, 196)]); g.t(360, 186, "no", "fuerte", "r", "middle")
    for i, (a, b) in enumerate(P_): x = 406 + i % 2 * 222; y = i // 2 * 72; g.nodo(x, y, 206, 56, "o" if i < 3 else "q", f"{i + 1}. {a}", b)
    caja(g, 406, 152, 428, 78, AZC, None, ("Quien tiene el voto decide si entra", "fuerte"), "Aunque un cliente presione, o alguien lo quiera para una fecha."); g.guarda("es-urgencia", "¿Es urgencia?", "sirena")
    g = L(350); lista(g, 6, 0, 340, 212); g.linea([(100, 222), (100, 250)]); g.t(112, 242, "sí", "fuerte"); g.linea([(272, 222), (272, 250)]); g.t(284, 242, "no", "fuerte", "r")
    for i, (a, b) in enumerate(P_): y = 256 + i * 74; g.nodo(6, y, 190, 56, "o" if i < 3 else "q", f"{i + 1}. {a}", b); (g.linea([(101, y + 63), (101, y + 71)]) if i < 3 else None)
    caja(g, 212, 256, 134, 278, AZC, None, ("Quien tiene el voto decide si entra", "fuerte"), "Aunque un cliente presione, o alguien lo quiera para una fecha."); g.guarda("es-urgencia-vertical", "¿Es urgencia?", "sirena")

# ------------------------------------------------------------ G22 · Lo que se cierra en la semana de cierre
def g22():
    N = [("Auditen la muestra", "Cada quien revisa los temas donde vota.", AZC), ("Vuélvanlo regla", "Lo que corrigieron dos veces, donde el agente lo lea.", AMC), ("Decidan qué se queda", "Sigue, se ajusta o se retira.", ROC), ("Vacíen los votos", "Si uno esperó todo el Sprint, ¿todavía hace falta?", B)]
    def nota(g, x, y, w, h, i, giro):
        a, b, c = N[i]; g.o.append(f'<g transform="rotate({giro} {x + w / 2:g} {y})">'); g.tabla(x, y, w, h, c, 0, 2.4); caja(g, x, y, w, h, None, a, b, dy=14, m=9); num(g, x + w / 2, y + 40, i + 1, (AZ, AM, RO, AZ)[i], 25); g.bola(x + w / 2, y + 4, 6.5, RO if i % 2 else AM, 2.6); g.o.append("</g>")
    g = L(840); g.tabla(4, 0, 832, 226, "#292315", 7, 4)
    for i in range(4): nota(g, 26 + i * 201, 24, 184, 172, i, (-1.6, 1.2, -.9, 1.7)[i])
    g.linea([(420, 240), (420, 260)]); caja(g, 170, 266, 500, 62, AM, None, ("Cierre de ciclo", "fuerte"), "Lo planeado, junto a lo que pasó"); g.guarda("cierre-del-cooldown", "La semana de cierre")
    g = L(350); g.tabla(4, 0, 342, 412, "#292315", 6, 4)
    for i in range(4): nota(g, 18 + i % 2 * 162, 20 + i // 2 * 196, 150, 172, i, (-1.4, 1.2, -.9, 1.5)[i])
    g.linea([(176, 424), (176, 442)]); caja(g, 26, 448, 300, 60, AM, None, ("Cierre de ciclo", "fuerte"), "Lo planeado, junto a lo que pasó"); g.guarda("cierre-del-cooldown-vertical", "La semana\nde cierre")

# ------------------------------------------------------------ G23 · El sistema de diseño agéntico
def g23():
    K = [("Valores", "¿Qué valor va aquí?", AZ), ("Intención", "¿Este es el correcto?", AZC), ("Mapa", "¿Qué más se mueve si cambio esto?", AMC), ("Instrucciones", "¿Por dónde empiezo y qué reviso?", AM)]
    A = [("Auditar", "Contesta qué hay y cómo se usa.", AZC), ("Reportar", "Encuentra deuda y dice qué se desvía.", AMC), ("Componer", "Corrige la desviación. Todavía es futuro.", "punteada")]
    g = L(840); g.t(6, 16, "Lo que la IA lee: cada capa se apoya en la de arriba", "fuerte"); g.t(374, 16, "Lo que la IA hace: cada paso pide el anterior", "fuerte")
    for i, (a, b, c) in enumerate(K): (g.tabla(6, 32 + i * 72, 306, 58, c, 5, 2.5), g.t(24, 57 + i * 72, a, "heading-xs"), g.t(24, 77 + i * 72, b))
    for i, (a, b, c) in enumerate(A): h = 100 + i * 60; caja(g, 374 + i * 152, 308 - h, 146, h, c, a, b, arriba=True, m=8)
    g.trazo("M366 318H830", 5); g.linea([(324, 176), (354, 176)]); g.guarda("sistema-agentico", "Lo que lee y lo que hace", px=40)
    g = L(350); g.t(176, 16, "Lo que la IA lee", "heading-xs", a="middle"); g.t(176, 37, "cada capa se apoya en la de arriba", a="middle")
    for i, (a, b, c) in enumerate(K): caja(g, 6, 52 + i * 74, 340, 62, c, a, b)
    g.t(176, 380, "Lo que la IA hace", "heading-xs", a="middle"); g.t(176, 401, "cada paso pide el anterior", a="middle")
    for i, (a, b, c) in enumerate(A): caja(g, 6 + i * 24, 416 + i * 84, 340 - i * 24, 70, c, a, b, a="start")
    g.guarda("sistema-agentico-vertical", "Lo que lee y\nlo que hace")

# ------------------------------------------------------------ G24 · Los cuatro pilares
def g24():
    N = [("Sacar el trabajo", "Empuje y la parte de ejecución", AZC), ("Crear buenas relaciones", "Colaboración y parte de Autoconocimiento", AMC), ("Mejorar al equipo", "parte de Colaboración y de IA y Sistemas", ROC), ("Habilidades técnicas, empatía y visión", "Producto, Oficio, Investigación e IA", AZC)]
    g = L(840); g.forma("M4 84L420 4L836 84Z", AM, 6); g.t(420, 58, "Una evaluación completa", "heading-xs", a="middle"); g.tabla(4, 86, 832, 28, AMC, 0, 3); w = 176
    for i, (a, b, c) in enumerate(N):
        x = 26 + i * 204; g.tabla(x - 8, 114, w + 16, 18, B, 0, 2.6); g.tabla(x, 132, w, 204, c, 0, 2.6); g.tabla(x - 8, 336, w + 16, 18, B, 0, 2.6); g.talla(x + w / 2, 176, "25%", 27, B, 4); caja(g, x, 184, w, 150, None, None, (a, "fuerte"), b, m=10)
    g.tabla(4, 354, 832, 24, AM, 7, 3); g.guarda("cuatro-pilares", "Cuatro pilares")
    g = L(350); g.forma("M6 62L176 4L346 62Z", AM, 5); g.t(176, 52, "La evaluación", "fuerte", a="middle")
    for i, (a, b, c) in enumerate(N): y = 66 + i * 100; g.tabla(6, y, 340, 92, c, 5, 2.6); g.talla(54, y + 56, "25%", 23, B, 3); caja(g, 98, y, 246, 92, None, None, (a, "fuerte"), b, a="start", m=6)
    g.guarda("cuatro-pilares-vertical", "Cuatro\npilares")

# ------------------------------------------------------------ G25 · Se evalúa la decisión
def g25():
    C = [("Buena decisión, buen resultado", "Cuenta a su favor: decidió bien.", AZ), ("Buena decisión, mal resultado", "No cuenta en su contra: algo cambió fuera de su control.", AZC), ("Mala decisión, buen resultado", "Fue suerte. No cuenta a su favor.", ROC), ("Mala decisión, mal resultado", "Cuenta cómo decidió: ahí hay qué mejorar.", RO)]
    def tabla(g, x, y, w, h, s, px):
        for i, (a, b, c) in enumerate(C): caja(g, x + i % 2 * (w + s), y + i // 2 * (h + s), w, h, c, None, (b, "fuerte"), dy=20, m=10); X, Y = x + i % 2 * (w + s) + w / 2, y + i // 2 * (h + s) + 34; (g.palomita if i < 2 else g.tache)(X - 22, Y, 1.25); (g.palomita if i % 2 == 0 else g.tache)(X + 22, Y, 1.25)
        for i, t in enumerate(("Salió bien", "Salió mal")): g.letra(x + i * (w + s) + w / 2, y - 14, t, px)
        for i, t in enumerate(("Decidió bien", "Decidió mal")): g.o.append(f'<g transform="translate({x - 16} {y + i * (h + s) + h / 2}) rotate(-90)">'); g.letra(0, 0, t, px); g.o.append("</g>")
    g = L(840); tabla(g, 100, 34, 340, 116, 20, 17); g.t(450, 318, "Lo que se evalúa es la fila. La columna, no.", "fuerte", "r", "middle"); g.guarda("decision-y-resultado", "Se evalúa la decisión", px=42)
    g = L(350); tabla(g, 34, 30, 148, 146, 14, 14); g.t(188, 366, "Lo que se evalúa es la fila. La columna, no.", "fuerte", "r", "middle"); g.guarda("decision-y-resultado-vertical", "Se evalúa\nla decisión")

# ------------------------------------------------------------ G26 · El primer trimestre
def g26():
    N = [("Arranque", "Ciclo 1", "Se presenta el manual, se mide la línea base y arrancan los rituales.", "Primera Revisión de Deuda de Diseño y primera auditoría.", AZC), ("Ritmo", "Ciclo 2", "Primer Sprint completo dentro del modelo.", "Lo que no funciona se cambia o se quita.", AMC), ("Calibración", "Ciclo 3", "El trabajo sigue igual.", "Evaluación formal, métricas de la función y el siguiente PDP.", ROC)]
    AN = "Antes: todos leen el manual, y en 90 minutos se validan principios, niveles, rúbricas y presupuesto."
    g = L(840); caja(g, 6, 0, 828, 44, B, None, (AN, "fuerte")); w = 262
    for i, (a, n, s1, c1, c) in enumerate(N):
        x = 6 + i * 283; (g.linea([(x + w / 2, 54), (x + w / 2, 71)]) if not i else g.linea([(x - 17, 190), (x - 6, 190)])); g.tabla(x, 78, w, 242, c, 6, 2.6); num(g, x + 32, 118, i + 1, (AZ, AM, RO)[i], 31); g.t(x + 56, 102, n, "etiqueta", "g-m"); g.t(x + 56, 124, a, "heading-xs")
        caja(g, x + 10, 136, w - 20, 94, B, None, ("Sprint", "fuerte"), s1, hondo=0, m=8); caja(g, x + 10, 236, w - 20, 74, B, None, ("Semana de cierre", "fuerte"), c1, hondo=0, m=8)
    g.guarda("primer-trimestre", "El primer trimestre")
    g = L(350); caja(g, 6, 0, 340, 84, B, None, (AN, "fuerte")); y = 108
    for i, (a, n, s1, c1, c) in enumerate(N):
        g.linea([(176, y - 16), (176, y - 5)]); g.tabla(6, y, 340, 226, c, 6, 2.6); num(g, 34, y + 42, i + 1, (AZ, AM, RO)[i], 31); g.t(60, y + 24, n, "etiqueta", "g-m"); g.t(60, y + 46, a, "heading-xs"); caja(g, 16, y + 60, 320, 74, B, None, ("Sprint", "fuerte"), s1, hondo=0, m=8); caja(g, 16, y + 142, 320, 74, B, None, ("Semana de cierre", "fuerte"), c1, hondo=0, m=8); y += 252
    g.guarda("primer-trimestre-vertical", "El primer\ntrimestre")

# ------------------------------------------------------------ La mesa en corto: qué es y cuándo pasa
def mesa():
    H = [("Quién está", "personas y agentes", AZC), ("Quién decide cada tema", "una sola persona, con nombre", AMC), ("Qué hace un agente solo", "sin preguntarle a nadie", ROC)]
    M_ = [("Antes de empezar", "El equipo llena la hoja."), ("Todos los días", "El agente la lee y sabe qué puede hacer solo."), ("Si hay que decidir", "El agente se detiene y le toca a quien dice la hoja."), ("Al cerrar el ciclo", "Se corrige con lo que se aprendió.")]
    def hoja(g, x, y, w, a):
        g.tabla(x, y, w, 58 + 3 * a, B, 7, 3); g.t(x + w / 2, y + 34, "La hoja", "heading-xs", a="middle"); g.trazo(f"M{x + 16} {y + 46}H{x + w - 16}", 3)
        for i, (t, d, c) in enumerate(H): Y = y + 56 + i * a; g.tabla(x + 16, Y, w - 32, a - 12, c, 3, 2.2); caja(g, x + 16, Y, w - 32, a - 12, None, None, (t, "fuerte"), d)
    g = L(840); hoja(g, 6, 0, 300, 72); g.linea([(318, 137), (356, 137)])
    for i, (t, d) in enumerate(M_): y = i * 70; num(g, 386, y + 40, i + 1, (AZ, AM, RO, AZ)[i], 32); caja(g, 416, y, 418, 58, (AZC, B, AMC, B)[i], None, (t, "fuerte"), d, a="start", hondo=4)
    g.guarda("la-mesa", "¿Qué es la mesa?")
    g = L(350); hoja(g, 6, 0, 340, 68); g.linea([(176, 274), (176, 292)])
    for i, (t, d) in enumerate(M_): y = 300 + i * 86; num(g, 26, y + 48, i + 1, (AZ, AM, RO, AZ)[i], 30); caja(g, 56, y, 290, 74, (AZC, B, AMC, B)[i], None, (t, "fuerte"), d, a="start", hondo=4)
    g.guarda("la-mesa-vertical", "¿Qué es\nla mesa?")

# ------------------------------------------------------------ Las partes del sistema: tres rellenos y su tortilla
def partes():
    N = [("Cabeza", "Motor de Evidencia", "Cómo se decide qué vale la pena construir", AZ), ("Tripa", "Marco de Desarrollo", "Cómo se construye en equipo, de la idea al resultado", AM), ("Corazón", "Manuales de Oficio", "Cómo trabaja y crece cada disciplina", RO)]
    BASE = ["Personas y agentes", "La mesa", "Sistema de diseño"]
    def tortilla(g, x, y, w, h, comba, manchas):
        """Vista de lado: la orilla de arriba se hunde donde carga."""
        d = f"M{x} {y}Q{x + w / 2} {y + 2 * comba} {x + w} {y}C{x + w * .955:g} {y + h * .78:g} {x + w * .74:g} {y + h} {x + w / 2} {y + h}C{x + w * .26:g} {y + h} {x + w * .045:g} {y + h * .78:g} {x} {y}Z"
        g.forma(d, COLOR["masa"][0]); g.baja(y + h + 9)
        for a, b, r, t in manchas: g.o.append(f'<ellipse cx="{a}" cy="{b}" rx="{r}" ry="{r * .55:g}" transform="rotate({t} {a} {b})" fill="{COLOR["masa"][1]}"/>')
    g = L(840)
    for i, (a, b, t, c) in enumerate(N):
        x = 46 + i * 256; g.tabla(x, 0, 236, 236, c, 7, 2.6); g.talla(x + 118, 44, a, 30, B, 4); lb = partir(b, 206, "heading-xs"); g.t(x + 118, 78, "\n".join(lb), "heading-xs", a="middle"); g.t(x + 118, 78 + len(lb) * 23, t, a="middle", w=204)
    tortilla(g, 10, 186, 820, 196, 26, [(92, 238, 15, 20), (150, 282, 11, -12), (742, 236, 14, -24), (694, 286, 12, 16), (268, 352, 13, 6), (584, 354, 11, -8), (232, 252, 8, 0), (606, 250, 8, 10)])
    g.letra(420, 268, "Base compartida", 27); an = [ancho(q, "fuerte") + 34 for q in BASE]; x = 420 - (sum(an) + 28) / 2
    for q, w in zip(BASE, an): caja(g, x, 288, w, 38, B, None, (q, "fuerte"), hondo=4, m=8); x += w + 14
    g.t(420, 354, "la tortilla: lo que usan las tres", a="middle"); g.guarda("partes-del-sistema", "Las partes del sistema", px=42)
    g = L(350)
    for i, (a, b, t, c) in enumerate(N): y = i * 122; g.tabla(12, y, 326, 134, c, 5, 2.5); g.talla(175, y + 36, a, 25, B, 3); g.letra(175, y + 62, b, 17); g.t(175, y + 83, t, a="middle", w=290)
    tortilla(g, 4, 352, 342, 214, 14, [(38, 402, 9, 20), (308, 400, 9, -24), (76, 500, 9, 10), (276, 504, 8, -12)])
    g.letra(175, 404, "Base compartida", 21)
    for q, x, y, w in ((BASE[0], 62, 416, 226), (BASE[1], 62, 456, 82), (BASE[2], 150, 456, 138)): caja(g, x, y, w, 32, B, None, (q, "fuerte"), hondo=3, m=4)
    g.t(175, 518, "la tortilla: lo que\nusan las tres", a="middle"); g.guarda("partes-del-sistema-vertical", "Las partes\ndel sistema")

# ------------------------------------------------------------ Sistema de diseño: los tres casos, la regla y el ciclo
def tres_rutas():
    R = [("No tienes", ["Escribe diez decisiones", "Escoge una librería", "Haz seis componentes completos"], AZC, AZ), ("Se quedó corto", ["Cuenta lo que hay", "Decide qué se queda", "Cambia cada pantalla al tocarla"], AMC, AM), ("Ya es robusto", ["Mide cómo le va a un agente", "Escribe para qué es cada cosa", "Prende la revisión"], ROC, RO)]
    META = ("Un sistema que leen personas y agentes", "Dice qué va, dice por qué y avisa cuando algo se desvía.")
    g = L(840); w = 262
    for i, (a, ps, c, f) in enumerate(R):
        x = 6 + i * 283; g.tabla(x, 0, w, 58, f, 6, 2.6); g.letra(x + w / 2, 37, a, 21); g.linea([(x + w / 2, 68), (x + w / 2, 84)])
        for k, t in enumerate(ps): y = 92 + k * 72; caja(g, x, y, w, 56, c, None, (t, "fuerte"), a="start", m=46, hondo=5); num(g, x + 25, y + 38, k + 1, f, 27); (g.linea([(x + w / 2, y + 64), (x + w / 2, y + 71)], punta=False) if k < 2 else g.linea([(x + w / 2, y + 66), (x + w / 2, y + 86)]))
    caja(g, 6, 330, 828, 70, B, META[0], META[1], hondo=7); g.guarda("tres-rutas", "¿En qué caso estás?", px=42)
    g = L(350); y = 0
    for i, (a, ps, c, f) in enumerate(R):
        g.tabla(6, y, 340, 176, c, 5, 2.5); g.tabla(6, y, 340, 44, f, 0, 2.5); g.letra(176, y + 30, a, 20)
        for k, t in enumerate(ps): num(g, 34, y + 79 + k * 40, k + 1, f, 25); g.t(62, y + 75 + k * 40, t, "fuerte")
        y += 194
    g.linea([(176, y - 10), (176, y + 6)]); caja(g, 6, y + 12, 340, 108, B, *META, hondo=6); g.guarda("tres-rutas-vertical", "¿En qué\ncaso estás?")

def regla():
    F = [("Cuándo", "Una pantalla con más de una acción.", AZ), ("Qué se hace", "Solo una lleva el color principal. Las demás van en secundario.", AM), ("Por qué", "El administrador cobra con prisa y tiene que encontrarla sin leer.", RO), ("Excepción", "El cobro del día la repite al final, porque la lista es larga. La aprobó Memo.", B)]
    def hoja(g, x, w, tit):
        alto = [23 + len(partir(b, w - 66)) * 18 + 26 for _, b, _ in F]; H = 52 + sum(alto) + 8; g.tabla(x, 0, w, H, B, 7, 3); g.t(x + 20, 34, tit, "heading-xs"); g.trazo(f"M{x + 18} 48H{x + w - 18}", 3); y = 52
        for (a, b, c), h in zip(F, alto):
            g.tabla(x + 18, y + 14, 18, h - 22, c, 0, 2.2); g.t(x + 50, y + 30, a, "heading-xs"); g.t(x + 50, y + 52, b, w=w - 66); y += h
            if a != "Excepción": g.raya(x + 18, y + 2, x + w - 18, y + 2)
        return H
    def pantalla(g, x, y, bien):
        """Una pantalla chica con tres botones: en la buena, uno solo lleva el color principal."""
        g.tabla(x, y, 112, 146, B, 5, 2.6); g.renglones(x + 14, y + 20, 62, 2, 13, T, 3)
        for k in range(3): g.tabla(x + 14, y + 54 + k * 29, 84, 20, (AM if k == 0 else B) if bien else AM, 0, 2.2)
        (g.palomita if bien else g.tache)(x + 108, y + (8 if bien else 14), 1.5)
    g = L(840); h = hoja(g, 30, 500, "La acción principal"); g.t(700, 22, "Correcto", "heading-xs", a="middle"); pantalla(g, 644, 38, True); g.t(700, 222, "Incorrecto", "heading-xs", a="middle"); pantalla(g, 644, 238, False); g.guarda("regla-completa", "Una regla completa")
    g = L(350); h = hoja(g, 6, 340, "La acción principal") + 40
    for x, t, b in ((36, "Correcto", True), (206, "Incorrecto", False)): g.t(x + 56, h, t, "heading-xs", a="middle"); pantalla(g, x, h + 18, b)
    g.guarda("regla-completa-vertical", "Una regla\ncompleta")

def ciclo_ds():
    N = [("Revisar", "Compara el cambio contra las reglas", "Script y agente", AZC), ("Reportar", "Dice qué, dónde y qué tan grave", "Agente", AZC), ("Proponer", "Trae el arreglo exacto y su porqué", "Agente", AZC), ("Aprobar", "Acepta el arreglo o la excepción", "Una persona", AM), ("Corregir", "Lo aplica", "Agente o quien programa", AMC)]
    g = L(840); w = 150
    for i, (a, b, q, c) in enumerate(N):
        x = 4 + i * 171; (cara(g, x + w / 2, -26, 19, RO) if a == "Aprobar" else None); g.tabla(x, 26, w, 178, c, 6, 2.6); g.letra(x + w / 2, 72, a, 18); g.t(x + w / 2, 98, b, a="middle", w=w - 22); g.raya(x + 14, 156, x + w - 14, 156); g.t(x + w / 2, 178, "\n".join(partir(q, w - 20, "fuerte")), "fuerte", a="middle")
        if i < 4: g.linea([(x + w + 3, 115), (x + 165, 115)])
    x0, x4 = 4 + w / 2, 4 + 4 * 171 + w / 2
    g.linea([(x4, 216), (x4, 246), (x0, 246), (x0, 218)], dash=True); g.sobre(420, 246, "y se vuelve a revisar"); g.o.insert(0, '<g transform="translate(0 40)">'); g.o.append("</g>"); g.baja(298); g.guarda("ciclo-del-sistema", "Revisar y corregir")
    g = L(350)
    for i, (a, b, q, c) in enumerate(N):
        y = i * 112; g.tabla(42, y, 304, 88, c, 5, 2.5); g.t(60, y + 30, a, "heading-xs"); g.t(60, y + 52, b); g.t(60, y + 74, q, "fuerte"); (cara(g, 316, y + 34, 15, B) if a == "Aprobar" else None)
        if i < 4: g.linea([(194, y + 95), (194, y + 106)])
    g.linea([(34, 492), (16, 492), (16, 44), (34, 44)], dash=True); g.o.append('<g transform="translate(7 268) rotate(-90)">'); g.t(0, 0, "y se vuelve a revisar", "fuerte", "r", "middle"); g.o.append("</g>"); g.guarda("ciclo-del-sistema-vertical", "Revisar\ny corregir")

# ------------------------------------------------------------ La vida de una decisión: lo que no cambia
def vida():
    N = [("Prepárala", "El contexto y la evidencia, con qué tan confiable es.", "carpeta", AZC), ("Ponle meta", "Qué la daría por buena y qué te haría parar.", "diana", B), ("Vótala", "Una persona, con su nombre y tres renglones.", "comanda", AM),
         ("Recuérdala", "Qué se decidió, por qué y qué se descartó.", "libreta", B), ("Compruébala", "Lo que pasó, junto a lo que esperabas.", "balanza", ROC)]
    vuelta, ritmo = "lo que pasó prepara la siguiente", "Cada equipo escoge el ritmo, los nombres y las herramientas."
    g = L(840); w, h = 154, 164
    for i, (a, b, d, c) in enumerate(N):
        x = 4 + i * 169.5; g.tabla(x, 0, w, h, c, 6, 2.6); dib(g, d, x + w / 2, 12, 44); g.letra(x + w / 2, 86, a, 17); g.t(x + w / 2, 109, b, a="middle", w=w - 16)
        if i < 4: g.linea([(x + w + 2, h / 2), (x + 165, h / 2)])
    x0, x4 = 4 + w / 2, 4 + 4 * 169.5 + w / 2
    g.linea([(x4, h + 12), (x4, h + 40), (x0, h + 40), (x0, h + 14)], dash=True); g.sobre(420, h + 40, vuelta); g.t(420, h + 82, ritmo, "fuerte", a="middle"); g.guarda("vida-de-una-decision", "Cómo vive una decisión", px=42)
    g = L(350)
    for i, (a, b, d, c) in enumerate(N):
        y = i * 104; g.tabla(42, y, 304, 82, c, 5, 2.5); dib(g, d, 84, y + 20, 40); g.t(122, y + 30, a, "heading-xs"); g.t(122, y + 52, b, w=214)
        if i < 4: g.linea([(194, y + 88), (194, y + 99)])
    g.linea([(34, 457), (16, 457), (16, 41), (34, 41)], dash=True); g.o.append('<g transform="translate(7 249) rotate(-90)">'); g.t(0, 0, vuelta, "fuerte", "r", "middle"); g.o.append("</g>")
    g.t(194, 526, "\n".join(partir(ritmo, 300, "fuerte")), "fuerte", a="middle"); g.guarda("vida-de-una-decision-vertical", "Cómo vive\nuna decisión")

# ------------------------------------------------------------ Los cuatro tipos de iniciativa y la pregunta que contesta cada uno
def iniciativas():
    N = [("Producto", "¿Qué problema de quién resolvemos, y qué resultado se mueve?", "ventana", AM), ("Infraestructura", "¿Qué nos va a costar menos hacer?", "herramientas", AZC),
         ("Deuda y mantenimiento", "¿Qué deja de fallar o de costar?", "llave", ROC), ("Apoyo a otras áreas", "¿A quién le sirve y para qué?", "burbuja", B)]
    pie = "Todo lo que hace el equipo pertenece a una."
    g = L(840); w, h, s = 199, 204, 13.3
    for i, (a, b, d, c) in enumerate(N):
        x = 4 + i * (w + s); g.tabla(x, 0, w, h, c, 6, 2.6); dib(g, d, x + w / 2, 14, 58); ls = partir(a, w - 20, "heading-xs"); y = 104 if len(ls) > 1 else 115
        for l in ls: g.letra(x + w / 2, y, l, 16.6); y += 21
        g.t(x + w / 2, 152, b, a="middle", w=w - 24)
    g.t(420, h + 38, pie, "fuerte", a="middle"); g.guarda("tipos-de-iniciativa", "¿De qué tipo es?", px=42)
    g = L(350); y = 0
    for a, b, d, c in N:
        ls = partir(a, 236, "heading-xs"); m = len(partir(b, 236)); h = 30 + len(ls) * 22 + m * 18; k = max(h, 84); g.tabla(4, y, 342, k, c, 5, 2.5); dib(g, d, 50, y + k / 2 - 26, 52)
        yy = y + (k - h) / 2 + 30; g.t(98, yy, "\n".join(ls), "heading-xs"); g.t(98, yy + len(ls) * 22 - 1, b, w=236); y += k + 14
    g.t(175, y + 20, pie, "fuerte", a="middle"); g.guarda("tipos-de-iniciativa-vertical", "¿De qué\ntipo es?")

# ------------------------------------------------------------ El cierre de la portada: las tres piezas y la comanda que da la vuelta.
# Va sin marco ni versión vertical. Las piezas (pz) y las flechas (fl) entran con rotulo.css; la comanda (viaja) la mueve el scroll, con app.js
def cierre():
    g = L(640)
    def grupo(cls, i, f): g.o.append(f'<g class="{cls}" style="--i:{i}">'); f(); g.o.append("</g>")
    def marco():
        g.tabla(170, 8, 300, 206, AMC, r=12)
        with g.p.en(320, 64, .7): g.p.taco()
        g.t(320, 134, "Cabeza, Tripa\ny Corazón", "heading-xs", a="middle"); g.t(320, 184, "Cómo se decide y quién decide", "fuerte", a="middle")
    def fiel():
        g.tabla(362, 384, 270, 206, AZC, r=12)
        with g.p.en(499, 441): g.p.libreta(106, 80, renglones=3, lomo="azul")
        g.palomita(548, 470, 1.5); g.t(497, 516, "Fiel", "heading-xs", a="middle"); g.t(497, 542, "Recuerda qué se decidió,\nquién y por qué", "fuerte", a="middle")
    def espejo():
        g.tabla(8, 384, 270, 206, ROC, r=12); g.p.hoja(62, 78, "azul-c", 3, 13, 1, 96, 441); g.trazo("M143 400V484", None, T, stroke_dasharray="0.1 7"); g.p.hoja(62, 78, "papel", 3, 13, 1, 190, 441); g.p.lente(166, 476, 214, 448, 0, 3, RO)
        g.t(143, 516, "Ephemeris", "heading-xs", a="middle"); g.t(143, 542, "Enseña qué pasó, junto\na lo que se planeó", "fuerte", a="middle")
    def f1(): g.linea([(484, 110), (556, 110), (556, 368)]); g.t(532, 268, "lo que se\ndecidió", "fuerte", a="end")
    def f2(): g.linea([(352, 487), (290, 487)]); g.t(320, 512, "el plan", "fuerte", a="middle")
    def f3(): g.linea([(84, 370), (84, 110), (156, 110)]); g.t(108, 268, "lo que se\naprendió", "fuerte")
    for i, (c, f) in enumerate((("pz", marco), ("fl", f1), ("pz", fiel), ("fl", f2), ("pz", espejo), ("fl", f3))): grupo(c, i, f)
    # la comanda que viaja: sale del sistema, pasa por Fiel y por Ephemeris, y regresa
    g.o.append('<g class="viaja" style="offset-path:path(\'M470 110H556V384L470 487H362L278 487H170L84 384V110H170\');offset-rotate:0deg">'); g.p.pieza("M-18 -23H18V21L12 16L6 21L0 16L-6 21L-12 16L-18 21Z", "papel", luz=0, sombra=0); g.renglones(-10, -12, 20, 3, 8.5, RO, 2.8); g.o.append("</g>")
    with open(os.path.join(RAIZ, SALE["carpeta"], "cierra-la-pinza.svg"), "w", encoding="utf8") as f: f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-8 0 656 606">\n' + "\n".join(g.o) + "\n</svg>\n")

TODOS = (g1, g2, g3, g4, g5, g6, g7, g8, g9, g10, g11, g12, g13, g14, g15, g16, g17, g18, g19, g20, g21, g22, g23, g24, g25, g26, mesa, partes, tres_rutas, regla, ciclo_ds, cierre, vida, iniciativas)
