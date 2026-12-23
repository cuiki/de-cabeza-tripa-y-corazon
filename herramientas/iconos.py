"""Recorta Phosphor Icons a los íconos que usa el sitio.

El juego completo pesa 230 KB; el sitio usa trece. Este programa busca las
clases ph-… en index.html y assets/app.js y escribe dos archivos:
assets/fonts/phosphor.woff2 y assets/iconos.css.

Para sumar un ícono, escribe su clase en el código y vuelve a correrlo:
  npm pack @phosphor-icons/web@2.1.1 && tar xzf phosphor-icons-web-2.1.1.tgz
  pip install fonttools brotli
  python3 herramientas/iconos.py package/src/regular
"""
import re, sys
from pathlib import Path
from fontTools import subset

raiz = Path(__file__).resolve().parent.parent
origen = Path(sys.argv[1])
codigo = "".join((raiz / f).read_text() for f in ("index.html", "assets/app.js"))
usados = sorted(set(re.findall(r"\bph-[a-z][a-z-]*", codigo)))
mapa = dict(re.findall(r'\.(ph-[a-z-]+):before\s*{\s*content:\s*"\\([0-9a-f]+)"', (origen / "style.css").read_text().replace(".ph.", ".")))
faltan = [n for n in usados if n not in mapa]
if faltan:
    sys.exit("No existen en Phosphor: " + ", ".join(faltan))

subset.main([str(origen / "Phosphor.ttf"), "--unicodes=" + ",".join(mapa[n] for n in usados), "--layout-features=",
             "--flavor=woff2", "--output-file=" + str(raiz / "assets/fonts/phosphor.woff2")])
css = """/* Phosphor Icons 2.1.1, peso regular (licencia MIT), recortado a los íconos que usa el sitio.
   Generado por herramientas/iconos.py; no se edita a mano. */
@font-face { font-family: "Phosphor"; src: url("fonts/phosphor.woff2") format("woff2"); font-display: block; }
.ph { font-family: "Phosphor"; font-style: normal; font-weight: 400; line-height: 1; -webkit-font-smoothing: antialiased; }
""" + "".join('.%s::before { content: "\\%s"; }\n' % (n, mapa[n]) for n in usados)
(raiz / "assets/iconos.css").write_text(css)
print(len(usados), "íconos")
