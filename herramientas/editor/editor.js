/* ===========================================================================
   editor.js: editar el wiki sobre la misma página

   Lo carga herramientas/editor/editor.py, solo en tu computadora. El sitio
   publicado no lo usa.

   Cómo funciona. Antes de que app.js pinte una página, cada texto recibe una
   etiqueta (data-ed) que dice en qué parte de su archivo está. Al guardar se
   reemplaza solo esa parte; lo demás del archivo queda igual. Si un texto no
   se puede escribir en Markdown tal como se ve, no se guarda y se avisa.

   De app.js necesita cuatro cosas: que lea content/ con fetch, que convierta
   el Markdown con marked.parse, que vuelva a pintar con el evento hashchange
   y que marque #content con aria-busy mientras lo hace.
   =========================================================================== */
(function () {
  "use strict";
  const M = window.marked, OPC = { gfm: true, breaks: false };
  let llave = document.currentScript ? document.currentScript.dataset.llave : "";
  const $ = (s, c) => (c || document).querySelector(s);
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const crea = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };
  const sinCola = (s) => s.replace(/\s+$/, "");

  /* =========================================================================
     1. Dónde está cada texto dentro de su archivo
     ========================================================================= */

  /* Unidad: { n, tipo: p | h | li | celda | codigo | html, a, b, crudo, pref, blq }
     «a» y «b» son posiciones en el archivo. «pref» es lo que lleva cada renglón
     nuevo dentro de una lista o una cita. */
  function ubica(src) {
    const tokens = M.lexer(src, OPC), doc = { src, tokens, bloques: [], unidades: [], listas: [], tablas: [] };
    const nueva = (u) => {
      const real = src.slice(u.a, u.b).split("\n"), dice = u.crudo.split("\n");
      u.prefs = real.map((x, i) => x.slice(0, Math.max(0, x.length - (dice[i] || "").length)));      // lo que cada renglón lleva antes
      u.n = doc.unidades.length;
      doc.unidades.push(u);
      return u;
    };

    // Adentro de una lista o una cita, cada renglón es el mismo del archivo sin lo que lleva antes
    function adentro(v, desde, crudo, texto) {
      const fuera = crudo.split("\n"), dentro = texto.split("\n"), ini = [], abs = [], quita = [];
      let a = desde, b = 0;
      for (let i = 0; i < dentro.length; i++) {
        if (fuera[i] == null || !fuera[i].endsWith(dentro[i])) return null;
        quita.push(fuera[i].slice(0, fuera[i].length - dentro[i].length));
        ini.push(b); abs.push(v.abs(a) + quita[i].length);
        a += fuera[i].length + 1; b += dentro[i].length + 1;
      }
      const otro = quita.find((q, i) => i && dentro[i].trim());
      return { texto, quita, pref: v.pref + (otro != null ? otro : /^\s*>/.test(quita[0]) ? quita[0] : " ".repeat(quita[0].replace(/\[[ xX]\] +$/, "").length)),
        abs: (i) => { let r = ini.length - 1; while (r && ini[r] > i) r--; return abs[r] + i - ini[r]; } };
    }

    // Recorre lo que hay adentro de una cita o de un punto de lista
    function hijos(ts, d, blq, desde) {
      let c = desde || 0;
      ts.forEach((x) => {
        if (x.type === "space") return;
        const busca = x.type === "text" ? x.text : sinCola(x.raw);
        let i = d.texto.indexOf(busca, c);
        if (i < 0) i = d.texto.indexOf(busca.split("\n")[0], c);
        if (i < 0) return;
        recorre(x, d, i, blq);
        c = i + busca.length;
      });
    }

    function recorre(t, v, pos, blq) {
      if (t.type === "paragraph" || t.type === "heading") {
        const i = v.texto.indexOf(t.text, pos);
        if (i < 0 || (t.type === "paragraph" && t.tokens.every((x) => x.type === "image" || !x.raw.trim()))) return;
        t.ed = nueva({ tipo: t.type === "heading" ? "h" : "p", nivel: t.depth, a: v.abs(i), b: v.abs(i + t.text.length), crudo: t.text, pref: v.pref, blq }).n;
      } else if (t.type === "code") {
        const r = sinCola(t.raw);
        t.ed = nueva({ tipo: "codigo", lang: t.lang || "", a: v.abs(pos), b: v.abs(pos + r.length), crudo: r, pref: v.pref, blq }).n;
      } else if (t.type === "blockquote") {
        const d = adentro(v, pos, t.raw, t.text);
        if (d) hijos(t.tokens, d, blq);
      } else if (t.type === "list") {
        const lista = { orden: t.ordered, uno: Number(t.start) || 1, items: [], blq, n: doc.listas.length };
        doc.listas.push(lista);
        let p = pos;
        t.items.forEach((it) => {
          const r = sinCola(it.raw), d = adentro(v, p, r, sinCola(it.text)), sangria = r.length - r.trimStart().length;
          const item = { a: v.abs(p + sangria), b: v.abs(p + r.length), marca: /^\s*(\S+\s*)/.exec(r)[1], tarea: it.task };
          lista.items.push(item);
          if (d) {
            const propio = it.tokens.find((x) => x.type !== "space");
            const texto = propio && /^(text|paragraph)$/.test(propio.type) ? propio.text : null;
            const i = texto == null ? -1 : d.texto.indexOf(texto);
            if (i >= 0 || !d.texto.trim()) {
              const u = nueva({ tipo: "li", a: d.abs(Math.max(i, 0)), b: d.abs(Math.max(i, 0) + (texto || "").length), crudo: texto || "", pref: d.pref, blq, lista, k: lista.items.length - 1 });
              it.ed = u.n;
              item.solo = it.tokens.filter((x) => x.type !== "space").length <= 1;
            }
            hijos(it.tokens.filter((x) => x !== propio || texto == null), d, blq, i >= 0 ? i + texto.length : 0);
          }
          p += it.raw.length;
        });
      } else if (t.type === "table") {
        const tabla = { filas: [], blq, n: doc.tablas.length, cols: t.header.length };
        doc.tablas.push(tabla);
        let p = pos;
        sinCola(t.raw).split("\n").forEach((l, r) => {
          const fila = { a: v.abs(p), b: v.abs(p + l.length), texto: l };
          tabla.filas.push(fila);
          if (r !== 1) celdas(l).forEach(([x, y], c) => {
            const cel = r ? (t.rows[r - 2] || [])[c] : t.header[c], corte = l.slice(x, y);
            if (!cel || corte.trim().replace(/\\\|/g, "|") !== cel.text) return;
            const ini = corte.trim() ? x + corte.length - corte.trimStart().length : x, fin = corte.trim() ? ini + corte.trim().length : y;
            cel.ed = nueva({ tipo: "celda", a: v.abs(p + ini), b: v.abs(p + fin), vacia: !corte.trim(), crudo: cel.text, pref: "", blq, tabla, r, c }).n;
          });
          p += l.length + 1;
        });
      }
    }

    let o = 0;
    tokens.forEach((t) => {
      const a = o;
      o += t.raw.length;
      if (t.type === "space") return;
      const blq = { a, b: a + sinCola(t.raw).length, tipo: t.type, nivel: t.depth, n: doc.bloques.length };
      doc.bloques.push(blq);
      recorre(t, { texto: src, abs: (i) => i, pref: "" }, a, blq);
    });
    return doc;
  }

  // Un texto de varios renglones, con lo que cada uno lleva antes en el archivo
  function enSuLugar(md, u) {
    const l = md.split("\n"), igual = u.prefs && l.length === u.prefs.length;
    return l.map((x, i) => i ? (igual ? u.prefs[i] : u.pref) + x : x).join("\n");
  }

  // Cortes de un renglón de tabla: de barra a barra, sin contar las que llevan «\» antes
  function celdas(l) {
    const cortes = [], partes = [];
    for (let i = 0; i < l.length; i++) if (l[i] === "|") { let k = i, n = 0; while (l[--k] === "\\") n++; if (n % 2 === 0) cortes.push(i); }
    let ini = 0;
    [...cortes, l.length].forEach((x) => { partes.push([ini, x]); ini = x + 1; });
    const vacia = (p) => p && !l.slice(...p).trim();
    if (vacia(partes[0])) partes.shift();
    if (vacia(partes[partes.length - 1])) partes.pop();
    return partes;
  }

  /* La portada es HTML: se ubican los pedazos de texto y nada más se cambian esos */
  const FRASE = /^(a|b|strong|em|i|span|br|code|small|sup|sub|mark|abbr|kbd|time|s|u)$/, SOLA = /^(br|img|input|hr|meta|link|source|wbr)$/;
  function ubicaHTML(src) {
    const raiz = { tag: "#", hijos: [], frase: false }, pila = [raiz], re = /<!--[\s\S]*?-->|<(\/?)([a-zA-Z][\w-]*)((?:"[^"]*"|'[^']*'|[^'">])*)>/g;
    let en = 0, m;
    const texto = (a, b) => { if (b > a) pila[pila.length - 1].hijos.push({ a, b, vacio: !src.slice(a, b).trim() }); };
    while ((m = re.exec(src))) {
      texto(en, m.index);
      en = re.lastIndex;
      if (m[0].startsWith("<!--")) continue;
      const tag = m[2].toLowerCase(), papa = pila[pila.length - 1];
      if (tag === "svg" && !m[1]) { const f = src.indexOf("</svg>", en); re.lastIndex = en = f + 6; papa.hijos.push({ tag, hijos: [], opaco: true }); continue; }
      if (m[1]) { while (pila.length > 1 && pila.pop().tag !== tag); continue; }
      const nodo = { tag, hijos: [], marca: m.index + 1 + m[2].length };
      papa.hijos.push(nodo);
      if (!SOLA.test(tag) && !/\/$/.test(m[3])) pila.push(nodo);
    }
    const doc = { src, html: true, unidades: [] };
    const frases = (n) => n.hijos.every((h) => h.a != null || (FRASE.test(h.tag) && !h.opaco && frases(h)));
    const textos = (n) => n.hijos.flatMap((h) => h.a != null ? [h] : textos(h));
    (function baja(n) {
      n.hijos.forEach((h) => {
        if (h.a != null || h.opaco) return;
        const propio = h.hijos.some((x) => x.a != null && !x.vacio);
        if (propio && frases(h)) { const u = { n: doc.unidades.length, tipo: "html", marca: h.marca, textos: textos(h) }; u.a = u.textos[0].a; u.b = u.textos[u.textos.length - 1].b; u.crudo = src.slice(u.a, u.b); doc.unidades.push(u); }
        else baja(h);
      });
    })(raiz);
    return doc;
  }

  /* =========================================================================
     2. De Markdown a página y de regreso
     ========================================================================= */

  // Guarda cómo estaba escrito lo que se puede escribir de dos maneras, para no cambiarlo sin querer
  function notacion(r) {
    const con = (f, dato) => { const antes = r[f]; r[f] = function (t) { const d = dato(t), h = antes.call(this, t); return d ? h.replace(/^<[a-z]+/, (x) => x + " " + d[0] + '="' + esc(d[1]) + '"') : h; }; };
    con("strong", (t) => t.raw.startsWith("__") && ["data-m", "__"]);
    con("em", (t) => t.raw.startsWith("_") && ["data-m", "_"]);
    con("codespan", (t) => t.raw.startsWith("``") && ["data-m", "``"]);
    con("br", (t) => t.raw !== "<br>" && ["data-m", t.raw]);
    con("link", (t) => { const i = t.raw.lastIndexOf("]("); return t.raw[0] === "[" && i > 0 ? ["data-d", t.raw.slice(i + 2, -1)] : ["data-m", t.raw]; });
    const texto = r.text;
    r.text = function (t) { return t.type === "escape" ? '<span data-m="' + esc(t.raw) + '">' + texto.call(this, t) + "</span>" : texto.call(this, t); };
  }
  function pinta(doc, k) {
    const r = new M.Renderer(OPC);
    ["paragraph", "heading", "listitem", "tablecell", "code"].forEach((f) => {
      const antes = r[f];
      r[f] = function (t) { const h = antes.call(this, t); return t.ed == null ? h : h.replace(/^(\s*<[a-z0-9]+)/i, '$1 data-ed="' + k + ":" + t.ed + '"'); };
    });
    notacion(r);
    return M.parser(doc.tokens, { ...OPC, renderer: r });
  }
  function enLinea(md) {
    const r = new M.Renderer(OPC);
    notacion(r);
    return M.parseInline(md, { ...OPC, renderer: r });
  }

  // Junta lo que el navegador parte al escribir: dos negritas seguidas, espacios duros, vacíos
  function ordena(raiz) {
    raiz.normalize();
    raiz.querySelectorAll("b, strong, i, em, a, code, s, del").forEach((n) => {
      if (!n.isConnected && !raiz.contains(n)) return;
      if (!n.textContent && !n.querySelector("br, img")) return n.remove();
      let s = n.nextSibling;
      while (s && s.nodeType === 1 && s.tagName === n.tagName && !/^(A|CODE)$/.test(n.tagName)) { n.append(...s.childNodes); s.remove(); s = n.nextSibling; }
    });
    raiz.normalize();
  }
  function aMarkdown(raiz, cuida, etiquetas) {
    let s = "";
    raiz.childNodes.forEach((c) => {
      if (c.nodeType === 3) { const t = c.data.replace(/\u00a0/g, " ").replace(/\u200b/g, ""); s += cuida ? t.replace(/[\\`*_[\]<>~]/g, "\\$&") : t; return; }
      if (c.nodeType !== 1 || c.tagName === "INPUT") return;
      const tag = c.tagName, m = c.dataset.m;
      if (tag === "BR") { s += m || "<br>"; return; }
      if (tag === "IMG") { s += "![" + c.alt + "](" + c.getAttribute("src") + ")"; return; }
      if (tag === "CODE") { const t = c.textContent, q = m || (t.includes("`") ? "``" : "`"), e = /^`|`$/.test(t) ? " " : ""; s += t ? q + e + t + e + q : ""; return; }
      if (tag === "SPAN" && m) { s += c.textContent === m.slice(1) ? m : c.textContent; return; }
      const d = aMarkdown(c, cuida, etiquetas), [, x, y, z] = /^(\s*)([\s\S]*?)(\s*)$/.exec(d);
      const par = { STRONG: "**", B: "**", EM: "*", I: "*", DEL: "~~", S: "~~", STRIKE: "~~" }[tag];
      if (par) { const h = { STRONG: "strong", B: "strong", EM: "em", I: "em" }[tag], q = m || par; s += !y ? d : etiquetas && h ? x + "<" + h + ">" + y + "</" + h + ">" + z : x + q + y + q + z; return; }
      if (tag === "A") { const a = c.dataset.d || c.getAttribute("href") || ""; s += !y ? d : m && c.textContent === new DOMParser().parseFromString(M.parseInline(m, OPC), "text/html").body.textContent ? m : x + "[" + y + "](" + a + ")" + z; return; }
      s += d;
    });
    return s;
  }
  // La misma cosa dicha igual, para comparar lo que se ve con lo que se va a guardar
  function parejo(html) {
    const d = crea("div", null, html);
    d.querySelectorAll("input").forEach((n) => n.remove());
    d.querySelectorAll("span, font").forEach((n) => n.replaceWith(...n.childNodes));
    d.querySelectorAll("*").forEach((n) => {
      const tag = { B: "strong", I: "em", S: "del", STRIKE: "del" }[n.tagName] || n.tagName.toLowerCase(), e = document.createElement(tag);
      if (tag === "a") { let h = n.getAttribute("href") || ""; try { h = decodeURI(h); } catch (x) { /* tal cual */ } e.setAttribute("href", h); }
      e.append(...n.childNodes);
      n.replaceWith(e);
    });
    ordena(d);
    return d.innerHTML.replace(/&nbsp;|\s+/g, " ").replace(/ ?<br> ?/g, "<br>").replace(/\s+(<\/(?:strong|em|del|a)>)/g, "$1 ").replace(/(<(?:strong|em|del|a[^>]*)>)\s+/g, " $1").replace(/\s+/g, " ").trim();
  }
  /* Lo que se escribió, en Markdown. Devuelve null si no hay manera de que se vea igual */
  function escrito(raiz, u) {
    const copia = raiz.cloneNode(true);
    while (copia.lastChild && (copia.lastChild.nodeName === "BR" || (copia.lastChild.nodeType === 3 && !copia.lastChild.data.trim()))) copia.lastChild.remove();
    ordena(copia);
    let visto = parejo(copia.innerHTML);
    // Quien escribe **negritas** o [un enlace](#/pagina) a mano quiere eso, y no los signos
    const suelto = (function hojas(n) { return [...n.childNodes].map((x) => x.nodeType === 3 ? x.data : /^(CODE|A)$/.test(x.tagName) || (x.dataset && x.dataset.m) ? "" : hojas(x)).join(""); })(copia);
    const aMano = /\*\*[^\s*]([^*\n]*[^\s*])?\*\*|\[[^\][\n]+\]\((https?:|mailto:|#\/)[^)\s]*\)|`[^`\n]+`|(^|[^\w*])\*[^\s*][^*\n]*[^\s*]\*(?![\w*])|(^|[^\w])_[^\s_][^_\n]*[^\s_]_(?!\w)/.test(suelto);
    for (const [cuida, etiquetas] of [[false, false], [true, false], [false, true], [true, true]]) {
      let md = aMarkdown(copia, cuida, etiquetas).trim();
      if (u.tipo === "h" || u.tipo === "celda") md = md.replace(/\s*\n\s*/g, " ");
      if (aMano && !cuida && !etiquetas) visto = parejo(enLinea(md));
      if (parejo(enLinea(md)) !== visto) continue;
      if (!md) return "";
      const partes = M.lexer(u.tipo === "li" ? "- " + md : md, OPC).filter((t) => t.type !== "space"), t = partes[0];
      if (u.tipo === "p" && !(partes.length === 1 && t.type === "paragraph")) {
        if (/^(list|heading|blockquote|hr)$/.test(t.type) || /\n\s*\n/.test(md)) return md;       // «- », «## » o «> » al principio cambian el tipo de bloque
        md = "\\" + md;
        if (parejo(enLinea(md)) !== visto) continue;
      }
      if (u.tipo === "li" && !(partes.length === 1 && t.items.length === 1 && t.items[0].tokens.length === 1 && t.items[0].tokens[0].type === "text")) {
        md = /^\d+[.)]/.test(md) ? md.replace(/^(\d+)/, "$1\\") : "\\" + md;
        if (parejo(enLinea(md)) !== visto) continue;
      }
      return md;
    }
    return null;
  }

  if (typeof window.PRUEBA_EDITOR === "function") return window.PRUEBA_EDITOR({ ubica, ubicaHTML, enLinea, escrito, pinta, celdas });

  /* =========================================================================
     3. Se mete antes de que app.js pinte
     ========================================================================= */
  const docs = [], rutaDe = new Map();
  const pide = window.fetch.bind(window);
  window.fetch = async (u, o) => {
    const r = await pide(u, o), m = typeof u === "string" && /^content\/(.+)\.(md|html)$/.exec(u);
    if (!m || !r.ok) return r;
    let t = await r.text();
    rutaDe.set(t, u);
    if (m[2] === "html") {
      const doc = Object.assign(ubicaHTML(t), { ruta: u }), k = docs.push(doc) - 1;
      [...doc.unidades].reverse().forEach((x) => { t = t.slice(0, x.marca) + ' data-ed="' + k + ":" + x.n + '"' + t.slice(x.marca); });
    }
    return new Response(t, { status: 200 });
  };
  window.marked = { ...M, parse(src, o) {
    const ruta = rutaDe.get(src);
    if (!ruta) return M.parse(src, o);
    const doc = Object.assign(ubica(src), { ruta }), k = docs.push(doc) - 1;
    return pinta(doc, k);
  } };

  const api = async (que, cuerpo) => {
    const manda = () => pide("/_editor/" + que, { method: cuerpo ? "POST" : "GET", headers: { "X-Llave": llave, ...(cuerpo && { "Content-Type": "application/json" }) }, body: cuerpo && JSON.stringify(cuerpo) });
    let r = await manda();
    if (r.status === 403) {                        // el editor se volvió a abrir: la página toma la llave nueva
      const nueva = /data-llave="([^"]+)"/.exec(await (await pide("/", { cache: "no-store" })).text());
      if (nueva) { llave = nueva[1]; r = await manda(); }
    }
    const d = await r.json().catch(() => ({}));
    if (r.status === 409 && d.actual != null) return d;
    if (!r.ok) throw Object.assign(new Error(d.error || "No se pudo completar"), { mio: !!d.error });
    return d;
  };

  /* =========================================================================
     4. Editar
     ========================================================================= */
  let activo = true, ed = null, sucia = false, cola = Promise.resolve();
  const historia = [];
  try { activo = localStorage.getItem("editor") !== "no"; } catch (e) { /* sin almacenamiento */ }
  const enCola = (f) => (cola = cola.then(f, f));
  const main = () => $("#content");
  const titulo = (ruta) => { const id = ruta.replace(/^content\/|\.\w+$/g, ""); let t = id; (function w(l) { l.forEach((n) => { if (n.id === id) t = n.title; if (n.children) w(n.children); }); })(window.WIKI.tree); return t; };
  const de = (el) => { const [k, n] = el.dataset.ed.split(":"); return { k: +k, u: docs[k] && docs[k].unidades[n] }; };
  const elemento = (k, n) => $('#content [data-ed="' + k + ":" + n + '"]');

  /* Pedir a app.js que vuelva a pintar la página, y esperar a que termine */
  function repinta() {
    sucia = false;
    return new Promise((ok) => {
      const o = new MutationObserver(() => { if (!main().hasAttribute("aria-busy")) { o.disconnect(); ok(); } });
      o.observe(main(), { attributes: true, attributeFilter: ["aria-busy"] });
      setTimeout(() => { o.disconnect(); ok(); }, 4000);
      history.replaceState({ y: Math.round(scrollY) }, "");
      window.dispatchEvent(new HashChangeEvent("hashchange"));
    });
  }
  const enPantalla = () => { const e = $("#content [data-ed]"); return e ? de(e).k : -1; };

  /* Guardar: el archivo solo se escribe si sigue como estaba cuando se leyó */
  async function guarda(doc, nuevo, trozo) {
    let r = await api("guardar", { ruta: doc.ruta, antes: doc.src, despues: nuevo });
    let antes = doc.src, junto = false;
    if (r.actual != null) {                        // alguien cambió el archivo mientras tanto
      const viejo = trozo && doc.src.slice(trozo.a, trozo.b);
      if (!viejo || viejo.length < 12 || r.actual.split(viejo).length !== 2) throw Object.assign(new Error("choque"), { choque: true });
      antes = r.actual;
      nuevo = r.actual.replace(viejo, () => trozo.por);
      r = await api("guardar", { ruta: doc.ruta, antes, despues: nuevo });
      if (r.actual != null) throw Object.assign(new Error("choque"), { choque: true });
      junto = true;
    }
    historia.push({ ruta: doc.ruta, antes, despues: nuevo });
    rutaDe.set(nuevo, doc.ruta);
    avisa("Guardado en tu carpeta", true);
    cuenta();
    return { nuevo, junto };
  }

  /* Lugar del cursor, contado en letras, para volver a ponerlo si el texto se pinta otra vez */
  function letras(raiz, nodo, i) { const r = document.createRange(); r.selectNodeContents(raiz); try { r.setEnd(nodo, i); } catch (e) { return 0; } return r.toString().length; }
  function cursor(raiz, desde, hasta) {
    const lugar = (n) => { const w = document.createTreeWalker(raiz, NodeFilter.SHOW_TEXT); let t, ult = null; while ((t = w.nextNode())) { ult = t; if (n <= t.length) return [t, n]; n -= t.length; } return ult ? [ult, ult.length] : [raiz, 0]; };
    const r = document.createRange();
    r.setStart(...lugar(desde));
    r.setEnd(...lugar(hasta == null ? desde : hasta));
    const s = getSelection();
    s.removeAllRanges();
    s.addRange(r);
  }

  /* De un punto de lista solo se escribe su renglón; la lista de adentro tiene los suyos */
  function campo(el, u) {
    if (u.tipo !== "li") return el;
    const nodos = [];
    for (const c of el.childNodes) {
      if (c.nodeType === 1 && c.tagName === "P" && !nodos.some((x) => x.textContent.trim())) return c;
      if (c.nodeType === 1 && /^(UL|OL|P|PRE|TABLE|BLOCKQUOTE|DIV)$/.test(c.tagName)) break;
      if (c.nodeName === "INPUT") { nodos.length = 0; continue; }
      nodos.push(c);
    }
    const caja = crea("span", "ed-linea"), casilla = el.querySelector(":scope > input");
    if (nodos.length) nodos[0].before(caja); else if (casilla) casilla.after(caja); else el.prepend(caja);
    if (casilla) caja.before(" ");
    caja.append(...nodos);
    return caja;
  }
  const esBarra = (n) => n && n.closest && n.closest(".ed");

  function empieza(el, u, k, desde, hasta) {
    const c = campo(el, u);
    ed = { el, u, k, campo: c, antes: c.innerHTML, clase: c.className, nuevo: u.nuevo };
    if (u.tipo === "html") ed.textos = new Map((function hojas(n) { return [...n.childNodes].flatMap((x) => x.nodeType === 3 ? [x] : hojas(x)); })(c).map((x, i) => [x, i]));
    else { c.innerHTML = enLinea(u.crudo); viste(c); }
    if (c.matches(".cartel h1")) c.classList.add("rotulo", "rotulo-l");
    c.contentEditable = "true";
    c.spellcheck = true;
    c.lang = "es";
    c.classList.add("ed-campo");
    marcaPaso(null);
    c.focus({ preventScroll: true });
    cursor(c, desde == null ? c.textContent.length : desde, hasta);
    abreBarra();
  }
  // app.js le pone a cada texto su estilo; lo recién escrito recibe el mismo
  function viste(c) {
    const hereda = c.closest("h1, h2, h3, h4, h5, h6, th, .meta");
    if (!hereda) c.querySelectorAll("strong, b").forEach((n) => n.classList.add(c.closest(".lead") ? "style-body-l-semibold" : "style-body-m-semibold"));
    c.querySelectorAll("code").forEach((n) => n.classList.add("style-code"));
    c.querySelectorAll('a[href^="http"]').forEach((n) => { n.target = "_blank"; n.rel = "noopener noreferrer"; });
  }
  function suelta() {
    const e = ed;
    ed = null;
    cierraBarra();
    e.campo.removeAttribute("contenteditable");
    e.campo.removeAttribute("spellcheck");
    e.campo.classList.remove("ed-campo");
    return e;
  }
  function restaura() {
    const e = suelta();
    if (e.nuevo) return e.el.remove();
    e.campo.innerHTML = e.antes;
    e.campo.className = e.clase;
    if (e.campo.matches(".ed-linea")) e.campo.replaceWith(...e.campo.childNodes);
  }

  /* Terminar de editar. Regresa false si algo no se pudo guardar y el texto sigue abierto */
  async function cierra() {
    if (!ed) return true;
    const e = ed, doc = docs[e.k], u = e.u;
    if (u.tipo === "html") return cierraHTML(e, doc);
    if (e.el.matches(":is(.fichas, .catalogo) h3") && e.campo.querySelectorAll("a").length === 1) { const a = $("a", e.campo), todo = [...e.campo.childNodes], i = todo.indexOf(a); if (i >= 0) { a.prepend(...todo.slice(0, i)); a.append(...todo.slice(i + 1)); } }   // el nombre entero lleva al sitio
    const md = escrito(e.campo, u);
    if (md == null) { avisa("Este texto no se puede guardar como está. Quita el formato raro o usa «Markdown»."); return false; }
    if (md === u.crudo.trim() || (e.nuevo && !md)) { restaura(); return true; }
    try {
      if (!md && u.tipo !== "celda") { suelta(); await quita(e.k, u); return true; }
      const cel = u.tipo === "celda", texto = cel ? md.replace(/\\?\|/g, "\\|") : enSuLugar(md, u);
      const por = u.nuevo ? u.nuevo.antes + texto + u.nuevo.despues : cel && u.vacia ? " " + texto + " " : texto;
      let src = doc.src.slice(0, u.a) + por + doc.src.slice(u.b);
      if (u.nuevo && u.nuevo.numera) src = numera(src, u.nuevo.numera.a, u.nuevo.numera.uno);
      const { nuevo, junto } = await guarda(doc, src, u.nuevo ? null : { a: u.a, b: u.b, por });
      const otro = Object.assign(ubica(nuevo), { ruta: doc.ruta }), igual = otro.unidades[u.n];
      const mismo = !u.nuevo && !junto && otro.unidades.length === doc.unidades.length && igual && igual.a === (cel && u.vacia ? u.a + 1 : u.a) && igual.tipo === u.tipo;
      suelta();
      if (u.tipo === "h" && u.nivel === 1) avisa("Guardado. El menú lleva su propio nombre: si también cambia, pídeselo a tu agente.", true);
      if (!mismo || (u.tipo === "h" && u.nivel < 3) || e.el.closest(":is(.fichas, .catalogo)")) { await repinta(); return true; }
      docs[e.k] = otro;
      e.campo.className = e.clase;
      e.campo.innerHTML = enLinea(igual.crudo);
      viste(e.campo);
      if (e.campo.matches(".ed-linea")) e.campo.replaceWith(...e.campo.childNodes);
      sucia = true;
      return true;
    } catch (x) { return fallo(x, md); }
  }
  async function cierraHTML(e, doc) {
    const hoy = (function hojas(n) { return [...n.childNodes].flatMap((x) => x.nodeType === 3 ? [x] : hojas(x)); })(e.campo);
    const nuevos = e.u.textos.map(() => "");
    let ult = 0;
    hoy.forEach((x) => { const i = e.textos.has(x) ? e.textos.get(x) : ult; ult = i; if (nuevos[i] != null) nuevos[i] += x.data; });
    const antes = (t) => crea("textarea", null, doc.src.slice(t.a, t.b)).value;
    const cambia = e.u.textos.map((t, i) => [t, nuevos[i]]).filter(([t, n]) => n !== antes(t));
    if (!cambia.length) { restaura(); return true; }
    if (!nuevos.join("").trim()) { restaura(); avisa("Aquí el texto va junto con el diseño. Para quitarlo, pídeselo a tu agente."); return true; }
    let src = doc.src;
    cambia.reverse().forEach(([t, n]) => { src = src.slice(0, t.a) + n.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/\u00a0/g, " ") + src.slice(t.b); });
    try {
      const t = cambia[0][0], uno = cambia.length === 1 && { a: t.a, b: t.b, por: cambia[0][1] };
      const { nuevo, junto } = await guarda(doc, src, uno);
      suelta();
      if (junto) await repinta();
      else { docs[e.k] = Object.assign(ubicaHTML(nuevo), { ruta: doc.ruta }); e.campo.className = e.clase; }
      return true;
    } catch (x) { return fallo(x, e.campo.textContent); }
  }
  function fallo(x, texto) {
    if (x.choque) {
      if (ed) restaura();
      dialogo("Este texto cambió mientras lo editabas", '<p>Alguien más, seguramente un agente, cambió la misma parte del archivo. No guardé lo tuyo para no borrar lo suyo. Aquí está para que lo copies:</p><textarea class="ed-area" rows="6" readonly>' + esc(texto) + "</textarea>",
        [["Ver cómo quedó", () => repinta(), true]]);
      return true;
    }
    avisa(x.mio ? x.message : "No se guardó. El editor se cerró: vuelve a abrir «Editar el wiki» y haz clic fuera del texto para intentarlo otra vez.", false, true);
    return false;
  }

  /* ---- Agregar, quitar y mover ---- */
  async function aplica(k, src, sigue, donde) {
    const doc = docs[k];
    if (src === doc.src) return;
    await guarda(doc, src);
    await repinta();
    if (!sigue) return;
    const n = enPantalla(), u = docs[n] && docs[n].unidades.find(sigue);
    if (u) empieza(elemento(n, u.n), u, n, donde || 0);
  }
  const renglon = (src, a) => src.lastIndexOf("\n", a - 1) + 1;
  // Un renglón o un bloque se va con el espacio que lo separaba del siguiente
  function sin(src, a, b) {
    let y = b;
    while (src[y] === "\n") y++;
    if (y >= src.length) { let x = a; while (x && src[x - 1] === "\n") x--; return src.slice(0, x) + (x ? "\n" : ""); }
    return src.slice(0, a) + src.slice(y);
  }
  // Los números de una lista ordenada se vuelven a contar
  function numera(src, a, uno) {
    const doc = ubica(src), l = doc.listas.find((x) => x.orden && x.items.length && x.items[0].a <= a && x.items[x.items.length - 1].b >= a);
    if (!l) return src;
    [...l.items].reverse().forEach((it, i, todos) => { const n = uno + todos.length - 1 - i; src = src.slice(0, it.a) + it.marca.replace(/^\d+/, n) + src.slice(it.a + it.marca.length); });
    return src;
  }
  async function quita(k, u) {
    const src = docs[k].src;
    if (u.tipo === "li" && u.lista.items.length > 1) {
      const it = u.lista.items[u.k], a = renglon(src, it.a), fin = src.indexOf("\n", it.b);
      const listo = src.slice(0, a) + src.slice(fin < 0 ? src.length : fin + 1);
      return aplica(k, u.lista.orden ? numera(listo, u.lista.items[0].a, u.lista.uno) : listo);
    }
    if (u.tipo === "celda") {
      if (u.r < 2) return avisa("Ese renglón es el encabezado de la tabla.");
      const f = u.tabla.filas[u.r];
      return aplica(k, src.slice(0, renglon(src, f.a)) + src.slice(Math.min(src.length, f.b + 1)));
    }
    if (u.blq.tipo === "heading" && u.nivel === 1) return avisa("El título de la página no se puede quitar.");
    const dentro = u.tipo === "li" && renglon(src, u.lista.items[0].a) !== renglon(src, u.blq.a);       // última línea de una lista que está dentro de otra
    if (dentro) { const it = u.lista.items[0], a = renglon(src, it.a), fin = src.indexOf("\n", it.b); return aplica(k, src.slice(0, a) + src.slice(fin < 0 ? src.length : fin + 1)); }
    return aplica(k, sin(src, u.blq.a, u.blq.b));
  }
  async function mueve(k, u, paso) {
    const doc = docs[k], src = doc.src;
    const cambia = (A, B) => src.slice(0, A.a) + src.slice(B.a, B.b) + src.slice(A.b, B.a) + src.slice(A.a, A.b) + src.slice(B.b);
    let lista, i, listo;
    if (u.tipo === "li" && u.lista.items.length > 1) { lista = u.lista.items; i = u.k; }
    else if (u.tipo === "celda") { lista = u.tabla.filas.slice(2); i = u.r - 2; if (i < 0) return avisa("El encabezado de la tabla no se mueve."); }
    else { lista = doc.bloques; i = u.blq.n; if (u.nivel === 1 || (paso < 0 && lista[i - 1] && lista[i - 1].tipo === "heading" && lista[i - 1].nivel === 1)) return avisa("Ya es lo primero de la página."); }
    const j = i + paso;
    if (!lista[j]) return avisa(paso < 0 ? "Ya es lo primero." : "Ya es lo último.");
    listo = paso < 0 ? cambia(lista[j], lista[i]) : cambia(lista[i], lista[j]);
    if (u.tipo === "li" && u.lista.orden) listo = numera(listo, u.lista.items[0].a, u.lista.uno);
    const crudo = u.crudo, antes = doc.unidades.filter((x) => x.crudo === crudo && x.n < u.n).length;
    let vistos = 0;
    return aplica(k, listo, (x) => x.crudo === crudo && vistos++ >= Math.min(antes, doc.unidades.filter((y) => y.crudo === crudo).length - 1));
  }
  /* Un bloque nuevo se escribe en su lugar y llega al archivo cuando tiene texto */
  function agrega(k, u, que, texto) {
    const doc = docs[k], el = elemento(k, u.n), src = doc.src;
    if (que === "fila") {
      const f = u.tabla.filas[Math.max(u.r, 1)], a = f.b, vacia = "\n" + src.slice(renglon(src, f.a), f.a) + "|" + " |".repeat(u.tabla.cols);
      return aplica(k, src.slice(0, a) + vacia + src.slice(a), (x) => x.tipo === "celda" && x.a > a && x.vacia);
    }
    let pon, tipo, n;
    if (que === "punto") {
      const it = u.lista.items[u.k], sangria = src.slice(renglon(src, it.a), it.a), num = parseInt(it.marca, 10);
      n = { a: it.b, antes: "\n" + sangria + (u.lista.orden ? it.marca.replace(/^\d+/, num + 1) : it.marca) + (it.tarea ? "[ ] " : ""), despues: "", numera: u.lista.orden && { a: u.lista.items[0].a, uno: u.lista.uno } };
      pon = crea("li", el.className);
      if (it.tarea) pon.innerHTML = '<input type="checkbox" disabled> ';
      el.after(pon);
      tipo = "li";
    } else {
      const marca = { parrafo: "", h2: "## ", h3: "### ", lista: "- ", cita: "> " }[que];
      const fuera = u.blq;
      n = { a: fuera.b, antes: "\n\n" + marca, despues: "" };
      let papa = el;
      while (papa.parentElement && !papa.parentElement.matches(".md, .sheet")) papa = papa.parentElement;
      pon = crea({ h2: "h2", h3: "h3" }[que] || "p", { h2: "style-heading-m", h3: "style-heading-s" }[que] || "style-body-m");
      papa.after(pon);
      tipo = que[0] === "h" ? "h" : que === "lista" ? "li" : "p";
    }
    n.viene = u.n;
    const nueva = { tipo, nivel: que === "h2" ? 2 : 3, a: n.a, b: n.a, crudo: texto || "", pref: "", nuevo: n, n: -1, blq: u.blq };
    if (tipo === "li" && que === "lista") nueva.tipo = "p";
    empieza(pon, nueva, k, 0);
  }
  /* Borrar al principio de un párrafo o de un punto lo junta con el de arriba */
  async function une() {
    const { u, k, campo: c, el } = ed, doc = docs[k];
    if (u.nuevo) { const otro = doc.unidades[u.nuevo.viene]; if (c.textContent.trim()) return; restaura(); if (otro) empieza(elemento(k, otro.n), otro, k); return; }
    const p = doc.unidades[u.n - 1];
    if (!p || p.tipo !== u.tipo || p.pref !== u.pref || el.closest(":is(.fichas, .catalogo)")) return;
    const seguidos = u.tipo === "p" ? (p.blq === u.blq || doc.bloques[u.blq.n - 1] === p.blq) : u.tipo === "li" && p.lista === u.lista && p.k === u.k - 1 && u.lista.items[u.k].solo;
    if (!seguidos) return;
    const md = escrito(c, u);
    if (md == null) return;
    const largo = elemento(k, p.n).textContent.length - (p.tipo === "li" && p.lista.items[p.k].tarea ? 1 : 0);
    let listo = doc.src.slice(0, p.b) + (md && p.crudo ? " " : "") + enSuLugar(md, u) + doc.src.slice(u.b);
    if (u.tipo === "li" && u.lista.orden) listo = numera(listo, u.lista.items[0].a, u.lista.uno);
    suelta();
    try { await aplica(k, listo, (x) => x.n === p.n, largo); } catch (x) { await repinta(); fallo(x, md); }
  }
  /* Enter parte el texto en dos, como en cualquier editor */
  async function parte() {
    const { u, k, campo: c } = ed, sel = getSelection(), r = sel.getRangeAt(0);
    if (u.tipo === "celda") {
      const abajo = docs[k].unidades.find((x) => x.tabla === u.tabla && x.r > u.r && x.c === u.c);
      const a = abajo && abajo.n;
      if (await cierra() && a != null) { const x = docs[enPantalla()].unidades[a]; if (x) empieza(elemento(enPantalla(), a), x, enPantalla()); }
      return;
    }
    r.deleteContents();
    const fin = document.createRange();
    fin.selectNodeContents(c);
    fin.setStart(r.endContainer, r.endOffset);
    const resto = crea("div");
    const copia = fin.cloneContents();
    resto.append(copia);
    if (!resto.textContent.trim()) {                       // al final: uno nuevo abajo
      if (u.nuevo && !c.textContent.trim()) {            // un punto vacío termina la lista
        const li = u.tipo === "li" && docs[k].unidades[u.nuevo.viene];
        restaura();
        if (li) agrega(k, li, "parrafo");
        return;
      }
      const era = u.nuevo ? { nuevo: true, a: u.a, li: u.nuevo.antes.trim() } : { n: u.n };
      if (!(await cierra())) return;
      const kk = enPantalla(), x = era.nuevo ? docs[kk].unidades.find((y) => y.a > era.a) : docs[kk].unidades[era.n];
      if (x) agrega(kk, x, x.tipo === "li" ? "punto" : "parrafo");
      return;
    }
    if (u.nuevo || (u.tipo === "li" && !u.lista.items[u.k].solo)) return;       // con una lista adentro no se parte
    const dos = escrito(resto, { tipo: "p" });
    fin.deleteContents();
    const uno = escrito(c, { ...u, tipo: u.tipo === "h" ? "h" : u.tipo });
    if (dos == null || !uno) { restaura(); return; }
    const src = docs[k].src, raya = "\n" + sinCola(u.pref);
    let mitad = raya + "\n" + u.pref;
    if (u.tipo === "li") { const it = u.lista.items[u.k]; mitad = "\n" + src.slice(renglon(src, it.a), it.a) + it.marca + (it.tarea ? "[ ] " : ""); }
    let listo = src.slice(0, u.a) + uno.replace(/\n/g, "\n" + u.pref) + mitad + dos.replace(/\n/g, "\n" + u.pref) + src.slice(u.b);
    if (u.tipo === "li" && u.lista.orden) listo = numera(listo, u.lista.items[0].a, u.lista.uno);
    const a = u.a + uno.length;
    suelta();
    try { await aplica(k, listo, (x) => x.a > a); } catch (x) { await repinta(); fallo(x, uno + "\n\n" + dos); }
  }

  /* ---- Bloques de código, diagramas y página completa: se editan como texto ---- */
  function editaTexto(k, u) {
    const doc = docs[k], completo = !u, texto = completo ? doc.src : u.crudo;
    const d = dialogo(completo ? titulo(doc.ruta) : /mermaid/.test(u.lang) ? "Editar el diagrama" : "Editar este bloque",
      '<textarea class="ed-area' + (completo ? " ed-area-alta" : "") + '" spellcheck="true" lang="es"></textarea>',
      [["Guardar", async () => {
        const t = $("textarea", d).value;
        if (t === texto) return;
        const cuerpo = completo ? sinCola(t) + "\n" : t.replace(/\n/g, "\n" + u.pref);
        try { await guarda(doc, completo ? cuerpo : doc.src.slice(0, u.a) + cuerpo + doc.src.slice(u.b), completo ? null : { a: u.a, b: u.b, por: cuerpo }); await repinta(); }
        catch (x) { avisa(x.choque ? "La página cambió mientras la editabas. Copia tu texto, cierra y vuelve a abrirla." : x.mio ? x.message : "No se guardó. Vuelve a abrir «Editar el wiki» e inténtalo otra vez.", false, true); return false; }
      }, true]], completo ? "ed-ancho" : "");
    $("textarea", d).value = texto;
    $("textarea", d).setSelectionRange(0, 0);
    $("textarea", d).scrollTop = 0;
  }

  /* =========================================================================
     5. Barras y ventanas
     ========================================================================= */
  const barra = crea("div", "ed ed-abajo",
    '<button type="button" class="ed-editar" aria-pressed="false">Editar</button>' +
    '<span class="ed-aviso" role="status"></span>' +
    '<button type="button" class="ed-deshacer" hidden>Deshacer</button>' +
    '<button type="button" class="ed-md">Markdown</button>' +
    '<button type="button" class="ed-publicar">Publicar<b hidden></b></button>');
  const formato = crea("div", "ed ed-formato",
    '<span class="ed-solo-md"><button type="button" data-f="bold" title="Negritas (⌘B)" aria-label="Negritas"><b>B</b></button>' +
    '<button type="button" data-f="italic" title="Cursivas (⌘I)" aria-label="Cursivas"><i>I</i></button>' +
    '<button type="button" data-f="enlace" title="Enlace (⌘K)">Enlace</button>' +
    '<button type="button" data-f="codigo" title="Código" aria-label="Código"><code>&lt;/&gt;</code></button><i class="ed-raya"></i></span>' +
    '<span class="ed-solo-bloque"><button type="button" data-f="agregar" aria-haspopup="true" aria-expanded="false">Agregar abajo</button>' +
    '<button type="button" data-f="subir" title="Subir" aria-label="Subir">↑</button><button type="button" data-f="bajar" title="Bajar" aria-label="Bajar">↓</button>' +
    '<button type="button" data-f="quitar">Eliminar</button><i class="ed-raya"></i></span>' +
    '<button type="button" data-f="cancelar" title="Dejarlo como estaba (Esc)">Cancelar</button><button type="button" data-f="listo" class="ed-firme">Listo</button>' +
    '<div class="ed-menu" hidden></div>' +
    '<div class="ed-enlace" hidden><input type="text" placeholder="Pega una dirección o busca una página del wiki" aria-label="Dirección o página"><ul></ul><p><button type="button" data-e="abrir">Abrir</button><button type="button" data-e="quitar">Quitar el enlace</button></p></div>');
  formato.setAttribute("role", "toolbar");
  formato.setAttribute("aria-label", "Este texto");
  formato.hidden = true;

  let reloj;
  function avisa(texto, conDeshacer, queda) {
    clearTimeout(reloj);
    $(".ed-aviso", barra).textContent = texto;
    $(".ed-deshacer", barra).hidden = !(conDeshacer || historia.length);
    barra.classList.toggle("ed-mal", !!queda);
    if (!queda) reloj = setTimeout(() => { $(".ed-aviso", barra).textContent = ""; }, 6000);
  }
  let cambios = [];
  async function cuenta() {
    try {
      const e = await api("estado");
      cambios = e;
      const n = e.cambios.filter((c) => c.mio).length + e.pendientes.length, b = $(".ed-publicar b", barra);
      b.hidden = !n;
      b.textContent = n;
      b.title = n + (n === 1 ? " cambio sin publicar" : " cambios sin publicar");
    } catch (x) { /* se vuelve a contar al guardar */ }
  }

  function pideActivo(on) {
    activo = on;
    try { localStorage.setItem("editor", on ? "si" : "no"); } catch (e) { /* sin almacenamiento */ }
    document.documentElement.classList.toggle("ed-activo", on);
    $(".ed-editar", barra).setAttribute("aria-pressed", on);
    $(".ed-editar", barra).textContent = on ? "Editando" : "Editar";
    if (!on) marcaPaso(null);
  }
  let paso = null;
  function marcaPaso(el) { if (paso === el) return; if (paso) paso.classList.remove("ed-encima"); paso = el; if (el) el.classList.add("ed-encima"); }

  function acomoda() {
    if (!ed || formato.hidden) return;
    const r = ed.campo.getBoundingClientRect(), h = formato.offsetHeight, w = formato.offsetWidth;
    const arriba = r.top - h - 14, y = arriba > 64 ? arriba : Math.min(r.bottom + 14, innerHeight - h - 84);
    formato.style.top = Math.max(64, y) + "px";
    formato.style.left = Math.max(12, Math.min(r.left - 8, innerWidth - w - 12)) + "px";
    formato.classList.toggle("ed-debajo", arriba <= 64);
  }
  function abreBarra() {
    const { u } = ed, html = u.tipo === "html", f = (n) => $('[data-f="' + n + '"]', formato);
    $(".ed-solo-md", formato).hidden = html;
    $(".ed-solo-bloque", formato).hidden = html || !!u.nuevo;
    const cosa = u.tipo === "celda" ? (ed.el.closest(":is(.fichas, .catalogo)") ? "tarjeta" : "fila") : u.tipo === "li" ? "punto" : "";
    f("quitar").textContent = cosa ? "Eliminar " + cosa : "Eliminar";
    f("bold").hidden = f("italic").hidden = u.tipo === "h";
    f("subir").hidden = f("bajar").hidden = f("quitar").hidden = u.tipo === "h" && u.nivel === 1;
    formato.hidden = false;
    cierraMenus();
    acomoda();
  }
  function cierraMenus() { $(".ed-menu", formato).hidden = $(".ed-enlace", formato).hidden = true; $('[data-f="agregar"]', formato).setAttribute("aria-expanded", "false"); }
  function cierraBarra() { cierraMenus(); formato.hidden = true; }

  /* ---- Enlaces: una dirección o una página del wiki, buscándola por su nombre ---- */
  let marcado = null;
  const paginas = () => { const l = []; (function w(x) { x.forEach((n) => { l.push({ id: n.id, t: n.title }); if (n.children) w(n.children); }); })(window.WIKI.tree); return l; };
  const llano = (s) => s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
  const enlaceAqui = () => { const s = getSelection(); let n = s.rangeCount ? s.getRangeAt(0).commonAncestorContainer : null; n = n && (n.nodeType === 3 ? n.parentElement : n); return n && n.closest && ed && ed.campo.contains(n) ? n.closest("a") : null; };
  function abreEnlace() {
    if (!ed || ed.u.tipo === "html") return;
    const s = getSelection(), a = enlaceAqui(), caja = $(".ed-enlace", formato), en = $("input", caja);
    if (!s.rangeCount) return;
    marcado = { r: s.getRangeAt(0).cloneRange(), a };
    cierraMenus();
    caja.hidden = false;
    en.value = a ? a.dataset.d || a.getAttribute("href") : "";
    $("p", caja).hidden = !a;
    sugiere("");
    acomoda();
    en.focus();
    en.select();
  }
  function sugiere(q) {
    const ul = $(".ed-enlace ul", formato), pal = llano(q).split(/\s+/).filter(Boolean);
    const l = !pal.length || /^(https?:|mailto:|#\/)/.test(q) ? [] : paginas().filter((p) => pal.every((x) => llano(p.t + " " + p.id).includes(x))).slice(0, 6);
    ul.innerHTML = l.map((p) => '<li><button type="button" data-id="' + esc(p.id) + '">' + esc(p.t) + "<small>" + esc(p.id) + "</small></button></li>").join("");
    acomoda();
  }
  function ponEnlace(a, nombre) {
    const { r, a: viejo } = marcado || {};
    cierraMenus();
    if (!ed || !r) return;
    ed.campo.focus({ preventScroll: true });
    const s = getSelection();
    s.removeAllRanges();
    s.addRange(r);
    if (viejo) { if (a) { viejo.setAttribute("href", a); viejo.dataset.d = a; delete viejo.dataset.m; } else viejo.replaceWith(...viejo.childNodes); return; }
    if (!a) return;
    if (s.isCollapsed) { const n = crea("a", null, esc(nombre || a)); n.href = a; document.execCommand("insertHTML", false, n.outerHTML); }
    else document.execCommand("createLink", false, a);
    ed.campo.querySelectorAll("a").forEach((n) => { if (n.getAttribute("href") === a) n.dataset.d = a; });
  }

  function dialogo(nombre, cuerpo, acciones, clase) {
    const d = crea("dialog", "ed ed-dialogo " + (clase || ""), "<h2>" + esc(nombre) + '</h2><div class="ed-cuerpo">' + cuerpo + '</div><p class="ed-pie"><button type="button" data-cerrar>Cerrar</button></p>');
    const pie = $(".ed-pie", d), fin = () => { d.close(); d.remove(); };
    const cierre = $("[data-cerrar]", d), tocado = () => !!$("textarea[data-tocado]", d);
    cierre.addEventListener("click", () => { if (!tocado() || cierre.dataset.seguro) return fin(); cierre.dataset.seguro = "1"; cierre.textContent = "¿Cerrar sin guardar?"; });
    d.addEventListener("cancel", (e) => { e.preventDefault(); if (!tocado()) fin(); });
    (acciones || []).forEach(([texto, f, firme]) => {
      const b = pie.appendChild(crea("button", firme ? "ed-firme" : "", esc(texto)));
      b.type = "button";
      b.addEventListener("click", async () => { b.disabled = true; const r = await f(d, b); b.disabled = false; if (r !== false) fin(); });
    });
    document.body.append(d);
    d.addEventListener("input", (e) => { e.target.dataset.tocado = "1"; });
    d.showModal();
    return d;
  }

  /* ---- Publicar: enseña qué va a salir, revisa y espera tu clic ---- */
  function enlacesRotos(ruta, texto) {
    const ids = new Set(paginas().map((p) => p.id)), id = ruta.replace(/^content\/|\.\w+$/g, ""), mal = [];
    for (const m of texto.matchAll(/(?:\]\(|href=")#\/([^)"\s]+)[)"]/g)) if (!ids.has(m[1].replace(/:.*$/, ""))) mal.push("Un enlace lleva a una página que no existe: #/" + m[1]);
    (function w(l) { l.forEach((n) => { if (n.va && n.va[0] === id && n.va[1] && !texto.split("\n").some((x) => /^#+ /.test(x) && x.replace(/^#+ /, "").startsWith(n.va[1]))) mal.push("El menú lleva a la sección «" + n.va[1] + "», y ya no hay un título que empiece así"); if (n.children) w(n.children); }); })(window.WIKI.tree);
    return mal;
  }
  async function publica() {
    if (!(await cierra())) return;
    let e;
    try { e = await api("estado"); } catch (x) { return avisa(x.mio ? x.message : "El editor se cerró. Vuelve a abrir «Editar el wiki».", false, true); }
    if (!e.cambios.length && !e.pendientes.length) return void dialogo("Publicar", "<p>No hay cambios por publicar. Lo que ves aquí ya está en internet.</p>");
    const fila = (c) => '<li><label><input type="checkbox" value="' + esc(c.ruta) + '"' + (c.mio ? " checked" : "") + "> " + esc(titulo(c.ruta)) + '</label> <button type="button" class="ed-ver" data-ruta="' + esc(c.ruta) + '" aria-expanded="false">Qué cambió</button><div class="ed-dif" hidden></div></li>';
    const mios = e.cambios.filter((c) => c.mio), otros = e.cambios.filter((c) => !c.mio);
    const d = dialogo("Publicar",
      (mios.length ? "<p>Lo que marques se va a ver en internet:</p><ul class='ed-lista'>" + mios.map(fila).join("") + "</ul>" : "") +
      (otros.length ? "<p>También cambió, y no fue desde este editor. Márcalo solo si ya está listo:</p><ul class='ed-lista'>" + otros.map(fila).join("") + "</ul>" : "") +
      (e.pendientes.length ? "<p>Y esto ya estaba guardado y sale junto:</p><ul class='ed-lista'>" + e.pendientes.map((x) => "<li>" + esc(x) + "</li>").join("") + "</ul>" : "") +
      '<div class="ed-revision" role="status"></div>',
      [["Publicar", async (dd, b) => {
        const rutas = [...dd.querySelectorAll(".ed-lista input:checked")].map((x) => x.value);
        const nombres = rutas.map(titulo), mensaje = !rutas.length ? "" : rutas.length === 1 ? "Edita " + nombres[0] : "Edita " + rutas.length + " páginas: " + nombres.join(", ");
        b.textContent = "Publicando…";
        try {
          const r = await api("publicar", { rutas, mensaje, aceptados: !!$(".ed-acepto:checked", dd) });
          cuenta();
          dialogo("Listo", '<p>Ya está en GitHub. En uno o dos minutos se ve en <a href="' + esc(r.sitio) + '" target="_blank" rel="noopener">' + esc(r.sitio.replace(/^https:\/\//, "")) + "</a>.</p>" + (r.notas || []).map((n) => "<p>" + esc(n) + "</p>").join(""));
        } catch (x) { $(".ed-revision", dd).innerHTML = '<p class="ed-error">' + esc(x.mio ? x.message : "El editor se cerró. Vuelve a abrir «Editar el wiki».").replace(/\n/g, "<br>") + "</p>"; b.textContent = "Publicar"; cuenta(); return false; }
      }, true]]);
    $(".ed-pie [data-cerrar]", d).textContent = "Todavía no";
    const boton = $(".ed-pie .ed-firme", d), rev = $(".ed-revision", d);
    let turno = 0;
    const revisa = async () => {
      const mia = ++turno, rutas = [...d.querySelectorAll(".ed-lista input:checked")].map((x) => x.value);
      boton.disabled = true;
      rev.innerHTML = "<p>Revisando enlaces y nombres…</p>";
      try {
        const r = await api("revisar", { rutas });
        if (mia !== turno) return;
        const mal = Object.entries(r.textos).flatMap(([ruta, t]) => enlacesRotos(ruta, t).map((m) => titulo(ruta) + ". " + m));
        rev.innerHTML = (mal.length ? '<div class="ed-error"><p>Antes de publicar, arregla esto:</p><ul>' + mal.map((m) => "<li>" + esc(m) + "</li>").join("") + "</ul></div>" : "") +
          (r.nombres.length ? '<div class="ed-error"><p>Aparecen nombres de tu lista confidencial:</p><ul>' + r.nombres.map((x) => "<li>«" + esc(x.nombre) + "» en " + esc(/^content\//.test(x.ruta) ? titulo(x.ruta) : x.ruta) + "</li>").join("") + '</ul><label><input type="checkbox" class="ed-acepto"> Ya lo revisé y sí se puede publicar</label></div>' : "") +
          r.notas.map((n) => "<p>" + esc(n) + "</p>").join("") + (!mal.length && !r.nombres.length ? "<p>Los enlaces funcionan" + (r.lista ? " y no aparece ningún nombre de tu lista confidencial" : "") + ".</p>" : "");
        const listo = () => { boton.disabled = !!r.alto || !!mal.length || (!rutas.length && !e.pendientes.length) || (r.nombres.length && !$(".ed-acepto:checked", d)); };
        if (r.alto) rev.innerHTML = '<p class="ed-error">' + esc(r.alto) + "</p>";
        rev.onchange = listo;
        listo();
      } catch (x) { rev.innerHTML = '<p class="ed-error">' + esc(x.mio ? x.message : "El editor se cerró. Vuelve a abrir «Editar el wiki».") + "</p>"; }
    };
    d.addEventListener("change", (x) => { if (x.target.closest(".ed-lista")) revisa(); });
    d.addEventListener("click", async (x) => {
      const b = x.target.closest(".ed-ver");
      if (!b) return;
      const caja = b.nextElementSibling;
      caja.hidden = !caja.hidden;
      b.setAttribute("aria-expanded", !caja.hidden);
      if (caja.hidden || caja.innerHTML) return;
      try { const r = await api("diferencia?ruta=" + encodeURIComponent(b.dataset.ruta)); caja.innerHTML = r.partes.map((p) => "<p>" + p.map(([t, s]) => t === "+" ? "<ins>" + esc(s) + "</ins>" : t === "-" ? "<del>" + esc(s) + "</del>" : esc(s)).join("") + "</p>").join("") || "<p>Página nueva.</p>"; }
      catch (y) { caja.textContent = "No se pudo leer qué cambió."; }
    });
    revisa();
  }
  async function deshace() {
    if (!(await cierra())) return;
    const h = historia.pop();
    if (!h) return;
    try {
      const r = await api("guardar", { ruta: h.ruta, antes: h.despues, despues: h.antes });
      if (r.actual != null) { avisa("No se puede deshacer: el archivo ya cambió después."); return; }
      rutaDe.set(h.antes, h.ruta);
      const k = enPantalla();
      if (docs[k] && docs[k].ruta === h.ruta) await repinta();
      avisa(docs[k] && docs[k].ruta === h.ruta ? "Deshecho" : "Deshecho en «" + titulo(h.ruta) + "»");
      cuenta();
    } catch (x) { historia.push(h); avisa(x.mio ? x.message : "No se pudo deshacer. Vuelve a abrir «Editar el wiki».", false, true); }
  }

  /* =========================================================================
     6. Lo que haces con el ratón y el teclado
     ========================================================================= */
  function arranca() {
    document.body.append(formato, barra);
    pideActivo(activo);
    cuenta();

    // Un clic fuera del texto lo guarda; un clic en otro texto guarda este y abre aquel
    document.addEventListener("pointerdown", (e) => { if (ed && !esBarra(e.target) && !ed.campo.contains(e.target)) enCola(cierra); }, true);
    document.addEventListener("click", (e) => {
      if (!activo || e.button || esBarra(e.target)) return;
      if (ed && ed.campo.contains(e.target)) { if (e.target.closest("a, button")) { if (e.metaKey || e.ctrlKey) return; e.preventDefault(); e.stopPropagation(); } return; }
      if (e.metaKey || e.ctrlKey || e.target.closest(".filtros, .segmentos, .cat-copiar, .split, .contact, .tools, input")) return;
      const dibujo = e.target.closest("#content .mermaid"), el = e.target.closest("#content [data-ed]");
      if (e.target.closest("#content .grafico")) return avisa("Este gráfico se dibuja aparte. Pídele el cambio a tu agente.");
      if (dibujo) {
        const k = enPantalla(), n = [...document.querySelectorAll("#content .mermaid")].indexOf(dibujo), u = k >= 0 && docs[k].unidades.filter((x) => x.tipo === "codigo" && /mermaid/.test(x.lang))[n];
        if (u) enCola(async () => { if (await cierra()) editaTexto(k, u); });
        return;
      }
      if (!el || el.closest(".l-view")) return;
      e.preventDefault();
      e.stopPropagation();
      const { k, u } = de(el);
      if (!u) return;
      const s = getSelection(), p = document.caretRangeFromPoint ? document.caretRangeFromPoint(e.clientX, e.clientY) : (() => { const c = document.caretPositionFromPoint(e.clientX, e.clientY); if (!c) return null; const r = document.createRange(); r.setStart(c.offsetNode, c.offset); return r; })();
      let desde = null, hasta = null;
      const casilla = el.querySelector(":scope > input") ? 1 : 0;       // el espacio que sigue a la casilla no es del texto
      if (!s.isCollapsed && s.rangeCount && el.contains(s.getRangeAt(0).commonAncestorContainer)) { const r = s.getRangeAt(0); desde = letras(el, r.startContainer, r.startOffset) - casilla; hasta = letras(el, r.endContainer, r.endOffset) - casilla; }
      else if (p && el.contains(p.startContainer)) desde = letras(el, p.startContainer, p.startOffset) - casilla;
      const a = u.a, crudo = u.crudo;
      enCola(async () => {
        if (!(await cierra())) return;
        const kk = enPantalla(), doc = docs[kk];
        if (!doc) return;
        let x = kk === k && docs[k].unidades[u.n];
        if (!x || x.crudo !== crudo) { const c = doc.unidades.filter((y) => y.crudo === crudo && y.tipo === u.tipo); x = c.sort((y, z) => Math.abs(y.a - a) - Math.abs(z.a - a))[0]; }
        const donde = x && elemento(kk, x.n);
        if (!donde) return;
        if (x.tipo === "codigo") return editaTexto(kk, x);
        empieza(donde, x, kk, desde == null ? null : Math.max(0, desde), hasta);
      });
    }, true);
    document.addEventListener("pointerover", (e) => {
      if (sucia && !ed && e.target.closest && e.target.closest(".split")) enCola(repinta);       // «Copiar página» lleva lo último que se guardó
      if (!activo || ed || esBarra(e.target)) return marcaPaso(null);
      const el = e.target.closest && e.target.closest("#content [data-ed]");
      marcaPaso(el && !el.closest(".l-view") ? el : null);
    });

    document.addEventListener("keydown", (e) => {
      if (!ed || !ed.campo.contains(e.target)) {
        if (activo && !ed && (e.metaKey || e.ctrlKey) && !e.shiftKey && e.key.toLowerCase() === "z" && historia.length && !e.target.closest("input, textarea")) { e.preventDefault(); enCola(deshace); }
        return;
      }
      const manda = e.metaKey || e.ctrlKey, html = ed.u.tipo === "html", tecla = e.key.toLowerCase();
      if (e.isComposing) return;
      if (e.key === "Escape") { e.preventDefault(); e.stopPropagation(); restaura(); avisa("Se quedó como estaba"); }
      else if (e.key === "Enter" && e.shiftKey) { e.preventDefault(); if (!html && ed.u.tipo !== "h") document.execCommand("insertLineBreak"); }
      else if (e.key === "Enter") { e.preventDefault(); if (html || manda) enCola(cierra); else enCola(parte); }
      else if (e.key === "Backspace" && !html && !manda && getSelection().isCollapsed && letras(ed.campo, getSelection().anchorNode, getSelection().anchorOffset) === 0 && /^(p|li)$/.test(ed.u.tipo)) { e.preventDefault(); enCola(une); }
      else if (manda && tecla === "z" && !e.shiftKey && !html && !ed.u.nuevo && historia.length && escrito(ed.campo, ed.u) === ed.u.crudo.trim()) { e.preventDefault(); enCola(deshace); }
      else if (e.key === "Tab") { e.preventDefault(); brinca(e.shiftKey ? -1 : 1); }
      else if (manda && tecla === "k") { e.preventDefault(); e.stopPropagation(); abreEnlace(); }
      else if (manda && tecla === "s") { e.preventDefault(); enCola(cierra); }
      else if (manda && /^[biu]$/.test(tecla) && (html || tecla === "u" || ed.u.tipo === "h")) e.preventDefault();
      else if (e.key === " " && ed.campo.matches("button")) { e.preventDefault(); document.execCommand("insertText", false, " "); }
    }, true);
    document.addEventListener("keyup", (e) => { if (ed && e.key === " " && ed.campo.matches("button")) e.preventDefault(); }, true);
    document.addEventListener("input", (e) => { if (ed && ed.campo.contains(e.target)) acomoda(); });
    document.addEventListener("paste", (e) => {
      if (!ed || !ed.campo.contains(e.target)) return;
      e.preventDefault();
      const t = e.clipboardData.getData("text/plain").replace(/\r\n?/g, "\n").trim();
      document.execCommand("insertText", false, ed.u.tipo === "p" && !ed.u.nuevo && !ed.u.pref ? t.replace(/[ \t]*\n[ \t]*/g, " ") : t.replace(/\s*\n\s*/g, " "));
    }, true);
    document.addEventListener("drop", (e) => { if (ed && ed.campo.contains(e.target)) e.preventDefault(); }, true);
    async function brinca(d) {
      const { k, u } = ed, n = u.n;
      enCola(async () => {
        if (!(await cierra())) return;
        const kk = enPantalla(), doc = docs[kk];
        for (let i = (kk === k ? n : n) + d; doc && doc.unidades[i]; i += d) { const el = elemento(kk, i); if (el && el.offsetParent && doc.unidades[i].tipo !== "codigo") { el.scrollIntoView({ block: "nearest" }); return empieza(el, doc.unidades[i], kk); } }
      });
    }

    addEventListener("scroll", acomoda, { passive: true, capture: true });
    addEventListener("resize", acomoda);
    addEventListener("hashchange", () => { if (ed) enCola(async () => {
      const texto = ed && ed.campo.textContent;
      if (await cierra()) return;
      if (ed) restaura();
      dialogo("Ese texto no se guardó", '<p>Cópialo para no perderlo:</p><textarea class="ed-area" rows="6" readonly>' + esc(texto) + "</textarea>");
    }); }, true);
    addEventListener("beforeunload", (e) => { if (ed && (ed.u.nuevo ? ed.campo.textContent.trim() : ed.u.tipo === "html" ? ed.campo.innerHTML !== ed.antes : escrito(ed.campo, ed.u) !== ed.u.crudo.trim())) e.preventDefault(); });
    // Al volver a la ventana, si un agente cambió la página, se ve la versión nueva
    addEventListener("focus", () => enCola(async () => {
      const k = enPantalla();
      if (ed || k < 0 || $("dialog[open]")) return;
      try { const t = await (await pide(docs[k].ruta, { cache: "no-store" })).text(); if (t !== docs[k].src) { await repinta(); avisa("Esta página cambió en tu carpeta. Ya ves la versión nueva."); } cuenta(); } catch (x) { /* se intenta la próxima vez */ }
    }));

    /* ---- Botones ---- */
    [barra, formato].forEach((b) => b.addEventListener("mousedown", (e) => { if (!e.target.closest("input")) e.preventDefault(); }));     // para no perder lo seleccionado
    $(".ed-editar", barra).addEventListener("click", () => enCola(async () => { if (await cierra()) pideActivo(!activo); }));
    $(".ed-deshacer", barra).addEventListener("click", () => enCola(deshace));
    $(".ed-md", barra).addEventListener("click", () => enCola(async () => { if (!(await cierra())) return; const k = enPantalla(); if (k < 0) return avisa("Esta página todavía no tiene contenido."); editaTexto(k); }));
    $(".ed-publicar", barra).addEventListener("click", () => enCola(publica));
    formato.addEventListener("click", (e) => {
      const b = e.target.closest("button");
      if (!b || !ed) return;
      const { u, k } = ed, f = b.dataset.f, bloque = u.tipo === "li" ? "punto" : u.tipo === "celda" ? "fila" : null;
      const luego = (g) => enCola(async () => { const n = u.n; if (!(await cierra())) return; const kk = enPantalla(), x = docs[kk] && docs[kk].unidades[n]; if (x) try { await g(kk, x); } catch (y) { await repinta(); fallo(y, ""); } });
      if (b.dataset.id) return ponEnlace("#/" + b.dataset.id, b.firstChild.data);
      if (b.dataset.e === "quitar") return ponEnlace("");
      if (b.dataset.e === "abrir") return void window.open($(".ed-enlace input", formato).value, "_blank", "noopener");
      if (b.dataset.que) return luego((kk, x) => agrega(kk, x, b.dataset.que));
      if (f === "bold" || f === "italic") { if (u.tipo !== "h") document.execCommand(f); }
      else if (f === "codigo") { const s = getSelection(), t = s.toString(), c = s.anchorNode && s.anchorNode.parentElement.closest("code"); if (c) c.replaceWith(...c.childNodes); else if (t) document.execCommand("insertHTML", false, '<code class="style-code">' + esc(t) + "</code>"); }
      else if (f === "enlace") abreEnlace();
      else if (f === "agregar") {
        const m = $(".ed-menu", formato), abre = m.hidden, ficha = ed.el.closest(":is(.fichas, .catalogo)");
        cierraMenus();
        m.innerHTML = [...(bloque ? [[bloque, bloque === "punto" ? "Otro punto" : ficha ? "Otra tarjeta" : "Otra fila"]] : []), ["parrafo", "Párrafo"], ["h2", "Título de sección"], ["h3", "Subtítulo"], ["lista", "Lista"], ["cita", "Cita"]].map(([q, t], i) => '<button type="button" data-que="' + q + '">' + t + "</button>" + (bloque && !i ? "<hr>" : "")).join("");
        m.hidden = !abre;
        b.setAttribute("aria-expanded", abre);
      }
      else if (f === "subir") luego((kk, x) => mueve(kk, x, -1));
      else if (f === "bajar") luego((kk, x) => mueve(kk, x, 1));
      else if (f === "quitar") luego((kk, x) => quita(kk, x));
      else if (f === "cancelar") { restaura(); avisa("Se quedó como estaba"); }
      else if (f === "listo") enCola(cierra);
    });
    const en = $(".ed-enlace input", formato);
    en.addEventListener("input", () => sugiere(en.value.trim()));
    en.addEventListener("keydown", (e) => {
      if (e.key === "Escape") { e.preventDefault(); e.stopPropagation(); cierraMenus(); if (ed) ed.campo.focus({ preventScroll: true }); }
      if (e.key !== "Enter") return;
      e.preventDefault();
      const v = en.value.trim(), uno = $(".ed-enlace ul button", formato);
      if (/^(https?:|mailto:|#\/)/.test(v) || !v) ponEnlace(v);
      else if (uno) ponEnlace("#/" + uno.dataset.id, uno.firstChild.data);
      else if (/^[\w-]+(\.[\w-]+)+/.test(v)) ponEnlace("https://" + v);
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", arranca);
  else arranca();
})();
