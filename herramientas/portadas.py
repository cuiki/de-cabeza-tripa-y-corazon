"""Dibuja las portadas de las guías y de la especialidad, en assets/portadas/ (SVG), con el trazo de trazo.py.

Uso:  python3 herramientas/portadas.py

Cada portada enseña de qué trata su recurso: un árbol, una cadena, un camino con pasos. Se dibuja
sin fondo, porque el color de la pared lo pone la tarjeta. El nombre del archivo es la última
parte del id de la página: guias/rice va en rice.svg. Las de las tarjetas que se abren en ventana
(métodos, técnicas, dimensiones) se nombran en el Markdown, como imagen.
No llevan texto en español: así sirven en los dos idiomas. Las letras van convertidas en trazo.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from piezas import Piezas, COLOR, T, caja, curva, n1, ovalo

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets"); W, H = 320, 280; PORTADAS = {}
def portada(nombre):
    def hace(f): PORTADAS[nombre] = f; return f
    return hace

class Portada(Piezas):
    g = 4.6
    def pon(s, x, y, que, k=1, giro=0, *a, **kw):
        """Acomoda una pieza: pon(80, 90, "lupa", 1.2)."""
        with s.en(x, y, k, giro): getattr(s, que)(*a, **kw)
    def tabla(s, x, y, w, h, c, r=7):
        s.pieza(caja(x, y, w, h, r), c, luz=0, sombra={"largo": .32, "g": s.g * 1.3})
        if min(w, h) > 26 and c not in ("papel", "crema"): s.esquina(x, y, w, h, COLOR[c][2])
    def piso(s, a, b, y): s.linea(f"M{a} {y}H{b}", punta="round")
    def svg(s): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">\n' + "\n".join(s.o) + "\n</svg>\n"

# ---------------------------------------------------------------- Guías
@portada("auditar-a-un-agente")
def _(g):                                                        # nueve trabajos, y una lupa sobre el que tocó revisar
    for i in range(9):
        x, y = 62 + i % 3 * 82, 50 + i // 3 * 88
        if i != 4: g.hoja(60, 70, "azul-c" if i in (2, 6) else "papel", 2, 12, 1, x, y)
    for x, y in ((250, 34), (86, 208)): g.pon(x, y, "palomita", .5)
    g.pon(163, 158, "lupa", 1.62, 0, "papel"); g.pon(143, 139, "tache", .62)
@portada("explicar-una-decision")
def _(g):                                                        # una hoja sobre la mesa, con sus opciones, y lo que contesta quien la firma
    g.tabla(34, 214, 252, 26, "ambar"); g.linea("M62 240V268M258 240V268", punta="round")
    g.hoja(116, 142, "papel", 0, 18, 1, 112, 140)
    for y, c in ((112, "azul"), (146, "ambar"), (180, "rosa")): g.pieza(caja(68, y - 11, 22, 22, 4), c, luz=0, sombra=0, g=g.g * .8); g.linea(f"M102 {y}H150", g.g * .9, punta="round")
    g.pon(79, 146, "palomita", .34); g.burbuja(104, 76, "ambar-c", -1, 18, 232, 92); g.letrota("?", 46, 232, 109, COLOR["rosa"][0])
@portada("ost-paso-a-paso")
def _(g):
    g.linea("M160 60V108M64 116V100Q64 92 72 92H248Q256 92 256 100V116M64 150V196M34 200V184Q34 176 42 176H86Q94 176 94 184V200M160 150V200M256 150V176M226 200V184Q226 176 234 176H278Q286 176 286 184V200"); g.tabla(104, 24, 112, 46, "rosa", 9)
    for x in (64, 160, 256): g.tabla(x - 36, 108, 72, 42, "rosa-c", 8)
    for x, c in ((34, "azul"), (94, "ambar"), (160, "azul"), (226, "ambar"), (286, "azul")): g.tabla(x - 23, 198, 46, 46, c, 8)
@portada("rice")
def _(g):
    for i, (l, h, c) in enumerate(zip("RICE", (150, 98, 184, 66), ("azul", "ambar", "rosa", "yema"))): g.pon(58 + i * 68, 240, "barra", 1, 0, 52, h, c); g.letrota(l, 36, 58 + i * 68, 230)
    g.piso(20, 300, 240)
@portada("design-review")
def _(g):                                                        # una lámina al frente y la gente que opina
    g.tabla(50, 18, 220, 142, "papel", 8); g.pon(112, 82, "cuadro", 1.02); g.linea("M178 58H246", punta="round"); g.renglones(178, 80, 68, 3, 17)
    for x, q in ((64, "ines"), (160, "memo"), (256, "sol")): g.pon(x, 262, "gente", 1.02, 0, q)
    g.piso(10, 310, 262)
@portada("design-debt-review")
def _(g):                                                        # una torre con bloques flojos y otros ya reparados
    for x, y, w, c, r in ((60, 204, 158, "azul", 0), (76, 162, 138, "ambar", -2), (52, 120, 146, "papel", 3), (88, 78, 118, "rosa", -4), (76, 36, 104, "yema", 5)):
        with g.en(x + w / 2, y + 20, 1, r): g.tabla(-w / 2, -20, w, 41, c, 6)
    g.linea("M108 122L118 134L110 142L124 156M150 36L142 48L152 56L146 68"); g.piso(30, 290, 246)
    with g.en(196, 180, 1, -26): g.pieza(caja(-28, -10, 56, 20, 9), "masa", luz=0, sombra=0); g.linea("M-9 -10V10M9 -10V10", g.g * .8)
    g.pon(248, 178, "herramientas", 1.02)
@portada("design-critique")
def _(g):
    g.pon(160, 146, "cuadro", 1.7); g.burbuja(112, 58, "ambar-c", 1, 18, 74, 46, 2); g.burbuja(112, 58, "azul-c", -1, 18, 248, 222, 2); g.letrota("?", 66, 268, 82, COLOR["rosa"][0]); g.letrota("!", 66, 48, 238, COLOR["azul"][0])
@portada("cadena-release")
def _(g):                                                        # tres eslabones, tres confirmaciones
    for x, c, a in ((72, "azul", 8), (248, "rosa", 8), (160, "ambar", -8)): g.pon(x, 96, "eslabon", 1.16, a, c, 86, 52)
    for x, c, cx, cy in ((72, "azul", 126, 122), (248, "rosa", 194, 72)):        # se encadenan: el de atrás vuelve a pasar por encima en un cruce
        g.o.append(f'<clipPath id="cadena-{c}"><circle cx="{cx}" cy="{cy}" r="25"/></clipPath><g clip-path="url(#cadena-{c})">'); g.pon(x, 96, "eslabon", 1.16, 8, c, 86, 52); g.o.append("</g>")
    for x, l in ((64, "EM"), (160, "D&A"), (256, "PM")): g.tabla(x - 40, 178, 80, 52, "papel", 8); g.letras(l, 25, x, 213); g.pon(x + 36, 176, "palomita", .5)
@portada("sesion-research")
def _(g):                                                        # tres estaciones: antes, durante y cómo se modera
    g.camino("M34 226C86 226 76 160 122 158S162 96 208 96S246 44 292 44", 14)
    for x, y, c in ((48, 224, "azul"), (142, 146, "ambar"), (258, 58, "rosa")): g.bola(x, y, 18, c)
    g.pon(48, 224, "palomita", .34, 0, "papel"); g.burbuja(104, 60, "papel", 1, 18, 82, 60, 2); g.pon(238, 200, "reloj", 1.12)
@portada("matriz-metodo")
def _(g):
    g.tabla(34, 32, 252, 216, "papel", 9); g.mancha("M42 34H278L284 40V82H36V40Z", COLOR["ambar"][0]); g.linea("M34 82H286M34 138H286M34 194H286M112 32V248M170 32V248M228 32V248"); g.linea(caja(34, 32, 252, 216, 9)); g.pieza("M112 138H170V194H112Z", "azul-c", luz=0, sombra=0)
    for y in (110, 166, 221): g.linea(f"M52 {y}H94", punta="round")
    for x, y in ((199, 110), (257, 166), (199, 221), (257, 110), (141, 221)): g.punto(x, y, 6.5, COLOR["papel"][1])
    g.pon(141, 164, "palomita", .66)
@portada("anti-bias")
def _(g):                                                        # una balanza y la lista que la nivela
    g.pon(106, 148, "balanza", 1.36); g.pon(43.5, 146, "corazon", .27); g.tabla(210, 78, 96, 164, "papel", 7)
    for i in range(4):
        y = 98 + i * 36; g.pieza(caja(224, y, 19, 19, 4), "papel", luz=0, sombra=0); g.linea(f"M256 {y + 10}H290", punta="round")
        if i < 3: g.pon(236, y + 5, "palomita", .36)
@portada("analisis-ciegas")
def _(g):                                                        # dos personas codifican sin verse y luego comparan
    for x, L in ((80, ("ambar", "azul", "rosa", "ambar")), (240, ("ambar", "azul", "yema", "ambar"))):
        g.hoja(104, 142, "papel", 0, 0, 0, x, 92)
        for i, c in enumerate(L): g.pieza(caja(x - 40, 34 + i * 31, 21, 20, 5), c, luz=0, sombra=0); g.linea(f"M{x - 6} {44 + i * 31}H{x + 38 - i % 2 * 12}", punta="round")
    g.tabla(149, 12, 22, 170, "barro", 6); g.flecha([(80, 172), (80, 222), (116, 222)]); g.flecha([(240, 172), (240, 222), (204, 222)]); g.bola(160, 222, 36, "yema"); g.linea("M145 213H175M145 231H175", g.g * 1.5, punta="round")
@portada("git-pr-changelog")
def _(g):
    g.camino("M62 200C62 152 150 176 150 132V112C150 74 62 92 62 56", 11, "azul"); g.camino("M62 246V34", 11, "ambar")
    for x, y, c in ((62, 236, "papel"), (62, 192, "papel"), (150, 134, "rosa"), (62, 48, "papel")): g.bola(x, y, 15, c)
    for x, y, w in ((104, 216, 126), (186, 114, 110), (104, 30, 144)): g.tabla(x, y, w, 40, "papel", 7); g.linea(f"M{x + 18} {y + 20}H{x + w - 24}", punta="round")

# ---------------------------------------------------------------- Especialidad
@portada("catalogo-metodos")
def _(g):                                                        # un archivero con sus carpetas asomadas
    for i, c in enumerate(("azul", "rosa", "yema")): g.pon(160, 86 + i * 24, "carpeta", 1, 0, 186, 100, c, .06 + i * .28)
    g.pon(160, 186, "archivero", 1, 0, 246, 132)
@portada("tecnicas-analisis")
def _(g):                                                        # notas sueltas que se juntan en tres platos
    g.pon(90, 84, "plato", 1, 0, 74, "azul"); g.pon(238, 92, "plato", 1, 0, 68, "ambar"); g.pon(158, 206, "plato", 1, 0, 66, "rosa")
    for x, y, c, a in ((70, 62, "azul-c", -8), (110, 70, "azul", 7), (72, 104, "azul", 5), (112, 110, "azul-c", -5), (220, 74, "yema", -6), (258, 84, "ambar", 7), (232, 116, "yema", 4), (138, 190, "rosa-c", -7), (178, 194, "rosa", 6), (156, 228, "rosa-c", -3)): g.nota(37, 35, c, 1, a, x, y)
@portada("workflows-de-diseno")
def _(g):                                                        # un camino con pasos, idas y vueltas
    g.camino("M52 70H132C172 70 172 140 132 140H100C60 140 60 214 100 214H204C262 214 280 176 280 142S250 70 204 70", 13)
    g.pon(48, 68, "hoja", .74, 0, 74, 84, "papel", 2); g.pon(144, 66, "tripa", .72); g.pon(98, 144, "foco", .66, 0, 0); g.pon(158, 214, "agente", 1); g.pon(276, 150, "hoja", .74, 0, 74, 84, "azul-c", 2); g.bola(214, 68, 25, "rosa"); g.pon(214, 69, "palomita", .5, 0, "papel")
@portada("biblioteca-recursos")
def _(g):
    x = 34
    for w, h, c in ((38, 172, "azul"), (30, 138, "yema"), (42, 194, "rosa"), (32, 156, "nopal"), (36, 178, "ambar")): g.pon(x + w / 2, 236, "libro", 1, 0, w, h, c); x += w + 3
    g.pon(252, 233, "libro", 1, 15, 32, 154, "turquesa"); g.piso(16, 306, 238)
@portada("ui-motion-microcopy")
def _(g):                                                        # una curva de movimiento, un botón y una letra
    g.pon(98, 98, "ventana", 1, 0, 158, 138); g.linea("M44 146V66M44 146H156", punta="round"); g.linea("M44 146C70 142 70 68 150 66", g.g * 1.7, COLOR["azul"][0], "round"); g.bola(44, 146, 7, "ambar", luz=0, sombra=0); g.bola(150, 66, 7, "ambar", luz=0, sombra=0)
    g.letrota("Aa", 78, 250, 122, COLOR["rosa"][0], letra="aleo"); g.pon(174, 222, "boton", 1, 0, 172, 58, "ambar"); g.linea("M120 222H200", g.g * 1.3, punta="round"); g.pon(248, 238, "cursor", 1.15)

# ---------------------------------------------------------------- Métodos de investigación
@portada("metodo-entrevista")
def _(g):                                                        # dos personas platican: una pregunta y la otra cuenta más
    g.pon(84, 246, "gente", 1.28, 0, "ines"); g.pon(238, 246, "gente", 1.28, 0, "memo"); g.piso(14, 306, 246); g.burbuja(82, 66, "papel", -1, 18, 62, 48); g.letras("?", 44, 62, 64); g.burbuja(150, 76, "ambar", 1, 18, 220, 50, 3)
@portada("metodo-etnografia")
def _(g):                                                        # un puesto con quien atiende, y alguien que observa y anota
    g.pon(115, 182, "gente", .94, 0, "sol"); g.pon(115, 248, "puesto", 1, 0, 196, 228)
    for x, c in ((50, "rosa"), (82, "yema"), (148, "nopal"), (180, "rosa")): g.bola(x, 150, 16, c, luz={"largo": .18, "dist": g.g * .7, "g": g.g * .7})
    g.bola(115, 150, 16, "ambar", luz={"largo": .18, "dist": g.g * .7, "g": g.g * .7}); g.pon(266, 248, "gente", 1.02, 0, "beto"); g.pon(262, 230, "libreta", .72, -6, 72, 52); g.piso(8, 312, 248)
@portada("metodo-concepto")
def _(g):                                                        # un prototipo a medio dibujar, y si le late a la gente
    g.pon(112, 126, "ventana", 1, 0, 164, 208); g.punteada("M50 62H174V146H50Z"); g.pon(112, 106, "foco", .6, 0, 0); g.renglones(52, 170, 120, 2, 19); g.pon(238, 256, "gente", 1.22, 0, "lupe"); g.burbuja(96, 78, "rosa-c", -1, 18, 250, 62); g.pon(250, 63, "corazon", .52); g.piso(172, 308, 256)
@portada("metodo-usabilidad")
def _(g):                                                        # alguien recorre la pantalla: un tropiezo y un reloj
    g.pon(142, 132, "ventana", 1, 0, 232, 186); g.punteada("M58 90C124 74 92 168 142 156S176 96 204 172", COLOR["azul"][0], g.g * 1.2); g.bola(58, 90, 9, "azul", luz=0, sombra=0); g.pon(134, 154, "tache", .6); g.pon(206, 186, "boton", 1, 0, 78, 36, "ambar"); g.pon(236, 214, "cursor", 1.2); g.pon(262, 66, "reloj", .98)
@portada("metodo-preferencia")
def _(g):                                                        # dos opciones y una elegida, con su porqué
    for x, c, l in ((92, "azul", "A"), (228, "ambar", "B")): g.tabla(x - 58, 28, 116, 146, c, 9); g.letrota(l, 84, x, 132)
    g.pon(274, 44, "palomita", .86, 0, "nopal")
    with g.en(160, 230, 1, 180): g.burbuja(168, 54, "papel", 1, 20)
    g.linea("M112 224H208M112 238H172", punta="round")
@portada("metodo-card-sorting")
def _(g):                                                        # tarjetas que se agrupan, y una que busca su lugar
    for x, c in ((74, "azul"), (180, "yema")):
        g.punteada(f"M{x - 48} 28H{x + 48}V244H{x - 48}Z")
        for i in range(3): g.nota(74, 50, c if i != 1 else c + "-c" if c == "azul" else "ambar-c", 1, 0, x, 66 + i * 70)
    g.nota(74, 50, "rosa", 1, -12, 268, 88); g.flecha([(268, 128), (268, 206), (238, 206)])
@portada("metodo-encuestas")
def _(g):
    g.pon(114, 146, "tablilla", 1, 0, 176, 220)
    for i, n in enumerate((3, 4, 2, 5)):
        for k in range(5): g.bola(58 + k * 28, 82 + i * 43, 10, "azul" if k < n else "papel", luz=0, sombra=0)
    for x, h, c in ((232, 78, "azul"), (262, 142, "ambar"), (292, 108, "rosa")): g.pon(x, 250, "barra", 1, 0, 27, h, c)
    g.piso(212, 310, 250)
@portada("metodo-ab")
def _(g):                                                        # la misma pantalla con dos versiones y una que gana
    g.linea("M160 262V218Q160 208 150 208H92Q82 208 82 198V186M160 218Q160 208 170 208H228Q238 208 238 198V186", punta="round")
    for x, c in ((82, "azul-c"), (238, "ambar-c")): g.pon(x, 120, "ventana", 1, 0, 128, 132, "papel", c)
    g.pon(82, 162, "boton", 1, 0, 62, 28, "azul"); g.pon(238, 128, "boton", 1, 0, 92, 66, "ambar"); g.renglones(40, 98, 84, 2, 18); g.renglones(196, 176, 84, 1, 18); g.letrota("A", 40, 82, 46, COLOR["azul"][0]); g.letrota("B", 40, 238, 46, COLOR["ambar"][0]); g.pon(288, 70, "palomita", .6, 0, "nopal")
    for x, y in ((138, 250), (184, 246), (160, 228)): g.bola(x, y, 9, "rosa", luz=0, sombra=0)
@portada("metodo-fake-door")
def _(g):                                                        # una puerta pintada en la pared: se cuenta quién toca
    g.piso(20, 300, 252); g.pon(150, 146, "puerta", 1.78); g.pon(196, 190, "cursor", 1.35); g.burbuja(80, 58, "rosa-c", -1, 18, 264, 74); g.letras("+1", 32, 264, 86)
    for i in range(4): g.linea(f"M{28 + i * 12} 92v40", punta="round")
    g.linea("M20 126L72 98", punta="round")

# ---------------------------------------------------------------- Técnicas de análisis
@portada("tecnica-tematico")
def _(g):                                                        # un texto subrayado de colores y los temas que salen
    g.hoja(146, 220, "papel", 0, 0, 0, 92, 140)
    for i, c in enumerate(("ambar", None, "azul", None, "ambar", "rosa", None, "azul")):
        y = 54 + i * 25
        if c: g.mancha(caja(34, y - 10, 82 + i % 3 * 14, 20, 5), COLOR[c][0])
        g.linea(f"M40 {y}H{138 - i % 4 * 10}", c=T if c else COLOR["papel"][1], punta="round")
    for y, c in ((58, "ambar"), (140, "azul"), (222, "rosa")): g.flecha([(172, y), (204, y)]); g.tabla(212, y - 32, 94, 64, c, 8); g.linea(f"M232 {y - 9}H286M232 {y + 10}H266", punta="round")
@portada("tecnica-mental-model")
def _(g):                                                        # arriba, torres con lo que hace la persona; abajo, lo que el producto cubre, y un hueco
    for i, (n, m) in enumerate(((2, 2), (1, 0), (3, 2), (2, 1))):
        x = 24 + i * 70
        for k in range(n): g.tabla(x, 102 - k * 40, 62, 34, ("ambar", "yema")[k % 2], 6)
        for k in range(m): g.tabla(x, 160 + k * 40, 62, 34, ("azul", "azul-c")[k % 2], 6)
        if not m: g.punteada(f"M{x + 2} 164h58v66h-58Z"); g.letras("?", 42, x + 31, 213, COLOR["rosa"][1])
    g.linea("M12 148H308", g.g * 1.5, punta="round")
@portada("tecnica-journey")
def _(g):                                                        # el recorrido con su curva de ánimo
    g.tabla(18, 34, 284, 212, "papel", 9); g.mancha("M26 36H89V68H20V42Z", COLOR["azul"][0]); g.mancha("M89 36H160V68H89Z", COLOR["ambar"][0]); g.mancha("M160 36H231V68H160Z", COLOR["rosa"][0]); g.mancha("M231 36H294L300 42V68H231Z", COLOR["yema"][0]); g.linea("M18 68H302M89 34V68M160 34V68M231 34V68"); g.linea(caja(18, 34, 284, 212, 9))
    for x in (89, 160, 231): g.punteada(f"M{x} 84V234", COLOR["papel"][1])
    g.linea("M44 144C78 96 104 112 124 156S158 218 188 206S230 112 276 112", g.g * 1.7, COLOR["azul"][0], "round")
    for x, y, c, b in ((66, 118, "yema", 1), (172, 210, "rosa", -1), (262, 112, "yema", 1)):
        g.bola(x, y, 22, c)
        for q in (-7, 7): g.punto(x + q, y - 4, 2.4, T, 3.2)
        g.linea(f"M{x - 8} {y + (7 if b > 0 else 12)}q8 {7 * b} 16 0", g.g * .8, punta="round")
@portada("tecnica-afinidad")
def _(g):
    for i, (c, a) in enumerate((("azul", -3), ("ambar", 2), ("rosa", -2))):
        x = 62 + i * 98; g.tabla(x - 42, 26, 84, 40, c, 7); g.linea(f"M{x - 22} 46H{x + 22}", punta="round")
        for k in range(3 if i != 1 else 2): g.nota(62, 50, c + "-c", 2, a * (1 + k), x, 104 + k * 60)
    g.nota(62, 50, "papel", 2, 14, 168, 230)
@portada("tecnica-triangulacion")
def _(g):                                                        # tres fuentes que apuntan al mismo punto
    g.flecha([(92, 90), (128, 118)]); g.flecha([(228, 90), (192, 118)]); g.flecha([(160, 212), (160, 188)]); g.pon(160, 142, "diana", .92, 0, 0); g.burbuja(104, 60, "yema", 1, 16, 68, 52, 2); g.tabla(202, 20, 98, 72, "papel", 8)
    for x, h, c in ((222, 24, "azul"), (250, 42, "ambar"), (278, 32, "rosa")): g.pon(x, 82, "barra", 1, 0, 18, h, c)
    g.tabla(100, 216, 120, 50, "azul-c", 8); g.linea("M124 234H196M124 250H168", punta="round")
def siglas(g, letras):
    for i, (l, c) in enumerate(zip(letras, ("azul", "ambar", "rosa", "yema"))): x, y = 58 + i % 2 * 92, 94 + i // 2 * 92; g.tabla(x - 42, y - 42, 84, 84, c, 9); g.letrota(l, 56, x, y + 20)
    g.flecha([(200, 140), (222, 140)]); g.pon(258, 144, "diana", .74)
PORTADAS["tecnica-foda-okr"] = lambda g: siglas(g, "FODA")
PORTADAS["tecnica-swot-okr"] = lambda g: siglas(g, "SWOT")              # la misma, para el sitio en inglés

# ---------------------------------------------------------------- Las seis dimensiones
@portada("dimension-product-thinking")
def _(g):
    g.pon(84, 252, "gente", 1.42, 0, "sol"); g.piso(10, 310, 252); g.bola(136, 128, 6, "papel", luz=0, sombra=0); g.bola(152, 108, 9, "papel", luz=0, sombra=0)
    g.pieza("M176 104C150 104 146 74 168 66C166 34 204 22 222 34C244 14 288 26 290 56C314 66 308 104 284 104Z", "papel", luz=0, sombra={"lado": 60, "largo": .3, "g": g.g * 1.4}); g.linea("M230 54V66M204 80V72Q204 66 210 66H250Q256 66 256 72V80", g.g * .9); g.pieza(caja(214, 38, 32, 18, 5), "rosa", luz=0, sombra=0); g.pieza(caja(190, 76, 28, 17, 5), "ambar", luz=0, sombra=0); g.pieza(caja(242, 76, 28, 17, 5), "azul", luz=0, sombra=0)
@portada("dimension-craft")
def _(g):
    g.tabla(24, 54, 206, 182, "papel", 9); g.linea("M58 200L118 214M196 92L138 74", g.g * .8); g.linea("M58 200C76 92 176 210 196 92", g.g * 1.7, COLOR["azul"][0], "round")
    for x, y in ((58, 200), (196, 92)): g.pieza(caja(x - 10, y - 10, 20, 20, 3), "papel", luz=0, sombra=0)
    for x, y in ((118, 214), (138, 74)): g.bola(x, y, 8, "ambar", luz=0, sombra=0)
    g.pon(252, 120, "lapiz", 1.72, 32, "rosa", 108)
@portada("dimension-research")
def _(g): g.hoja(150, 214, "papel", 5, 26, 1, 106, 138); g.pon(214, 176, "lupa", 1.72); g.pon(193, 156, "palomita", .72)
@portada("dimension-collaboration")
def _(g):
    for x, q in ((60, "raul"), (160, "nadia"), (260, "teo")): g.pon(x, 256, "gente", 1.02, 0, q)
    g.piso(10, 310, 256); g.burbuja(80, 54, "azul-c", -1, 16, 56, 92, 1); g.burbuja(98, 62, "yema", 1, 16, 160, 52); g.flecha([(132, 52), (188, 52)]); g.burbuja(80, 54, "rosa-c", 1, 16, 264, 92); g.pon(264, 92, "palomita", .52)
@portada("dimension-ai-fluency")
def _(g):                                                        # una decisión se vuelve regla y la regla mueve al sistema
    g.pon(78, 86, "agente", 1.7); g.flecha([(140, 86), (174, 86)]); g.flecha([(78, 140), (78, 172)]); g.tabla(20, 180, 122, 68, "papel", 8); g.pon(48, 214, "palomita", .58); g.linea("M80 204H124M80 224H108", punta="round"); g.linea("M236 58L192 140L236 222L280 140ZM192 140H280")
    for x, y, c in ((236, 56, "ambar"), (192, 140, "azul"), (280, 140, "rosa"), (236, 224, "yema")): g.bola(x, y, 24, c)
@portada("dimension-drive")
def _(g):                                                        # alguien se mira al espejo y sube
    g.pieza("M12 256V214H92V178H172V142H252V256Z", "masa", luz=0, sombra=0); g.linea("M92 214V256M172 178V256", g.g * .8); g.pon(212, 142, "gente", 1, 0, "lupe"); g.pon(54, 118, "hoja", 1, 0, 88, 112, "ambar", 0, 0, 0); g.pieza(caja(22, 74, 64, 88, 5), "azul-c", luz=0, sombra=0); g.pon(54, 160, "gente", .62, 0, "lupe"); g.lente(30, 100, 42, 82, 3); g.flecha([(268, 128), (268, 34)], COLOR["rosa"][0], g.g * 2); g.piso(8, 312, 256)

# ---------------------------------------------------------------- Documentos de un estudio
@portada("doc-plan")
def _(g):
    g.hoja(188, 236, "papel", 0, 30, 0, 160, 140); g.pon(146, 90, "brujula", 1.02); g.linea("M88 158H232", punta="round")
    for i, c in enumerate(("azul", "ambar", "rosa")): g.tabla(86 + i * 52, 178, 44, 56, c, 7)
@portada("doc-brief")
def _(g):
    g.hoja(178, 236, "papel", 0, 28, 1, 140, 140)
    for i, c in enumerate(("azul", "ambar", "rosa", "yema")): y = 88 + i * 42; g.tabla(68, y, 34, 32, c, 7); g.letras(str(i + 1), 23, 85, y + 24.5); g.linea(f"M118 {y + 16}H{204 - i % 2 * 26}", c=T if i == 1 else COLOR["papel"][1], punta="round")
    g.burbuja(104, 62, "ambar", 1, 18, 256, 128, 2)
@portada("doc-notas")
def _(g):
    g.hoja(178, 236, "papel", 0, 28, 1, 134, 140)
    for i, c in enumerate(("ambar", "azul", "rosa", "azul")): y = 98 + i * 42; g.bola(72, y, 11, c, luz=0, sombra=0); g.linea(f"M98 {y}H{194 - i % 3 * 18}", punta="round")
    g.pon(248, 164, "lapiz", 1.62, 30, "ambar", 112)
@portada("doc-estrategia")
def _(g):                                                        # el embudo: entra un montón y sale una
    for x, y, c in ((84, 52, "azul"), (126, 34, "yema"), (168, 48, "rosa"), (210, 32, "turquesa"), (240, 56, "ambar"), (112, 74, "nopal"), (154, 84, "azul"), (200, 78, "yema")): g.bola(x, y, 17, c, luz={"largo": .18, "dist": g.g * .7, "g": g.g * .7}, sombra=0)
    g.pieza("M44 88C44 126 128 136 140 164V214L180 230V164C192 136 276 126 276 88C240 116 80 116 44 88Z", "peltre", luz=0, sombra={"lado": 20, "largo": .26, "g": g.g * 1.9}); g.lente(70, 122, 116, 143, -3); g.bola(160, 252, 17, "rosa", luz={"largo": .18, "dist": g.g * .7, "g": g.g * .7}, sombra=0)
@portada("doc-reporte")
def _(g):
    g.hoja(176, 236, "papel", 0, 28, 1, 114, 140)
    for i, c in enumerate(("palomita", "palomita", "tache", "palomita")): y = 98 + i * 42; g.pon(56, y, c, .42); g.linea(f"M84 {y}H{176 - i % 2 * 24}", c=COLOR["papel"][1], punta="round")
    g.pon(254, 150, "semaforo", 1.72)

# ---------------------------------------------------------------- Las cuatro etapas de la entrevista
@portada("etapa-screening")
def _(g):
    g.pieza(caja(30, 28, 260, 182, 12), "peltre", luz=0, sombra=0)
    for x, c, q in ((99, "ambar-c", "nadia"), (221, "azul-c", "raul")): g.pieza(caja(x - 56, 42, 112, 154, 5), c, luz=0, sombra=0); g.pon(x, 196, "gente", 1.12, 0, q)
    g.pieza("M10 210H310C312 228 304 238 288 238H32C16 238 8 228 10 210Z", "peltre", luz=0, sombra={"lado": 80, "largo": .4, "g": g.g * 1.2}); g.linea("M136 210C138 220 182 220 184 210")
@portada("etapa-portafolio")
def _(g):
    g.pieza("M160 92C130 74 66 74 24 86V240C66 228 130 228 160 246C190 228 254 228 296 240V86C254 74 190 74 160 92Z", "papel", luz=0, sombra=0); g.pieza("M160 92C130 74 66 74 24 86V240C66 228 130 228 160 246Z", "azul-c", luz=0, sombra=0); g.linea("M160 92V246"); g.pon(92, 144, "cuadro", 1.02, -2); g.linea("M50 206C80 202 110 204 136 212", punta="round")
    g.linea("M184 118C212 110 244 110 272 114", punta="round"); g.linea("M184 140C212 132 244 132 272 136M184 162C206 155 228 154 246 156", c=COLOR["papel"][1], punta="round"); g.pieza("M184 184C212 176 244 176 272 180V214C244 210 212 210 184 218Z", "rosa", luz=0, sombra=0); g.burbuja(92, 58, "ambar", -1, 18, 230, 44); g.letras("?", 40, 230, 59)
@portada("etapa-reto")
def _(g):
    g.linea("M78 176L56 254M190 176L212 254", g.g * 2.6, punta="round"); g.linea("M78 176L56 254M190 176L212 254", g.g * .8, COLOR["barro"][0], "round"); g.tabla(22, 28, 224, 156, "papel", 9); g.linea("M98 80H146M74 100V138Q74 146 82 146H138", punta="round")
    for x, y, c in ((74, 80, "azul"), (174, 80, "ambar"), (166, 146, "rosa")): g.pieza(caja(x - 27, y - 20, 54, 40, 7), c, luz=0, sombra=0)
    g.pon(258, 196, "reloj", 1.12)
@portada("etapa-valores")
def _(g):
    for x, q in ((62, "beto"), (258, "ines"), (160, "teo")): g.pon(x, 254, "gente", 1.1, 0, q)
    g.piso(10, 310, 254); g.pon(160, 74, "corazon", 1.18)

# ---------------------------------------------------------------- Los siete principios de Diseño
@portada("principio-significado")
def _(g):                                                        # la pantalla fea que resuelve y la bonita que no
    g.pon(88, 126, "ventana", 1, 0, 132, 176, "papel", "peltre"); g.renglones(40, 86, 96, 4, 20, COLOR["papel"][1], g.g * 1.2); g.tabla(38, 170, 70, 28, "noche", 6); g.pon(136, 214, "palomita", .96, 0, "nopal")
    g.pon(232, 126, "ventana", 1, 0, 132, 176, "rosa-c", "ambar-c"); g.pon(232, 116, "flor", .92, 0, "rosa", 8); g.linea("M190 184C206 172 218 196 232 184S258 172 274 184", c=COLOR["rosa"][0], punta="round"); g.pon(284, 214, "tache", .9)
@portada("principio-haciendo")
def _(g):                                                        # un prototipo en la mano y tres personas que lo probaron
    g.pieza(caja(110, 10, 100, 132, 14), "noche", luz=0, sombra=0); g.pieza(caja(121, 24, 78, 104, 5), "azul-c", luz=0, sombra=0); g.renglones(134, 46, 52, 2, 16, "#ffffff"); g.pon(160, 98, "boton", 1, 0, 58, 30, "ambar"); g.pon(190, 122, "cursor", .92)
    for x, q in ((50, "raul"), (154, "sol"), (258, "lupe")): g.pon(x, 262, "gente", .92, 0, q); g.pon(x + 41, 176, "palomita", .4, 0, "nopal")
    g.piso(8, 312, 262)
@portada("principio-friccion")
def _(g):                                                        # tres que discuten, y una que trabaja con la puerta cerrada
    g.burbuja(72, 48, "yema", 1, 16, 48, 58, 1); g.burbuja(76, 52, "rosa-c", -1, 16, 138, 46, 1)
    for x, q in ((46, "nadia"), (154, "beto"), (100, "teo")): g.pon(x, 252, "gente", .86, 0, q, None, "oh")
    g.pieza(caja(206, 30, 104, 222, 5), "barro", luz=0, sombra=0); g.pieza(caja(218, 43, 80, 209, 3), "azul", luz=0, sombra={"lado": 0, "largo": .34, "g": g.g * 1.4}); g.pieza(caja(230, 58, 56, 76, 4), "ambar-c", luz=0, sombra=0); g.pon(258, 134, "gente", .6, 0, "ines", None, "seria"); g.linea("M230 134H286"); g.bola(284, 166, 7, "yema", luz=0, sombra=0); g.piso(8, 312, 252)
@portada("principio-ejecucion")
def _(g):                                                        # una pieza bien hecha, con su regla y sus guías
    for d in ("M14 46H306", "M14 178H306", "M62 16V204", "M258 16V204"): g.punteada(d)
    g.tabla(62, 46, 196, 132, "papel", 9); g.pon(112, 112, "corazon", .72); g.linea("M166 84H234", punta="round"); g.renglones(166, 108, 68, 3, 20); g.pon(160, 232, "regla", 1, 0, 268, 50)
@portada("principio-restricciones")
def _(g):                                                        # una planta que creció en la grieta de la banqueta
    g.tabla(12, 200, 296, 60, "peltre", 8); g.pieza("M144 200L154 216L146 228L158 260H174L166 230L176 216L172 200Z", "noche", luz=0, sombra=0); g.tubo("M160 214C158 176 168 140 160 96", 6, "nopal", None)
    for x, y, a, c in ((162, 176, -152, "nopal"), (162, 158, -28, "hoja")):
        with g.en(x, y, 1, a): g.pieza("M2 0C14 -26 52 -28 72 -6C54 16 18 18 2 0Z", c, luz=0, sombra=0); g.linea("M8 0C26 -6 40 -7 54 -5", g.g * .7)
    g.pon(160, 74, "flor", 1.5, 0, "rosa", 9)
@portada("principio-impacto")
def _(g):                                                        # de la pantalla a lo que le importa al negocio
    g.pon(62, 256, "gente", 1.12, 0, "ines"); g.piso(8, 306, 256); g.burbuja(212, 168, "papel", 1, 22, 202, 102); g.linea("M118 38V166H288", punta="round")
    for k, (h, c) in enumerate(((34, "azul"), (52, "yema"), (74, "ambar"), (98, "rosa"))): g.pon(142 + k * 38, 166, "barra", 1, 0, 27, h, c)
    g.flecha([(134, 116), (176, 92), (214, 72), (258, 38)])
@portada("principio-evidencia")
def _(g): g.pon(160, 142, "brujula", 2.5)

# ---------------------------------------------------------------- Los cuatro recursos, como salen a la barra
@portada("recurso-plantillas")
def _(g):
    g.pon(160, 142, "charola", 1, 0, 284, 216)
    for x, c, a in ((84, "azul-c", -9), (128, "papel", -4), (174, "ambar-c", 2), (226, "rosa-c", 7)): g.pon(x, 138, "hoja", 1, a, 104, 142, c, 4, 18)
@portada("recurso-guias")
def _(g): g.pon(160, 142, "charola", 1, 0, 284, 216); g.pon(116, 108, "mapa", 1.42, -7); g.pon(200, 172, "mapa", 1.42, 6)
@portada("recurso-especialidad")
def _(g):
    g.pon(160, 142, "charola", 1, 0, 284, 216); g.pon(112, 136, "muestrario", 1.22, -14); g.pon(200, 124, "pincel", 1.3, 24, "rosa"); g.pon(246, 122, "lapiz", 1.12, 14, "ambar"); g.pon(170, 206, "regla", 1, -3, 210, 34)
@portada("recurso-agentes")
def _(g):
    g.pon(160, 140, "plato", 1, 0, 128, "ambar")
    for x, y, a, c, d in ((118, 112, -9, "azul", "rosa"), (202, 108, 8, "ambar", "nopal"), (126, 178, 6, "rosa", "yema"), (206, 176, -7, "nopal", "azul")): g.pon(x, y, "agente", 1.14, a, c, d)

if __name__ == "__main__":
    os.makedirs(os.path.join(RAIZ, "portadas"), exist_ok=True); solo = sys.argv[1:]
    for n, f in PORTADAS.items():
        if solo and n not in solo: continue
        g = Portada(); f(g)
        with open(os.path.join(RAIZ, "portadas", n + ".svg"), "w", encoding="utf8") as h: h.write(g.svg())
    print(len(solo or PORTADAS), "portadas")
