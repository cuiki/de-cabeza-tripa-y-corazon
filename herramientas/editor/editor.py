#!/usr/bin/env python3
"""Editor del wiki, en tu computadora.

Abre el sitio en el navegador con todo su diseño y te deja cambiar los textos
sobre la misma página. Lo que cambias se guarda en content/, en tu carpeta.
A internet solo sale lo que mandes con el botón «Publicar».

    python3 herramientas/editor/editor.py            (o doble clic en «Editar el wiki»)
    python3 herramientas/editor/editor.py --sin-abrir   no abre el navegador

No instala nada: usa el Python que ya trae la Mac con las herramientas de Git.
Solo responde a esta computadora (127.0.0.1) y no deja leer docs/ ni .git/.
"""
import datetime
import http.server
import json
import os
import re
import secrets
import shutil
import socketserver
import subprocess
import sys
import threading
import urllib.parse
import urllib.request
import webbrowser
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
SITIO = "https://cuiki.github.io/de-cabeza-tripa-y-corazon/"
PRIVADO = ("docs", "_fuentes", "CLAUDE.md")          # git los ignora: el repositorio es público
RESPALDOS = RAIZ / "docs" / "backup" / "editor"
LLAVE = secrets.token_urlsafe(24)                    # la página la recibe al abrirse; sin ella no se guarda
CANDADO = threading.Lock()
PUERTO = 8020


class Aviso(Exception):
    """Algo que la persona tiene que saber, dicho en palabras normales."""


# ------------------------------------------------------------------- git ---
def git(*args, espera=30, exige=True):
    ambiente = dict(os.environ, GIT_TERMINAL_PROMPT="0", LC_ALL="C")
    try:
        r = subprocess.run(["git", "-c", "core.quotepath=false", *args], cwd=str(RAIZ), env=ambiente,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=espera)
    except FileNotFoundError:
        raise Aviso("No encontré Git en esta computadora.")
    except subprocess.TimeoutExpired:
        raise Aviso("Git tardó demasiado en contestar. Revisa tu conexión e inténtalo otra vez.")
    salida = r.stdout.decode("utf-8", "replace")
    if exige and r.returncode:
        raise RuntimeError((r.stderr.decode("utf-8", "replace") or salida).strip())
    return salida if not r.returncode else ""


def existe(ref):
    return bool(git("rev-parse", "--verify", "--quiet", ref, exige=False).strip())


def version(ref, ruta):
    """Un archivo como estaba en esa versión; vacío si no existía."""
    return git("show", ref + ":" + ruta, exige=False) if existe(ref) else ""


def cambiados(*donde):
    """Archivos con cambios sin guardar en git: { ruta: estado }"""
    partes = git("status", "--porcelain=v1", "-z", "--untracked-files=all", "--", *donde).split("\0")
    fuera, salta = {}, False
    for p in partes:
        if salta or not p:
            salta = False
            continue
        fuera[p[3:]] = p[:2]
        salta = p[0] in "RC"
    return fuera


def pendientes():
    if not existe("origin/main"):
        return []
    return [x for x in git("log", "origin/main..HEAD", "--format=%s").splitlines() if x]


# ------------------------------------------------------- lo que se editó ---
def lista_mia():
    try:
        return set(json.loads((RESPALDOS / "editadas.json").read_text("utf-8")))
    except (OSError, ValueError):
        return set()


def anota_mia(rutas, quita=False):
    mias = lista_mia()
    mias = mias - set(rutas) if quita else mias | set(rutas)
    RESPALDOS.mkdir(parents=True, exist_ok=True)
    (RESPALDOS / "editadas.json").write_text(json.dumps(sorted(mias), ensure_ascii=False), "utf-8")


def ruta_editable(ruta):
    """Solo páginas de content/, y ninguna que se salga de la carpeta."""
    if not re.fullmatch(r"content/[\w\-/]+\.(md|html)", ruta or ""):
        raise Aviso("Ese archivo no se edita desde aquí.")
    p = (RAIZ / ruta).resolve()
    if (RAIZ / "content").resolve() not in p.parents or not p.is_file():
        raise Aviso("No encontré ese archivo en tu carpeta.")
    return p


def respalda(ruta, texto):
    """La versión anterior, una vez cada diez minutos por página."""
    ahora = datetime.datetime.now()
    carpeta = RESPALDOS / ahora.strftime("%Y-%m-%d")
    carpeta.mkdir(parents=True, exist_ok=True)
    nombre = ruta[len("content/"):].replace("/", "__")
    previos = sorted(carpeta.glob("*_" + nombre))
    if previos and ahora.timestamp() - previos[-1].stat().st_mtime < 600:
        return
    (carpeta / (ahora.strftime("%H-%M-%S") + "_" + nombre)).write_bytes(texto)


def guarda(ruta, antes, despues):
    p = ruta_editable(ruta)
    if not isinstance(antes, str) or not isinstance(despues, str) or not despues.strip():
        raise Aviso("La página se quedaría vacía, así que no la guardé.")
    with CANDADO:
        hoy = p.read_bytes()
        if hoy.decode("utf-8") != antes:
            return {"actual": hoy.decode("utf-8")}
        respalda(ruta, hoy)
        nuevo = p.with_name("." + p.name + ".editor")
        nuevo.write_bytes(despues.encode("utf-8"))
        shutil.copymode(str(p), str(nuevo))
        os.replace(str(nuevo), str(p))
        anota_mia([ruta])
    return {"listo": True}


def estado():
    mias = lista_mia()
    cambios = [{"ruta": r, "mio": r in mias, "nuevo": e == "??"} for r, e in sorted(cambiados("content").items())
               if re.fullmatch(r"content/[\w\-/]+\.(md|html)", r) and "D" not in e]
    return {"cambios": cambios, "pendientes": pendientes(), "rama": git("rev-parse", "--abbrev-ref", "HEAD").strip()}


def diferencia(ruta):
    """Qué palabras entraron y cuáles salieron, por párrafo."""
    ruta_editable(ruta)
    partes, actual = [], []
    for l in git("diff", "--word-diff=porcelain", "--unified=0", "HEAD", "--", ruta).splitlines():
        if re.match(r"(diff|index|---|\+\+\+|@@)", l) and not actual:
            continue
        if l == "~" or l.startswith("@@"):
            if any(t != " " for t, _ in actual):
                partes.append(actual)
            actual = []
        elif l[:1] in "+- ":
            actual.append([l[0], l[1:]])
    if any(t != " " for t, _ in actual):
        partes.append(actual)
    return {"partes": partes[:60]}


# ------------------------------------------------- revisar antes de salir ---
def nombres_confidenciales():
    """La lista vive en docs/CONTEXT.md, que es privado. None si no está."""
    try:
        t = (RAIZ / "docs" / "CONTEXT.md").read_text("utf-8")
    except OSError:
        return None
    m = re.search(r"^#+ .*Nombres que se buscan.*$", t, re.M)
    if not m:
        return None
    nombres = []
    for l in re.split(r"^#+ ", t[m.end():], maxsplit=1, flags=re.M)[0].splitlines():
        m = re.match(r"\s*[-*] [^:]{2,160}: (.+)$", l)
        if m:
            nombres += [n.strip(" .·") for n in re.sub(r"\([^)]*\)", "", m.group(1)).split(",")]
    return sorted({n for n in nombres if len(n) > 2}) or None


def veces(nombre, texto):
    return len(re.findall(r"(?<!\w)" + re.escape(nombre) + r"(?!\w)", texto, 0 if len(nombre) < 6 else re.I))


def textos_que_salen(rutas):
    """{ ruta: (como está en internet, como quedaría) } de todo lo que se subiría."""
    base = "origin/main" if existe("origin/main") else "HEAD"
    fuera = {}
    for r in git("diff", "--name-only", base, "HEAD").splitlines():
        if re.search(r"\.(md|html|js|css|json|py|svg|txt|command)$", r):
            fuera[r] = (version(base, r), version("HEAD", r))
    for r in rutas:
        fuera[r] = (version(base, r), ruta_editable(r).read_text("utf-8"))
    return fuera


def usan_las_skills(rutas):
    try:
        t = (RAIZ / "herramientas" / "skills.js").read_text("utf-8")
    except OSError:
        return []
    return [r for r in rutas if '"' + re.sub(r"^content/(en/)?|\.\w+$", "", r) + '"' in t]


def alto():
    """Lo que impide publicar, en una frase; vacío si todo está en orden."""
    rama = git("rev-parse", "--abbrev-ref", "HEAD").strip()
    if rama != "main":
        return "Tu carpeta está en la rama «" + rama + "» y el sitio sale de «main». Pídele a tu agente que la regrese a main."
    libres = [p for p in PRIVADO if not git("check-ignore", p + ("/x.md" if "." not in p else ""), exige=False).strip()]
    if libres:
        return "Git ya no está ignorando " + ", ".join(libres) + ", que es privado. No publiques hasta que alguien lo revise."
    return ""


def revisa(rutas):
    salen, lista = textos_que_salen(rutas), nombres_confidenciales()
    hallados = [{"nombre": n, "ruta": r} for r, (antes, despues) in salen.items() for n in (lista or []) if veces(n, despues) > veces(n, antes)]
    notas = []
    if lista is None:
        notas.append("No encontré tu lista de nombres confidenciales (docs/CONTEXT.md), así que no pude revisarlos.")
    skills = usan_las_skills(rutas)
    if skills and not shutil.which("node"):
        notas.append("Las skills también usan " + ("esta página" if len(skills) == 1 else "estas páginas") + ". Se quedan con el texto anterior hasta que un agente las actualice.")
    return {"textos": {r: t[1] for r, t in salen.items() if r.startswith("content/")}, "nombres": hallados, "notas": notas, "lista": lista is not None, "alto": alto()}


# -------------------------------------------------------------- publicar ---
def firma():
    """Con qué nombre se guarda: el tuyo de Git o, si no hay, el del último cambio."""
    if git("config", "user.email", exige=False).strip():
        return []
    nombre, correo = git("log", "-1", "--format=%an%n%ae").splitlines()[:2]
    return ["-c", "user.name=" + nombre, "-c", "user.email=" + correo]


def al_dia_las_skills(rutas):
    """Vuelve a sacar las copias que llevan las skills. Regresa lo que cambió."""
    carpetas = ("plugin", "plugin-en", "dist")
    if not usan_las_skills(rutas) or not shutil.which("node") or cambiados(*carpetas):
        return []
    try:
        subprocess.run(["node", "herramientas/skills.js"], cwd=str(RAIZ), check=True, timeout=120, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except (subprocess.SubprocessError, OSError):
        return []
    return sorted(cambiados(*carpetas))


def publica(rutas, mensaje, aceptados):
    r = revisa(rutas)
    if r["alto"]:
        raise Aviso(r["alto"])
    if r["nombres"] and not aceptados:
        raise Aviso("Hay nombres de tu lista confidencial. Revísalos antes de publicar.")
    with CANDADO:
        hay = cambiados("content")
        rutas = [x for x in rutas if x in hay]
        notas = []
        if not rutas and not pendientes():
            raise Aviso("No hay nada que publicar.")
        if rutas:
            extra = al_dia_las_skills(rutas)
            if extra:
                notas.append("Las skills también se actualizaron.")
            git("add", "--", *rutas, *extra)
            git(*firma(), "commit", "-m", (mensaje or "Edita textos")[:200], "--only", "--", *rutas, *extra)
            anota_mia(rutas, quita=True)
        try:
            git("push", "origin", "main", espera=180)
        except RuntimeError as e:
            t = str(e)
            if re.search(r"rejected|fetch first|non-fast-forward", t):
                raise Aviso("Tus cambios quedaron guardados, pero GitHub tiene algo que tu carpeta todavía no. Pídele a tu agente que los junte.")
            raise Aviso("Tus cambios quedaron guardados en tu computadora, pero no pudieron subir a GitHub. Abre la Terminal y pega estas dos líneas:\ncd " + str(RAIZ).replace(str(Path.home()), "~") + "\ngit push origin main")
    return {"sitio": SITIO, "notas": notas + r["notas"]}


# -------------------------------------------------------------- servidor ---
class Pagina(http.server.SimpleHTTPRequestHandler):
    server_version, sys_version = "EditorDelWiki", ""

    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(RAIZ), **k)

    def log_message(self, *a):
        pass

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        super().end_headers()

    def aqui(self):
        """Solo esta computadora y solo por su dirección."""
        yo = ("127.0.0.1:%d" % self.server.server_port, "localhost:%d" % self.server.server_port)
        origen = self.headers.get("Origin")
        return self.headers.get("Host") in yo and (origen is None or origen in tuple("http://" + x for x in yo))

    def manda(self, datos, codigo=200, tipo="application/json; charset=utf-8"):
        cuerpo = datos if isinstance(datos, bytes) else json.dumps(datos, ensure_ascii=False).encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)

    def responde(self, f):
        if not self.aqui() or not secrets.compare_digest(self.headers.get("X-Llave") or "", LLAVE):
            return self.manda({"error": "Esta ventana es de una sesión anterior del editor. Recarga la página."}, 403)
        try:
            r = f()
            return self.manda(r, 409 if "actual" in r else 200)
        except Aviso as e:
            return self.manda({"error": str(e)}, 400)
        except Exception as e:                       # que un error raro se vea, y que el editor siga abierto
            print("Error:", e, file=sys.stderr)
            return self.manda({"error": "Algo falló: " + str(e)[:300]}, 500)

    def do_GET(self):
        ruta, _, consulta = self.path.partition("?")
        ruta = urllib.parse.unquote(ruta)
        if not self.aqui():
            return self.send_error(403)
        if ruta in ("/", "/index.html"):
            t = (RAIZ / "index.html").read_text("utf-8")
            t = t.replace("</head>", '  <link rel="stylesheet" href="/_editor/editor.css" />\n</head>', 1)
            t = re.sub(r'(<script src="assets/marked\.min\.js"></script>)', r'\1\n  <script src="/_editor/editor.js" data-llave="' + LLAVE + '"></script>', t, count=1)
            return self.manda(t.encode("utf-8"), tipo="text/html; charset=utf-8")
        if ruta in ("/_editor/editor.js", "/_editor/editor.css"):
            return self.manda((AQUI / ruta.rsplit("/", 1)[1]).read_bytes(), tipo="text/javascript; charset=utf-8" if ruta.endswith("js") else "text/css; charset=utf-8")
        if ruta == "/_editor/hola":
            return self.manda({"editor": str(RAIZ)})
        if ruta == "/_editor/estado":
            return self.responde(estado)
        if ruta == "/_editor/diferencia":
            return self.responde(lambda: diferencia(urllib.parse.parse_qs(consulta).get("ruta", [""])[0]))
        primero = [x for x in ruta.split("/") if x][:1]
        if any(x.startswith(".") for x in ruta.split("/")) or (primero and primero[0].lower() in [p.lower() for p in PRIVADO]):   # la Mac no distingue mayúsculas
            return self.send_error(404)
        return super().do_GET()

    def do_HEAD(self):
        self.send_error(405)

    def do_POST(self):
        try:
            largo = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            largo = 0
        if not 0 < largo < 8000000:
            return self.manda({"error": "Petición vacía o demasiado grande."}, 400)
        crudo = self.rfile.read(largo)

        def haz():
            d = json.loads(crudo.decode("utf-8"))
            if self.path == "/_editor/guardar":
                return guarda(d.get("ruta"), d.get("antes"), d.get("despues"))
            if self.path == "/_editor/revisar":
                return revisa([str(x) for x in d.get("rutas", [])])
            if self.path == "/_editor/publicar":
                return publica([str(x) for x in d.get("rutas", [])], str(d.get("mensaje") or ""), bool(d.get("aceptados")))
            raise Aviso("No sé hacer eso.")
        return self.responde(haz)


class Servidor(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = os.name != "nt"


def ya_abierto(puerto):
    try:
        with urllib.request.urlopen("http://127.0.0.1:%d/_editor/hola" % puerto, timeout=1) as r:
            return json.loads(r.read().decode("utf-8")).get("editor") == str(RAIZ)
    except Exception:
        return False


def main():
    abre = "--sin-abrir" not in sys.argv
    servidor = None
    for puerto in range(PUERTO, PUERTO + 20):
        if ya_abierto(puerto):
            print("El editor ya estaba abierto. Te llevo ahí.")
            if abre:
                webbrowser.open("http://localhost:%d/" % puerto)
            return
        try:
            servidor = Servidor(("127.0.0.1", puerto), Pagina)
            break
        except OSError:
            continue
    if not servidor:
        sys.exit("No encontré un puerto libre. Cierra otras ventanas del editor e inténtalo otra vez.")
    direccion = "http://localhost:%d/" % servidor.server_port
    print("\n  El editor del wiki está abierto en " + direccion)
    print("  Deja esta ventana abierta mientras editas. Para terminar, ciérrala.\n", flush=True)
    if abre:
        threading.Timer(0.4, webbrowser.open, (direccion,)).start()
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\n  Listo, el editor se cerró.")


if __name__ == "__main__":
    main()
