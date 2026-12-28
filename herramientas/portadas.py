"""Dibuja las portadas de las guías y de los recursos de craft, en assets/portadas/ (SVG).

Uso:  python3 herramientas/portadas.py

Cada portada enseña de qué trata su recurso: un árbol, una cadena, un camino con pasos. Se dibuja
sin fondo, porque el color de la pared lo pone la tarjeta. El nombre del archivo es la última
parte del id de la página: guias/rice va en rice.svg. Las de las tarjetas que se abren en ventana
(métodos, técnicas, dimensiones) se nombran en el Markdown, como imagen.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from graficos import Lienzo, RAIZ, T, P, B, M, AZ, AZC, AM, AMC, RO, ROC, ROT

W, H = 320, 280
class Portada(Lienzo):
    def __init__(s): super().__init__(W)
    def bola(s, x, y, r, c, g=3): s.o.append(f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{c}" stroke="{T}" stroke-width="{g}"/>')
    def renglones(s, x, y, w, n, paso=11, c="#b9ab95", g=3):
        for i in range(n): s.trazo(f"M{x} {y + i * paso}H{x + w * (1 if i < n - 1 else .6):g}", g, c)
    def sombra(s, d, hondo=5):
        """Una forma cualquiera con la sombra tallada de los rótulos."""
        s.o.append(f'<path transform="translate({-hondo} {hondo})" d="{d}" fill="{T}" stroke="{T}" stroke-width="3" stroke-linejoin="round"/>')
    def forma(s, d, c, hondo=5): s.sombra(d, hondo); s.d(d, c, stroke=T, stroke_width=3, stroke_linejoin="round")
    def guion(s, d, w=3): s.trazo(d, w, T, stroke_dasharray="1 8")
    def lupa(s, x, y, r, c=AZC):
        s.o.append(f'<path d="M{x + r * .72:g} {y + r * .72:g}L{x + r * 1.75:g} {y + r * 1.75:g}" stroke="{T}" stroke-width="{r * .5:g}" stroke-linecap="round"/><path d="M{x + r * .95:g} {y + r * .95:g}L{x + r * 1.72:g} {y + r * 1.72:g}" stroke="{AM}" stroke-width="{r * .22:g}" stroke-linecap="round"/>')
        s.bola(x, y, r, c, 5); s.trazo(f"M{x - r * .55:g} {y - r * .1:g}Q{x - r * .5:g} {y - r * .55:g} {x - r * .05:g} {y - r * .6:g}", 4, B)
    def burbuja(s, x, y, w, h, c, lado=1):
        p = x + w * (.25 if lado > 0 else .75); s.forma(f"M{x + 8} {y}H{x + w - 8}Q{x + w} {y} {x + w} {y + 8}V{y + h - 8}Q{x + w} {y + h} {x + w - 8} {y + h}H{p + 12:g}L{p - lado * 6:g} {y + h + 18}L{p - 8:g} {y + h}H{x + 8}Q{x} {y + h} {x} {y + h - 8}V{y + 8}Q{x} {y} {x + 8} {y}Z", c)
    def guarda(s, n):
        os.makedirs(os.path.join(RAIZ, "portadas"), exist_ok=True)
        with open(os.path.join(RAIZ, "portadas", n + ".svg"), "w", encoding="utf8") as f: f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">\n' + "\n".join(s.o) + "\n</svg>\n")

# ---------------------------------------------------------------- Guías
def auditar():                                                   # doce trabajos, y una lupa sobre los que tocó revisar
    g = Portada()
    for i in range(12):
        x, y = 44 + i % 4 * 62, 36 + i // 4 * 74; hit = i in (2, 5, 11); g.tabla(x, y, 44, 56, B if not hit else AZC, 4, 2.4)
        g.renglones(x + 9, y + 16, 26, 3, 10, T if hit else "#b9ab95", 2.6)
    g.palomita(196, 40, 1.05); g.palomita(258, 186, 1.05); g.lupa(128, 138, 38, "rgba(255,253,248,.55)"); g.tache(126, 138, 1.3); g.guarda("auditar-a-un-agente")
def ost():
    g = Portada(); g.rama([160, 66, 160, 254], 76, 112); g.rama([66, 38, 94], 156, 192); g.rama([254, 226, 282], 156, 192); g.linea([(160, 156), (160, 188)])
    g.tabla(112, 32, 96, 40, AMC, 5, 3)
    for x in (66, 160, 254): g.tabla(x - 34, 116, 68, 36, B, 4, 2.6)
    for x, c in ((38, AZ), (94, AM), (160, AZ), (226, AM), (282, AZ)): g.tabla(x - 21, 196, 42, 42, c, 4, 2.6)
    g.guarda("ost-paso-a-paso")
def rice():
    g = Portada(); g.trazo("M30 236H296", 4)
    for i, (l, h, c) in enumerate(zip("RICE", (142, 96, 170, 62), (AZC, AZ, AMC, B))):
        x = 44 + i * 62; g.tabla(x, 232 - h, 46, h, c, 5, 3); g.talla(x + 23, 224 - h, l, 34, B, 4)
    g.guarda("rice")
def review():                                                    # una lámina al frente y la gente que opina
    g = Portada(); g.tabla(78, 30, 178, 118, B, 7, 3); g.tabla(98, 50, 62, 44, AZ, 0, 2.6); g.renglones(174, 58, 62, 4, 12, T); g.renglones(98, 114, 138, 2, 12)
    for x, c in ((60, AM), (127, AZC), (194, AMC), (261, AZ)):
        g.d(f"M{x - 26} 252Q{x - 26} 212 {x} 212Q{x + 26} 212 {x + 26} 252Z", c, stroke=T, stroke_width=3, stroke_linejoin="round"); g.bola(x, 194, 17, B)
    g.guarda("design-review")
def deuda():                                                     # una torre con bloques flojos y otros ya reparados
    g = Portada(); g.trazo("M36 244H286", 4)
    for x, y, w, c, r in ((78, 200, 164, B, 0), (90, 158, 146, AMC, -2), (70, 116, 150, B, 3), (104, 74, 124, AZC, -4), (92, 34, 108, B, 5)):
        g.o.append(f'<g transform="rotate({r} {x + w / 2} {y + 20})">'); g.tabla(x, y, w, 38, c, 5, 2.8); g.o.append("</g>")
    g.trazo("M120 121L132 134L124 142L138 152", 3); g.trazo("M190 38L182 50L192 58L184 68", 3)
    g.o.append('<g transform="rotate(-24 226 176)">'); g.d("M202 168H250V184H202Z", AM, stroke=T, stroke_width=2.6); g.o.append("</g>"); g.dibujo("herramientas", 214, 92, 92, AMC, AZ); g.guarda("design-debt-review")
def critique():
    g = Portada(); g.tabla(96, 92, 130, 100, B, 6, 3); g.bola(136, 130, 16, AZ); g.trazo("M112 176L150 146L172 162L192 138L212 176", 3.4); g.burbuja(28, 28, 112, 46, AMC); g.renglones(44, 46, 78, 2, 12, T); g.burbuja(182, 206, 112, 46, AZC, -1)
    g.renglones(198, 224, 78, 2, 12, T); g.letra(262, 78, "?", 58, T); g.letra(56, 226, "!", 58, T); g.guarda("design-critique")
def cadena():                                                    # tres eslabones, tres confirmaciones
    g = Portada()
    for i, c in enumerate((AZ, AMC, RO)):
        x = 62 + i * 98; a = -14 if i % 2 else 12
        g.o.append(f'<g transform="rotate({a} {x} 126)"><rect x="{x - 56}" y="96" width="112" height="60" rx="30" fill="none" stroke="{T}" stroke-width="26"/><rect x="{x - 56}" y="96" width="112" height="60" rx="30" fill="none" stroke="{c}" stroke-width="18"/></g>')
    for i, l in enumerate(("EM", "D&A", "PM")):
        x = 62 + i * 98; g.tabla(x - 32, 188, 64, 44, B, 5, 2.8); g.letra(x, 217, l.replace("&", "&"), 19, T)
        g.palomita(x + 24, 184, .95)
    g.guarda("cadena-release")
def sesion():                                                    # tres estaciones: antes, durante y cómo se modera
    g = Portada(); d = "M30 214C76 214 74 150 116 150S154 92 200 92S244 48 296 48"; g.trazo(d, 16); g.trazo(d, 8, AMC)
    for x, y, c in ((52, 210, B), (142, 128, B), (252, 62, B)): g.bola(x, y, 15, c, 4)
    g.palomita(54, 210, .8); g.burbuja(70, 34, 84, 44, B); g.renglones(84, 52, 56, 2, 12, T); g.tabla(196, 146, 84, 84, B, 6, 3); g.bola(238, 184, 25, AMC, 3); g.trazo("M238 184V168M238 184L248 192", 3.4); g.guarda("sesion-research")
def matriz():
    g = Portada(); g.tabla(44, 36, 232, 200, B, 7, 3)
    for i in range(1, 4): g.trazo(f"M{44 + i * 58} 40V232", 2.4); g.trazo(f"M48 {36 + i * 50}H272", 2.4)
    g.d("M46 38H274V86H46Z", AMC); g.trazo("M46 86H274M102 38V86M160 38V86M218 38V86", 2.4); g.d("M103 137H159V185H103Z", AM, stroke=T, stroke_width=3)
    for i in range(3): g.renglones(56, 106 + i * 50, 34, 2, 11, T)
    for x, y in ((189, 111), (247, 161), (189, 211), (247, 111), (131, 211)): g.bola(x, y, 6, "#d9cfbc", 0)
    g.palomita(133, 160, 1.3); g.guarda("matriz-metodo")
def sesgo():                                                     # una balanza y la lista que la nivela
    g = Portada(); g.trazo("M108 60V214M70 220H146", 5); g.trazo("M34 88L182 60", 5); g.bola(108, 70, 9, AM)
    for x, y in ((38, 88), (178, 61)): g.trazo(f"M{x} {y}L{x - 26} {y + 60}M{x} {y}L{x + 26} {y + 60}", 2.6); g.d(f"M{x - 34} {y + 60}H{x + 34}Q{x + 28} {y + 88} {x} {y + 88}Q{x - 28} {y + 88} {x - 34} {y + 60}Z", B if x < 100 else AMC, stroke=T, stroke_width=3, stroke_linejoin="round")
    g.bola(38, 136, 14, RO); g.tabla(216, 92, 80, 140, B, 6, 3)
    for i in range(4): g.d(f"M228 {108 + i * 30}h14v14h-14Z", B, stroke=T, stroke_width=2.4); g.trazo(f"M252 {116 + i * 30}h32", 3); (g.palomita(237, 112 + i * 30, .75) if i < 3 else None)
    g.guarda("anti-bias")
def ciegas():                                                    # dos personas codifican sin verse y luego comparan
    g = Portada()
    for x, L in ((40, (AM, B, RO, AM)), (188, (AM, B, B, AM))):
        g.tabla(x, 34, 92, 124, B, 6, 3)
        for i, c in enumerate(L): g.d(f"M{x + 12} {48 + i * 26}h16v14h-16Z", c, stroke=T, stroke_width=2.2); g.trazo(f"M{x + 38} {55 + i * 26}h{42 - i % 2 * 10}", 3)
    g.guion("M160 30V168", 4); g.linea([(86, 170), (86, 212), (118, 212)]); g.linea([(234, 170), (234, 212), (204, 212)]); g.bola(161, 212, 32, AMC, 4); g.trazo("M147 205H175M147 219H175", 6); g.guarda("analisis-ciegas")
def git():
    g = Portada(); g.trazo("M44 230V40", 6); g.trazo("M44 196C44 160 124 178 124 142V96C124 66 44 82 44 52", 6)
    for x, y, c in ((44, 222, B), (44, 176, B), (124, 142, AZC), (124, 98, AZC), (44, 48, AM)): g.bola(x, y, 12, c, 4)
    for y, w in ((206, 92), (126, 78), (36, 104)): x = 156 if y == 126 else 76; g.tabla(x, y - 4, w, 28, B, 4, 2.4); g.renglones(x + 12, y + 10, w - 24, 1, 10, T)
    g.guarda("git-pr-changelog")

# ---------------------------------------------------------------- Craft
def metodos():                                                   # un fichero con una ficha asomada
    g = Portada(); 
    for i, c in enumerate((AZC, B, AMC)): g.tabla(66 + i * 9, 40 + i * 22, 176, 90, c, 4, 2.8); g.d(f"M{84 + i * 54} {40 + i * 22}v-14h46v14Z", c, stroke=T, stroke_width=2.8, stroke_linejoin="round")
    g.renglones(104, 106, 118, 2, 14, T); g.tabla(44, 140, 232, 98, B, 8, 3); g.trazo("M48 189H272", 2.6)
    for y in (164, 213): g.tabla(134, y - 11, 52, 22, AM, 0, 2.6)
    g.guarda("catalogo-metodos")
def tecnicas():                                                  # notas sueltas que se juntan en temas
    g = Portada()
    for x, y, rx, ry in ((92, 96, 70, 62), (232, 92, 62, 54), (170, 208, 86, 46)): g.o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="{T}" stroke-width="3" stroke-dasharray="1 8" stroke-linecap="round"/>')
    for x, y, c, a in ((58, 62, AMC, -6), (98, 56, AM, 5), (64, 104, AM, 4), (106, 100, AMC, -4), (200, 62, B, -5), (238, 70, B, 6), (214, 104, B, 3), (112, 190, ROC, -5), (156, 184, RO, 4), (200, 192, ROC, -3)):
        g.o.append(f'<g transform="rotate({a} {x + 16} {y + 16})">'); g.tabla(x, y, 32, 32, c, 3, 2.4); g.trazo(f"M{x + 8} {y + 12}h16M{x + 8} {y + 20}h10", 2.4); g.o.append("</g>")
    g.guarda("tecnicas-analisis")
def workflows():                                                 # un camino con pasos, idas y vueltas
    g = Portada(); d = "M42 72H132C166 72 166 142 132 142H98C64 142 64 212 98 212H210C262 212 276 178 276 142S250 72 206 72H178"; g.trazo(d, 17); g.trazo(d, 9, AMC)
    for x, y, w, h, c in ((22, 50, 46, 44, B), (110, 50, 46, 44, AZC), (92, 120, 46, 44, B), (128, 190, 46, 44, AM), (252, 116, 46, 44, B)): g.tabla(x, y, w, h, c, 5, 3)
    g.bola(204, 72, 17, AZ, 4); g.trazo("M196 72L202 79L213 65", 4, B)
    g.trazo("M34 66h22M34 78h14", 3); g.trazo("M121 82L133 62L145 82Z", 3); g.bola(115, 142, 9, AZ, 2.6); g.trazo("M140 206L146 212L140 218M152 220h12", 3.2); g.trazo("M264 130h22M264 140h22M264 150h12", 3); g.guarda("workflows-de-diseno")
def biblioteca():
    g = Portada(); g.trazo("M28 226H292", 6)
    x = 44
    for w, h, c, a in ((30, 150, AZ, 0), (24, 124, B, 0), (38, 168, AM, 0), (26, 138, ROC, 0), (32, 156, AZC, 0), (24, 118, RO, 0)):
        g.tabla(x, 222 - h, w, h, c, 4, 2.8); g.trazo(f"M{x + 7} {240 - h}h{w - 14}M{x + 7} {248 - h}h{w - 14}", 2.6); x += w + 5
    g.o.append('<g transform="rotate(16 268 222)">'); g.tabla(246, 92, 28, 128, AMC, 4, 2.8); g.trazo("M253 110h14M253 118h14", 2.6); g.o.append("</g>"); g.guarda("biblioteca-recursos")
def ui():                                                        # una curva de movimiento, un botón y una letra
    g = Portada(); g.tabla(36, 40, 136, 126, B, 6, 3); g.trazo("M54 148V58M54 148H156", 2.8); g.trazo("M54 148C70 70 84 62 152 60", 5, AZ); g.bola(54, 148, 6, AM, 2.6); g.bola(152, 60, 6, AM, 2.6)
    g.talla(236, 118, "Aa", 62, AMC, 5); g.tabla(110, 190, 134, 44, AM, 7, 3); g.trazo("M132 212h62", 5); g.d("M222 206L258 226L242 230L252 248L243 253L233 235L222 246Z", B, stroke=T, stroke_width=3, stroke_linejoin="round"); g.guarda("ui-motion-microcopy")

# ---------------------------------------------------------------- Métodos de research
def cara(g, x, y, r, c=B, ojos=1, boca="s"):
    """Una persona de frente: cabeza y hombros. x, y es el centro de la cabeza."""
    g.d(f"M{x - r * 1.7:g} {y + r * 3.1:g}Q{x - r * 1.7:g} {y + r * 1.15:g} {x:g} {y + r * 1.15:g}Q{x + r * 1.7:g} {y + r * 1.15:g} {x + r * 1.7:g} {y + r * 3.1:g}Z", c, stroke=T, stroke_width=3, stroke_linejoin="round"); g.bola(x, y, r, B)
    if ojos:
        for q in (-.36, .36): g.bola(x + r * q, y - r * .12, 1.7, T, 0)
        k = {"s": .3, "n": 0, "t": -.25}[boca]; g.trazo(f"M{x - r * .34:g} {y + r * .38:g}Q{x:g} {y + r * (.38 + k):g} {x + r * .34:g} {y + r * .38:g}", 2.2)
def entrevista():                                                # dos personas platican; una pregunta y la otra cuenta más
    g = Portada(); cara(g, 82, 158, 25, AMC); cara(g, 238, 158, 25, AZC); g.trazo("M24 238H296", 5)
    g.burbuja(34, 60, 66, 46, B); g.letra(67, 92, "?", 30, T); g.burbuja(146, 30, 140, 74, AM, -1); g.renglones(162, 50, 106, 4, 12, T); g.guarda("metodo-entrevista")
def etnografia():                                                # un puesto con su toldo y alguien que observa desde afuera
    g = Portada(); g.tabla(36, 150, 158, 76, AMC, 6, 3); g.trazo("M44 150V84M186 150V84", 5)
    g.forma("M26 48H204L214 84H16Z", B)
    for i in range(0, 5, 2): x = 26 + i * 35.6; a = 16 + i * 39.6; g.d(f"M{x:g} 49H{x + 35.6:g}L{a + 39.6:g} 83H{a:g}Z", RO)
    g.trazo("M26 48H204L214 84H16Z", 3)
    for i in range(5): g.d(f"M{16 + i * 39.6:g} 84Q{36 + i * 39.6:g} 108 {55.6 + i * 39.6:g} 84Z", RO if i % 2 == 0 else B, stroke=T, stroke_width=3, stroke_linejoin="round")
    for x, c in ((62, AM), (92, RO), (122, AM), (152, AZ)): g.bola(x, 146, 13, c)
    cara(g, 262, 150, 21, AZC, boca="n"); g.tabla(236, 198, 48, 34, B, 4, 2.6); g.renglones(244, 208, 30, 2, 9, T); g.guion("M240 146H214"); g.trazo("M12 236H300", 5); g.guarda("metodo-etnografia")
def concepto():                                                  # un prototipo a medio dibujar y un corazón que dice si resuena
    g = Portada(); g.tabla(48, 38, 150, 196, B, 7, 3); g.trazo("M48 66H198", 2.6)
    for i in range(3): g.bola(62 + i * 13, 52, 3.4, (RO, AM, AZ)[i], 1.6)
    g.guion("M66 86H180V138H66Z"); g.dibujo("foco", 98, 86, 50); g.renglones(66, 156, 112, 2, 13); g.guion("M66 190H128V214H66Z")
    g.burbuja(206, 62, 92, 76, ROC, -1); g.d("M252 118C222 98 230 78 242 80C249 81 252 88 252 90C252 88 256 81 263 80C275 78 282 98 252 118Z", RO, stroke=T, stroke_width=3, stroke_linejoin="round"); cara(g, 254, 194, 18, AMC); g.guarda("metodo-concepto")
def usabilidad():                                                # una mano recorre la pantalla; un tropiezo y un reloj
    g = Portada(); g.tabla(38, 44, 204, 150, B, 7, 3); g.trazo("M38 72H242", 2.6)
    for i in range(3): g.bola(52 + i * 13, 58, 3.4, (RO, AM, AZ)[i], 1.6)
    g.guion("M64 98C120 84 100 150 142 142S170 98 206 164", 3.4); g.bola(64, 98, 7, AZ, 2.6); g.tache(134, 142, 1.1); g.tabla(176, 152, 54, 26, AM, 4, 2.6)
    g.d("M204 164L246 190L228 195L240 218L229 224L217 201L204 212Z", B, stroke=T, stroke_width=3, stroke_linejoin="round"); g.bola(258, 74, 32, AMC, 3.4); g.trazo("M258 54V74L272 84", 4); g.trazo("M252 36H264", 6); g.guarda("metodo-usabilidad")
def preferencia():                                               # dos opciones y una elegida, con su porqué
    g = Portada()
    for x, c, l in ((34, AZC, "A"), (174, AM, "B")): g.tabla(x, 52, 112, 130, c, 7, 3); g.talla(x + 56, 132, l, 62, B, 5)
    g.palomita(272, 62, 2); g.burbuja(112, 206, 150, 38, B, -1); g.renglones(128, 220, 112, 2, 11, T); g.guarda("metodo-preferencia")
def tarjetas():                                                  # tarjetas que se agrupan, y el árbol por donde se busca
    g = Portada()
    for x, c in ((30, AZC), (132, AMC)):
        g.guion(f"M{x} 40H{x + 86}V206H{x}Z")
        for i in range(3): g.tabla(x + 12, 54 + i * 48, 62, 36, B if i != 1 else c, 4, 2.6); g.trazo(f"M{x + 22} {72 + i * 48}h{42 - i * 8}", 3)
    g.o.append('<g transform="rotate(-11 262 96)">'); g.tabla(230, 76, 62, 36, RO, 4, 2.6); g.trazo("M240 94h40", 3); g.o.append("</g>"); g.linea([(258, 130), (258, 176), (228, 176)], dash=True); g.guarda("metodo-card-sorting")
def encuestas():
    g = Portada(); g.tabla(54, 30, 160, 212, B, 7, 3); g.tabla(100, 20, 68, 24, AM, 0, 3)
    for i, n in enumerate((3, 4, 2, 5)):
        g.trazo(f"M72 {68 + i * 44}h{104 - i % 2 * 26}", 3, "#b9ab95")
        for k in range(5): g.bola(80 + k * 27, 88 + i * 44, 8, AZ if k < n else B, 2.4)
    for x, h, c in ((236, 60, AZC), (260, 104, AMC), (284, 82, ROC)): g.tabla(x, 240 - h, 18, h, c, 3, 2.6)
    g.guarda("metodo-encuestas")
def ab():                                                        # la misma pantalla con dos versiones y una que gana
    g = Portada(); g.trazo("M160 262V204", 5); g.linea([(160, 206), (160, 190), (84, 190), (84, 172)]); g.linea([(160, 206), (160, 190), (236, 190), (236, 172)])
    for x, c, h in ((30, AZC, 34), (182, AMC, 78)):
        g.tabla(x, 48, 106, 118, B, 6, 3); g.d(f"M{x + 12} 60H{x + 94}V82H{x + 12}Z", c, stroke=T, stroke_width=2.4); g.d(f"M{x + 58} {156 - h * .8:g}h22V156h-22Z", c, stroke=T, stroke_width=2.6); g.renglones(x + 14, 106, 32, 3, 13)
    g.talla(82, 42, "A", 32, AZ, 4); g.talla(234, 42, "B", 32, AM, 4); g.palomita(286, 58, 1.5)
    for x, y in ((146, 244), (174, 236), (150, 222)): g.bola(x, y, 7, RO, 2.6)
    g.guarda("metodo-ab")
def puerta():                                                    # una puerta pintada en la pared: se cuenta quién toca
    g = Portada(); g.trazo("M30 240H290", 5); g.tabla(92, 40, 112, 198, AM, 8, 3.4)
    for y in (58, 146): g.d(f"M108 {y}H188V{y + 70}H108Z", AMC, stroke=T, stroke_width=2.6)
    g.bola(184, 138, 7, B); g.guion("M78 26H220V240", 3.4)
    g.d("M196 150L240 176L222 182L234 206L222 212L210 188L196 200Z", B, stroke=T, stroke_width=3, stroke_linejoin="round"); g.burbuja(226, 62, 72, 44, ROC, -1); g.letra(262, 93, "+1", 24, T)
    for i in range(4): g.trazo(f"M{38 + i * 9} 92v26", 3.4)
    g.trazo("M32 114L72 96", 3.4); g.guarda("metodo-fake-door")

# ---------------------------------------------------------------- Técnicas de análisis
def tematico():                                                  # un texto subrayado de colores y los temas que salen
    g = Portada(); g.tabla(30, 34, 134, 204, B, 7, 3)
    for i, c in enumerate((AM, None, AZ, AM, None, RO, AZ, None, AM)):
        y = 54 + i * 21
        if c: g.d(f"M46 {y - 8}h{70 + i % 3 * 14}v15h-{70 + i % 3 * 14}Z", c)
        g.trazo(f"M46 {y}h{96 - i % 4 * 9}", 3, T if c else "#b9ab95")
    for y, c in ((66, AM), (136, AZ), (206, RO)): g.linea([(172, 136), (190, 136), (190, y), (208, y)] if y != 136 else [(172, 136), (208, 136)]); g.tabla(214, y - 24, 78, 48, c, 5, 3); g.trazo(f"M228 {y - 6}h50M228 {y + 7}h32", 3)
    g.guarda("tecnica-tematico")
def mental():                                                    # arriba, torres con lo que hace la persona; abajo, lo que el producto cubre, y un hueco
    g = Portada(); g.trazo("M18 142H302", 5)
    for i, (n, m) in enumerate(((3, 2), (2, 0), (4, 3), (2, 1))):
        x = 34 + i * 66
        for k in range(n): g.tabla(x, 118 - k * 25, 50, 19, (AMC, AM)[k % 2], 3, 2.4)
        for k in range(m): g.tabla(x, 152 + k * 25, 50, 19, (AZC, AZ)[k % 2], 3, 2.4)
        if not m: g.guion(f"M{x} 154h50v44h-50Z"); g.letra(x + 25, 186, "?", 26, ROT)
    g.guarda("tecnica-mental-model")
def journey():                                                   # el recorrido con su curva de ánimo
    g = Portada(); g.tabla(24, 44, 272, 192, B, 7, 3)
    for i, c in enumerate((AZC, AMC, ROC, AMC)): g.d(f"M{26 + i * 67.5:g} 46h67.5v26h-67.5Z", c, stroke=T, stroke_width=2.6)
    for i in range(1, 4): g.guion(f"M{26 + i * 67.5:g} 78V228", 2.4)
    g.trazo("M44 128C74 90 98 96 118 132S150 214 184 204S226 98 276 104", 5, AZ)
    for x, y, c, b in ((60, 108, AMC, "s"), (166, 208, RO, "t"), (262, 104, AM, "s")):
        g.bola(x, y, 15, c)
        for q in (-5, 5): g.bola(x + q, y - 3, 1.8, T, 0)
        k = 5 if b == "s" else -5; g.trazo(f"M{x - 6} {y + 5}q6 {k} 12 0", 2.4)
    g.guarda("tecnica-journey")
def afinidad():
    g = Portada(); C = [(AMC, AM, AMC), (ROC, RO, ROC), (AZC, AZ, AZC)]
    for i, (a, L) in enumerate(zip((-3, 2, -2), C)):
        x = 36 + i * 90; g.tabla(x - 4, 38, 72, 30, L[1], 5, 3); g.trazo(f"M{x + 10} 53h44", 3.4)
        for k in range(3 if i != 1 else 2):
            g.o.append(f'<g transform="rotate({a * (1 + k)} {x + 30} {104 + k * 50})">'); g.tabla(x + 6, 82 + k * 50, 50, 40, L[k], 4, 2.6); g.trazo(f"M{x + 15} {97 + k * 50}h32M{x + 15} {108 + k * 50}h20", 2.6); g.o.append("</g>")
    g.o.append('<g transform="rotate(14 168 214)">'); g.tabla(142, 192, 50, 40, B, 4, 2.6); g.trazo("M151 207h32M151 218h20", 2.6); g.o.append("</g>"); g.guarda("tecnica-afinidad")
def triangula():                                                 # tres fuentes que apuntan al mismo punto
    g = Portada(); 
    g.trazo("M84 84L144 128M236 84L176 128M160 220V168", 4); g.bola(160, 142, 27, RO, 4); g.bola(160, 142, 11, B)
    g.burbuja(28, 34, 86, 48, AMC); g.renglones(42, 50, 58, 2, 12, T); g.tabla(206, 32, 86, 60, B, 5, 3)
    for x, h in ((220, 18), (240, 32), (260, 25)): g.d(f"M{x} {82 - h}h13V82h-13Z", AZ, stroke=T, stroke_width=2.4)
    g.tabla(112, 206, 96, 46, AZC, 5, 3); g.renglones(126, 222, 68, 2, 13, T); g.guarda("tecnica-triangulacion")
def foda():
    g = Portada()
    for i, (l, c) in enumerate(zip("FODA", (AZ, AM, RO, AMC))): x, y = 40 + i % 2 * 92, 36 + i // 2 * 92; g.tabla(x, y, 82, 82, c, 5, 3); g.talla(x + 41, y + 57, l, 44, B, 4)
    g.linea([(226, 128), (250, 128)]); g.dibujo("objetivo", 238, 90, 70); g.guarda("tecnica-foda-okr")

# ---------------------------------------------------------------- Las seis dimensiones
def thinking():
    g = Portada(); cara(g, 88, 160, 28, AZC); g.bola(128, 108, 5, B, 2.6); g.bola(144, 90, 8, B, 2.6); g.tabla(156, 30, 138, 100, B, 6, 3)
    g.rama([225, 184, 266], 64, 88) ; g.tabla(202, 40, 46, 24, AM, 3, 2.6); g.tabla(166, 92, 36, 24, AZC, 3, 2.6); g.tabla(248, 92, 36, 24, RO, 3, 2.6); g.trazo("M24 248H296", 5); g.guarda("dimension-product-thinking")
def oficio():
    g = Portada(); g.tabla(38, 60, 190, 168, B, 7, 3); g.trazo("M60 196C70 96 170 200 196 92", 5, AZ)
    for x, y in ((60, 196), (196, 92)): g.d(f"M{x - 8} {y - 8}h16v16h-16Z", B, stroke=T, stroke_width=3)
    g.trazo("M196 92L150 76M60 196L106 212", 2.6); g.bola(150, 76, 6, AM, 2.6); g.bola(106, 212, 6, AM, 2.6)
    g.o.append('<g transform="rotate(38 252 120)">'); g.d("M238 40H266V150L252 184L238 150Z", AM, stroke=T, stroke_width=3.4, stroke_linejoin="round"); g.d("M238 40H266V62H238Z", RO, stroke=T, stroke_width=3.4); g.d("M247 171L252 184L257 171Z", T); g.trazo("M252 64V148", 2.6); g.o.append("</g>"); g.guarda("dimension-craft")
def evidencia_d():
    g = Portada(); g.tabla(44, 36, 150, 200, B, 7, 3); g.renglones(62, 62, 112, 9, 19); g.d("M60 93h84v16h-84Z", AM); g.trazo("M62 100h78", 3); g.lupa(178, 142, 46, AZC); g.palomita(178, 144, 2); g.guarda("dimension-research")
def colabora():
    g = Portada()
    for x, c in ((62, AZC), (160, AM), (258, ROC)): cara(g, x, 164, 23, c)
    g.trazo("M22 238H298", 5); g.burbuja(28, 66, 76, 46, B); g.renglones(42, 82, 48, 2, 12, T); g.burbuja(122, 36, 88, 56, AMC); g.trazo("M142 64h48M176 52l14 12l-14 12", 4); g.burbuja(220, 66, 76, 46, B, -1); g.palomita(258, 90, 1.2); g.guarda("dimension-collaboration")
def fluidez():                                                   # una decisión se vuelve regla y la regla mueve al sistema
    g = Portada(); g.tabla(34, 48, 116, 96, B, 6, 3); g.trazo("M52 76l12 10l-12 10M74 98h22", 4); g.trazo("M52 118h70", 3, "#b9ab95"); g.linea([(158, 96), (188, 96)])
    P_ = [(246, 60), (206, 130), (286, 130), (246, 196)]; g.trazo("M246 60L206 130L246 196L286 130ZM206 130H286", 4)
    for (x, y), c in zip(P_, (AM, AZC, RO, AZ)): g.bola(x, y, 20, c)
    g.tabla(58, 180, 100, 54, AMC, 5, 3); g.palomita(82, 208, 1.1); g.trazo("M102 200h42M102 214h28", 3); g.linea([(108, 156), (108, 174)]); g.guarda("dimension-ai-fluency")
def impulso():                                                   # alguien se mira al espejo y sube
    g = Portada(); g.trazo("M20 240H84V206H142V170H200V134H262", 6); g.trazo("M206 104L272 44M246 44H272V70", 6, RO)
    cara(g, 170, 94, 18, AZC); g.tabla(34, 60, 78, 104, AMC, 6, 3); g.d("M44 70h58v84h-58Z", B, stroke=T, stroke_width=2.6); cara(g, 73, 100, 13, AZC); g.guarda("dimension-drive")

# ---------------------------------------------------------------- Documentos de un estudio
def hoja(g, x=66, y=30, w=170, h=212, c=B): g.tabla(x, y, w, h, c, 8, 3.2)
def d_plan():
    g = Portada(); hoja(g); g.dibujo("brujula", 112, 40, 78); g.renglones(86, 140, 130, 2, 14, T)
    for i, c in enumerate((AZC, AMC, ROC)): g.tabla(86 + i * 46, 176, 36, 44, c, 3, 2.6)
    g.guarda("doc-plan")
def d_brief():
    g = Portada(); hoja(g); g.trazo("M86 56h92", 6)
    for i in range(4): y = 78 + i * 38; g.d(f"M86 {y}h26v26h-26Z", (AZC, AMC, ROC, AZC)[i], stroke=T, stroke_width=2.6); g.letra(99, y + 20, str(i + 1), 18, T); g.trazo(f"M124 {y + 8}h{88 - i % 2 * 20}M124 {y + 20}h{52 + i % 2 * 16}", 3, T if i == 1 else "#b9ab95")
    g.burbuja(212, 104, 78, 50, AM, -1); g.renglones(226, 122, 50, 2, 12, T); g.guarda("doc-brief")
def d_notas():
    g = Portada(); hoja(g, 60)
    for i, c in enumerate((AM, AZ, RO, AM, AZ)): y = 56 + i * 35; g.t(80, y + 9, f"{i * 7 + 2:02d}:{(i * 23 + 14) % 60:02d}", "fuerte"); g.d(f"M126 {y}h12v12h-12Z", c, stroke=T, stroke_width=2.2); g.trazo(f"M148 {y + 6}h{66 - i % 3 * 12}", 3)
    g.o.append('<g transform="rotate(34 246 150)">'); g.d("M236 70H258V188L247 214L236 188Z", AMC, stroke=T, stroke_width=3.2, stroke_linejoin="round"); g.d("M243 204L247 214L251 204Z", T); g.trazo("M247 80V186", 2.4); g.o.append("</g>"); g.guarda("doc-notas")
def d_estrategia():                                              # cuatro pasos que van reduciendo el montón
    g = Portada()
    for i, (n, c) in enumerate(((7, "#d9cfbc"), (5, AZ), (3, AM), (1, RO))):
        y = 40 + i * 54; w = 236 - i * 56; g.tabla(160 - w / 2, y, w, 40, B, 5, 3)
        for k in range(n): g.bola(160 + (k - (n - 1) / 2) * 29, y + 20, 8, c, 2.4)
        if i < 3: g.trazo(f"M160 {y + 44}v6", 3)
    g.guarda("doc-estrategia")
def d_reporte():
    g = Portada(); hoja(g, 52); g.trazo("M72 56h100", 6)
    for i, c in enumerate(("p", "p", "t", "p")): y = 86 + i * 34; (g.palomita if c == "p" else g.tache)(84, y, .95); g.trazo(f"M106 {y - 4}h{92 - i % 2 * 22}M106 {y + 8}h{54 + i % 2 * 14}", 3, "#b9ab95")
    g.tabla(232, 92, 58, 128, T, 5, 3)
    for y, c in ((114, RO), (156, AM), (198, "#7fa86a")): g.bola(261, y, 15, c, 2.6)
    g.guarda("doc-reporte")

# ---------------------------------------------------------------- Las cuatro etapas de la entrevista
def e_screening():
    g = Portada(); g.tabla(38, 40, 244, 156, B, 7, 3); g.trazo("M160 42V194", 2.6); cara(g, 99, 106, 24, AMC); cara(g, 221, 106, 24, AZC); g.trazo("M20 222H300", 7); g.trazo("M136 210H184", 5); g.guarda("etapa-screening")
def e_portafolio():
    g = Portada(); g.tabla(30, 78, 130, 150, AZC, 7, 3); g.tabla(160, 78, 130, 150, B, 7, 3); g.d("M46 96h98v62h-98Z", B, stroke=T, stroke_width=2.6); g.trazo("M50 154L78 122L98 142L116 114L140 154", 3); g.bola(64, 112, 7, AM, 2.4); g.renglones(46, 178, 96, 3, 14, T); g.renglones(178, 102, 94, 4, 15); g.d("M178 164h94v44h-94Z", RO, stroke=T, stroke_width=2.6)
    g.burbuja(180, 22, 92, 40, AM, -1); g.letra(226, 52, "¿por qué?", 13.5, T); g.guarda("etapa-portafolio")
def e_reto():
    g = Portada(); g.tabla(34, 40, 190, 134, B, 7, 3); g.trazo("M54 74h50v36h-50ZM104 92h34M138 74h50v36h-50ZM163 110v22h-60v-14", 3.4); g.trazo("M58 152h90", 3, "#b9ab95"); g.trazo("M70 180L52 246M188 180L206 246", 5); g.bola(252, 190, 38, AMC, 3.6); g.trazo("M252 164V190L272 202", 4.4); g.trazo("M244 146h16", 7); g.guarda("etapa-reto")
def e_valores():
    g = Portada(); g.trazo("M20 240H300", 5); cara(g, 78, 166, 24, AMC); cara(g, 162, 166, 24, AZC); cara(g, 246, 166, 24, ROC)
    g.d("M162 116C112 82 126 46 146 50C157 52 162 62 162 66C162 62 167 52 178 50C198 46 212 82 162 116Z", RO, stroke=T, stroke_width=3.4, stroke_linejoin="round"); g.guarda("etapa-valores")

# ---------------------------------------------------------------- Los siete principios de Diseño
def significado():                                               # la pantalla fea que resuelve y la bonita que no
    g = Portada(); g.tabla(26, 54, 124, 150, B, 6, 3); g.renglones(42, 78, 92, 4, 17, "#b9ab95", 5); g.tabla(42, 158, 60, 26, M, 3, 2.4); g.palomita(134, 200, 2)
    g.tabla(176, 54, 124, 150, ROC, 6, 3); g.bola(238, 104, 26, AM); g.d("M190 160Q214 136 238 158T286 150V190H190Z", AZ, stroke=T, stroke_width=2.6); g.tache(286, 200, 2); g.guarda("principio-significado")
def haciendo():                                                  # un prototipo en la mano y tres personas que lo probaron
    g = Portada(); g.tabla(112, 22, 96, 120, AZC, 6, 3); g.trazo("M112 46H208", 2.6); g.renglones(126, 62, 66, 2, 12); g.tabla(126, 94, 68, 28, AM, 4, 2.6); g.d("M176 110L204 128L191 131L199 147L191 151L183 135L175 142Z", B, stroke=T, stroke_width=2.6, stroke_linejoin="round")
    for x, c in ((62, AMC), (160, ROC), (258, AZC)): cara(g, x, 192, 19, c); g.palomita(x + 32, 172, .95)
    g.trazo("M16 252H304", 5); g.guarda("principio-haciendo")
def friccion():                                                  # tres que discuten, y una que trabaja con la puerta cerrada
    g = Portada(); g.burbuja(20, 40, 58, 40, AM); g.burbuja(88, 24, 62, 46, B, -1); g.renglones(32, 54, 34, 2, 11, T); g.renglones(100, 40, 38, 2, 11, T)
    for x, c in ((42, AZC), (92, AMC), (140, ROC)): cara(g, x, 144, 17, c)
    g.trazo("M20 198H166", 5); g.guion("M184 30V246"); g.tabla(204, 58, 96, 176, AZ, 6, 3); g.tabla(218, 74, 68, 62, B, 4, 2.6); cara(g, 252, 98, 11, AMC, boca="n"); g.bola(286, 172, 5, AM, 2.4); g.guarda("principio-friccion")
def ejecucion():                                                 # una pieza bien hecha, con su regla y sus guías
    g = Portada(); g.guion("M20 60H300"); g.guion("M20 176H300"); g.guion("M78 24V232"); g.guion("M242 24V232"); g.tabla(78, 60, 164, 116, B, 7, 3.4); g.tabla(98, 80, 52, 76, RO, 4, 2.6); g.renglones(166, 90, 58, 4, 16, T, 4)
    g.tabla(40, 206, 236, 34, AM, 6, 3)
    for k in range(14): g.trazo(f"M{54 + k * 16} 207v{14 if k % 4 else 21}", 2.4)
    g.guarda("principio-ejecucion")
def restricciones():                                             # una planta que creció en la grieta de la banqueta
    g = Portada(); g.tabla(18, 196, 284, 52, M, 7, 3); g.d("M146 196L158 214L150 226L164 248H172L164 226L172 212L170 196Z", T); g.trazo("M158 204C156 160 166 130 158 78", 6, T); g.trazo("M158 204C156 160 166 130 158 78", 2.4, AZ)
    for x, y, d, c in ((158, 150, -1, AZC), (160, 124, 1, AZ), (160, 176, 1, AZC)): g.d(f"M{x} {y}C{x + d * 20} {y - 34} {x + d * 58} {y - 30} {x + d * 70} {y - 20}C{x + d * 54} {y + 8} {x + d * 24} {y + 12} {x} {y}Z", c, stroke=T, stroke_width=3, stroke_linejoin="round")
    for a in range(6): g.o.append(f'<ellipse cx="158" cy="48" rx="11" ry="19" transform="rotate({a * 60} 158 68)" fill="{RO if a % 2 else ROC}" stroke="{T}" stroke-width="3"/>')
    g.bola(158, 68, 11, AM); g.guarda("principio-restricciones")
def impacto():                                                   # de la pantalla a lo que le importa al negocio
    g = Portada(); cara(g, 62, 176, 23, AZC); g.burbuja(104, 34, 190, 142, B); g.trazo("M128 56V152H274", 3.4)
    for k, (h, c) in enumerate(((26, AZC), (40, AMC), (56, AM), (78, RO))): g.tabla(140 + k * 33, 150 - h, 22, h, c, 3, 2.4)
    g.trazo("M138 108L172 96L206 78L250 52M236 50L252 50L248 66", 4); g.trazo("M16 250H132", 5); g.guarda("principio-impacto")
def brujula():                                                   # la evidencia marca el rumbo
    g = Portada(); g.sombra("M160 36A104 104 0 1 1 159.9 36Z", 8); g.bola(160, 140, 104, AM, 3.4); g.bola(160, 140, 82, B, 3)
    for a in range(12): c, q = math.cos(a * math.pi / 6), math.sin(a * math.pi / 6); r = 66 if a % 3 else 58; g.trazo(f"M{160 + c * 74:g} {140 + q * 74:g}L{160 + c * r:g} {140 + q * r:g}", 3 if a % 3 else 5)
    g.d("M204 92L172 152L148 128Z", RO, stroke=T, stroke_width=3, stroke_linejoin="round"); g.d("M116 188L172 152L148 128Z", AZ, stroke=T, stroke_width=3, stroke_linejoin="round"); g.bola(160, 140, 8, B); g.guarda("principio-evidencia")

if __name__ == "__main__":
    for f in (auditar, ost, rice, review, deuda, critique, cadena, sesion, matriz, sesgo, ciegas, git, metodos, tecnicas, workflows, biblioteca, ui,
              entrevista, etnografia, concepto, usabilidad, preferencia, tarjetas, encuestas, ab, puerta, tematico, mental, journey, afinidad, triangula, foda, thinking, oficio, evidencia_d, colabora, fluidez, impulso, d_plan, d_brief, d_notas, d_estrategia, d_reporte, e_screening, e_portafolio, e_reto, e_valores,
              significado, haciendo, friccion, ejecucion, restricciones, impacto, brujula): f()
    print(len(os.listdir(os.path.join(RAIZ, "portadas"))), "portadas")
