"""Dibuja el logo en todas sus versiones, en assets/ y en assets/logo/ (SVG).

Uso:  python3 herramientas/logo.py

logo.svg        el que usa el sitio en la barra y en la pestaña del navegador: línea más gruesa y sin detalles.
                También se escribe en index.html, que lo lleva adentro
logo/taco.svg   el logo completo, para tamaños de 64 px o más
logo/sello.svg  el logo servido en la mesa, con las sillas alrededor. Para fotos de perfil y cierres
logo/con-nombre.svg, en-linea.svg y apilado.svg   el logo con el nombre al lado, en un renglón o debajo.
                Las letras van en trazo y con la línea alrededor, así que sirven sobre claro, oscuro y color
"""
import math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from piezas import Piezas, ovalo, caja, curva, mide_letras, trazo_letras, COLOR, T
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")

def guarda(f, archivo, caja, titulo="Cabeza, Tripa y Corazón"):
    ruta = os.path.join(RAIZ, archivo); os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, "w", encoding="utf8") as h: h.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{caja}" role="img" aria-label="{titulo}">\n' + "\n".join(f.o) + "\n</svg>\n")

def sello(f, sillas=9):
    """La mesa redonda vista desde arriba: el taco al centro y las sillas alrededor, de los colores de las tres partes."""
    for i in range(sillas):
        with f.en(0, 0, 1, i * 360 / sillas):
            c = ("azul", "ambar", "rosa")[i % 3]; f.tubo("M-23 -127Q0 -138 23 -127", 10, c, (.1, .5)); f.pieza(caja(-20, -122, 40, 44, 10), c, luz=0, sombra=0); f.linea("M-9 -112H9", f.g * .9, punta="round")
    borde = [((97 + 5 * (j % 2)) * math.cos(j * math.pi / 27), (97 + 5 * (j % 2)) * math.sin(j * math.pi / 27)) for j in range(54)]
    f.pieza(curva(borde), "crema", luz=0, sombra={"largo": .34, "g": f.g * 1.8}); f.pieza(ovalo(82), "turquesa", luz=0, sombra=0); f.pieza(ovalo(70), "papel", luz=0, sombra={"lado": 225, "largo": .4, "g": f.g * 1.2})
    for j in range(27): a = (j + .5) * 2 * math.pi / 27; f.punto(89.5 * math.cos(a), 89.5 * math.sin(a), 1.9, COLOR["rosa"][0])
    with f.en(1, -3, .94): f.taco()

NOMBRE = [[("Cabeza", "azul"), (", ", "papel"), ("Tripa", "ambar")], [("y ", "papel"), ("Corazón", "rosa")]]
def nombre(f, renglones, px, x, y, centro=False, aire=2.6):
    """El nombre en Bungee: cada parte con su color, y la línea de siempre alrededor. Regresa lo que mide de ancho."""
    m = 0
    for i, r in enumerate(renglones):
        w = sum(mide_letras(t, px, aire) for t, _ in r); X = x - w / 2 if centro else x; m = max(m, w); trazos = []
        for t, c in r: trazos.append((trazo_letras(t, px, X, y + i * px * 1.12, "start", aire), COLOR[c][0])); X += mide_letras(t, px, aire)
        f.linea("".join(d for d, _ in trazos), 2 * f.g)
        for d, c in trazos: f.mancha(d, c)
    return m

if __name__ == "__main__":
    f = Piezas(); f.g = 7; f.taco(0); guarda(f, "logo.svg", "-73 -58 146 122")
    p = os.path.join(RAIZ, "..", "index.html"); t = open(p, encoding="utf8").read()          # la barra lleva el mismo dibujo, adentro de la página
    t = re.sub(r'<svg class="marca".*?</svg>', lambda _: '<svg class="marca" aria-hidden="true" viewBox="-73 -58 146 122">' + "".join(f.o) + "</svg>", t, flags=re.S)
    with open(p, "w", encoding="utf8") as h: h.write(t)
    f = Piezas(); f.g = 4.3; f.taco(); guarda(f, "logo/taco.svg", "-73 -58 146 122")
    f = Piezas(); f.g = 4.3; sello(f); guarda(f, "logo/sello.svg", "-143 -143 286 286")
    for archivo in ("con-nombre", "en-linea", "apilado"):
        f = Piezas(); f.g = 4.3
        if archivo == "apilado":
            with f.en(0, 0, 1.25): f.taco()
            w = nombre(f, NOMBRE, 56, 0, 132, True) + 2 * f.g; caja_ = f"{-w / 2 - 6:.0f} -78 {w + 12:.0f} 288"
        else:
            f.taco(); r = NOMBRE if archivo == "con-nombre" else [NOMBRE[0] + [(" ", "papel")] + NOMBRE[1]]; w = nombre(f, r, 54, 88, -7 if len(r) > 1 else 25); caja_ = f"-73 -58 {73 + 88 + w + 8:.0f} 122"
        guarda(f, f"logo/{archivo}.svg", caja_)
