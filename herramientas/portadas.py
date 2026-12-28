"""Dibuja las portadas de las guías y de los recursos de craft, en assets/portadas/ (SVG).

Uso:  python3 herramientas/portadas.py

Cada portada enseña de qué trata su recurso: un árbol, una cadena, un camino con pasos. Se dibuja
sin fondo, porque el color de la pared lo pone la tarjeta. El nombre del archivo es la última
parte del id de la página: guias/rice va en rice.svg.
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

if __name__ == "__main__":
    for f in (auditar, ost, rice, review, deuda, critique, cadena, sesion, matriz, sesgo, ciegas, git, metodos, tecnicas, workflows, biblioteca, ui): f()
    print(len(os.listdir(os.path.join(RAIZ, "portadas"))), "portadas")
