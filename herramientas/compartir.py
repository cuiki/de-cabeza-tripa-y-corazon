#!/usr/bin/env python3
"""Dibuja la imagen que sale al compartir un enlace: una por cada parte del sitio, en los dos idiomas.
El nombre y el letrero salen de la página de verdad: si cambia el estilo o un título, se vuelve a correr.
herramientas/paginas.js decide cuál le toca a cada página.

    python3 herramientas/compartir.py        (pide playwright y pillow)
"""
import functools
import http.server
import io
import threading
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parent.parent
SALE = RAIZ / "assets" / "compartir"
ANCHO, ALTO = 1200, 630          # lo que piden LinkedIn, WhatsApp, Slack y los demás
DIBUJO = {"evidencia": "cabeza", "desarrollo": "tripa", "disciplinas": "corazon", "base-compartida": "tortilla"}
ESCENA = {"recursos": ["barra-de-salsas", 320, -41], "acerca": ["la-mesa-puesta", 300, 0]}      # dibujo, cuánto se ve y cuánto se recorre
NOMBRE = {"base-compartida": "base"}

ESTILO = """
  html, body { margin: 0; background: #111110; overflow: hidden; }
  .t-tarjeta { display: grid; grid-template-rows: 92px 1fr; width: 1200px; height: 630px; padding: 0 20px 20px; box-sizing: border-box; }
  .t-tarjeta .brand { display: flex; align-items: center; gap: 18px; padding: 0 12px; color: #f2efe8; text-decoration: none; }
  .t-tarjeta .marca { width: 74px; height: 62px; margin: 0; } .t-tarjeta .b-nombre { display: block; padding: 0; overflow: visible; }
  .t-tarjeta .b-nombre-in { transform: none !important; opacity: 1 !important; font-size: 34px; line-height: 1; }
  .t-hoja { position: relative; border-radius: 16px; overflow: hidden; background: var(--pared); }
  .t-hoja h1 { position: absolute; z-index: 1; left: 60px; bottom: 44px; margin: 0; max-width: none; color: #1a0101; white-space: nowrap; }
  .t-hoja h1 > span { display: block; } .t-hoja h1 br { display: block; }
  .t-hoja .antetitulo { font-size: 76px; line-height: 1; color: var(--pre); margin-bottom: var(--entre); } .t-hoja .rotulo { font-size: var(--letra); line-height: 1; }
  .t-dibujo { position: absolute; right: 56px; top: 34px; height: 172px; }
  .t-escena h1 { bottom: auto; top: 40px; }
  .t-fondo { position: absolute; left: 0; bottom: 0; width: 100%; height: var(--alto); overflow: hidden; } .t-fondo img { position: absolute; left: 0; top: var(--sube); width: 100%; }
  .t-portada { display: grid; place-content: center; text-align: center; }
  .t-portada .e-hero { padding: 0 !important; } .t-portada .e-hero :is(.nota, p, .l-acts) { display: none; }
  .t-portada h1 { position: static; font-size: var(--letra); } .t-portada h1 > span { display: inline-block; } .t-portada h1 br { display: inline; }
  .t-portada .e-hero h2 { margin: 48px auto 0; font-size: 42px; line-height: 1.12; }
"""
ARMA = """([dibujo, escena]) => {
  const marca = document.querySelector('.brand').cloneNode(true), hoja = document.createElement('div'), pared = document.querySelector('.cartel'), h1 = document.querySelector('#content h1');
  hoja.className = 't-hoja';
  if (pared) {
    const pre = h1.querySelector('.antetitulo'), nombre = h1.querySelector('.rotulo'), palabras = nombre.textContent.split(' ');
    hoja.style.setProperty('--pared', getComputedStyle(pared).backgroundColor);
    hoja.style.setProperty('--entre', h1.classList.contains('con-tilde') ? '20px' : '8px');
    if (pre) hoja.style.setProperty('--pre', getComputedStyle(pre).color);
    else if (palabras.length > 1) {                          // en dos renglones, lo más parejos que se pueda
      const parte = palabras.map((_, k) => [palabras.slice(0, k).join(' '), palabras.slice(k).join(' ')]).slice(1).sort((a, b) => Math.max(...a.map((x) => x.length)) - Math.max(...b.map((x) => x.length)))[0];
      nombre.replaceChildren(parte[0], document.createElement('br'), parte[1]);
    }
    hoja.append(h1);
    if (dibujo) hoja.insertAdjacentHTML('beforeend', '<img class="t-dibujo" src="assets/dibujos/simbolos/' + dibujo + '.svg" alt="">');
    if (escena) {
      const [archivo, alto, sube] = escena;
      hoja.classList.add('t-escena'); hoja.style.setProperty('--alto', alto + 'px'); hoja.style.setProperty('--sube', sube + 'px');
      hoja.insertAdjacentHTML('beforeend', '<div class="t-fondo"><img src="assets/escenas/' + archivo + '.svg" alt=""></div>');
    }
  } else {
    hoja.classList.add('t-portada', 'land');
    hoja.style.setProperty('--pared', getComputedStyle(document.body).getPropertyValue('--bg'));
    hoja.append(document.querySelector('.e-hero'));
  }
  const t = document.createElement('div');
  t.className = 't-tarjeta'; t.append(marca, hoja);
  document.body.replaceChildren(t);
  // la letra más grande que quepa
  const cabe = hoja.clientWidth - 116, alto = escena ? hoja.clientHeight - escena[1] - 62 : pared ? 262 : 260;
  for (let n = 190; n > 60; n -= 1) { hoja.style.setProperty('--letra', n + 'px'); if (h1.scrollWidth <= cabe && h1.offsetWidth <= cabe && h1.offsetHeight <= alto) break; }
}"""


class Sirve(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def main():
    SALE.mkdir(exist_ok=True)
    servidor = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Sirve, directory=str(RAIZ)))
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    sitio = "http://127.0.0.1:%d/" % servidor.server_port
    with sync_playwright() as p:
        b = p.chromium.launch()
        for parte in ("inicio", "evidencia", "desarrollo", "disciplinas", "base-compartida", "recursos", "acerca"):
            for en in (False, True):
                g = b.new_page(viewport={"width": ANCHO, "height": ALTO}, color_scheme="light", reduced_motion="reduce")
                g.goto(sitio + "#/" + ("en/" if en else "") + parte)
                g.wait_for_selector("#content h1")
                g.wait_for_function("() => document.documentElement.classList.contains('ready') && !document.querySelector('#content').hasAttribute('aria-busy')")
                g.evaluate("() => document.fonts.ready")
                g.add_style_tag(content=ESTILO)
                g.evaluate(ARMA, [DIBUJO.get(parte), ESCENA.get(parte)])
                g.evaluate("() => Promise.all([document.fonts.ready, ...[...document.images].map((i) => i.decode())])")
                g.wait_for_timeout(200)
                im = Image.open(io.BytesIO(g.screenshot())).convert("RGB").quantize(200, dither=Image.Dither.NONE)
                f = SALE / (NOMBRE.get(parte, parte) + ("-en" if en else "") + ".png")
                im.save(f, optimize=True)
                print(f.relative_to(RAIZ), im.size, f.stat().st_size // 1024, "KB")
                g.close()
        b.close()


if __name__ == "__main__":
    main()
