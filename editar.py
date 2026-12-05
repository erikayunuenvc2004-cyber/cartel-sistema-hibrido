#!/usr/bin/env python3
"""Modo edición del cartel con guardado en el proyecto.

Uso:  python editar.py      (o doble clic en «editar-cartel.cmd»)

Abre el cartel en el navegador, en http://127.0.0.1:8765/?editar. Ahí se puede editar el texto, mover y
eliminar elementos. Cada cambio se guarda solo en assets/ediciones.js, que el cartel aplica al cargarse
(también en el PDF y en GitHub Pages). El botón «Publicar en GitHub» genera el PDF y sube los cambios.

El servidor solo escucha en esta computadora (127.0.0.1) y solo acepta peticiones de la propia página.
"""
import http.server
import json
import pathlib
import subprocess
import sys
import threading
import webbrowser

RAIZ = pathlib.Path(__file__).resolve().parent
PUERTO = 8765
ORIGENES = {f"http://127.0.0.1:{PUERTO}", f"http://localhost:{PUERTO}"}
ARCHIVO = RAIZ / "assets" / "ediciones.js"
CLAVES = {"html": str, "dx": (int, float), "dy": (int, float), "oculto": bool}
candado = threading.Lock()


def validar(datos):
    if not isinstance(datos, dict) or not isinstance(datos.get("elementos"), dict):
        raise ValueError("formato no válido")
    limpio = {}
    for k, v in datos["elementos"].items():
        if not isinstance(k, str) or len(k) > 80 or not isinstance(v, dict):
            raise ValueError(f"elemento no válido: {k!r}")
        d = {}
        for c, val in v.items():
            if c not in CLAVES or not isinstance(val, CLAVES[c]) or (c == "html" and len(val) > 200_000):
                raise ValueError(f"campo no válido en {k}: {c}")
            d[c] = round(val) if c in ("dx", "dy") else val
        if d:
            limpio[k] = d
    return {"version": 1, "elementos": limpio}


def correr(cmd):
    r = subprocess.run(cmd, cwd=RAIZ, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.returncode, (r.stdout + r.stderr).strip()


def generar_pdf():
    try:
        import playwright  # noqa: F401
        import pypdf  # noqa: F401
        cmd = [sys.executable, "generar_cartel.py", "--solo-pdf"]
    except ImportError:
        cmd = ["uv", "run", "--no-project", "--with", "playwright", "--with", "pypdf", "python", "generar_cartel.py", "--solo-pdf"]
    return correr(cmd)


def publicar():
    log = []
    # index.html enlaza ediciones.js con su huella (?v=…): se regenera para que nadie vea la versión anterior
    c, o = correr([sys.executable, "-c", "import pathlib; from cartel import plantilla; "
                   "pathlib.Path('index.html').write_text(plantilla.cartel_html(), encoding='utf-8', newline=chr(10))"])
    log.append(o)
    if c:
        return False, "no se pudo regenerar index.html", log
    c, o = generar_pdf(); log.append(o)
    if c:
        return False, "no se pudo generar el PDF", log
    for cmd in (["git", "add", "assets/ediciones.js", "index.html", "cartel-90x120.pdf"],):
        c, o = correr(cmd); log.append(o)
    c, o = correr(["git", "diff", "--cached", "--quiet"])
    if c == 0:
        return True, "sin cambios que publicar", log
    nombre = correr(["git", "config", "user.name"])[1]
    ident = [] if nombre else ["-c", "user.name=Modo edición del cartel", "-c", "user.email=cartel@localhost"]
    for cmd in (["git", *ident, "commit", "-m", "Cartel: ediciones desde el modo edición"],
                ["git", "pull", "--rebase", "--autostash", "origin", "main"],
                ["git", "push", "origin", "HEAD:main"]):
        c, o = correr(cmd); log.append(o)
        if c:
            return False, f"falló: {' '.join(cmd[:3])}", log
    return True, "publicado", log


class Manejador(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(RAIZ), **k)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, fmt, *args):
        if "/api/" in (args[0] if args else ""):
            sys.stderr.write("  " + fmt % args + "\n")

    def _json(self, codigo, obj):
        cuerpo = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)

    def do_GET(self):
        if self.path.split("?")[0] == "/api/estado":
            return self._json(200, {"ok": True, "git": (RAIZ / ".git").exists()})
        return super().do_GET()

    def do_POST(self):
        # solo la página del propio servidor puede guardar o publicar
        if self.headers.get("Origin") not in ORIGENES or self.headers.get("Host") not in {o.split("//")[1] for o in ORIGENES}:
            return self._json(403, {"ok": False, "error": "origen no permitido"})
        n = int(self.headers.get("Content-Length") or 0)
        if n > 5_000_000:
            return self._json(413, {"ok": False, "error": "demasiado grande"})
        cuerpo = self.rfile.read(n)
        ruta = self.path.split("?")[0]
        with candado:
            if ruta == "/api/guardar":
                try:
                    datos = validar(json.loads(cuerpo.decode("utf-8")))
                except (ValueError, json.JSONDecodeError) as e:
                    return self._json(400, {"ok": False, "error": str(e)})
                texto = "window.EDICIONES = " + json.dumps(datos, ensure_ascii=False, indent=1) + ";\n"
                ARCHIVO.write_text(texto, encoding="utf-8", newline="\n")
                print(f"  guardado: {len(datos['elementos'])} elementos editados")
                return self._json(200, {"ok": True})
            if ruta == "/api/publicar":
                print("  publicando…")
                ok, msg, log = publicar()
                print("  " + msg)
                return self._json(200 if ok else 500, {"ok": ok, "error": "" if ok else msg, "detalle": log[-3:]})
        return self._json(404, {"ok": False, "error": "no existe"})


def main():
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", PUERTO), Manejador)
    url = f"http://127.0.0.1:{PUERTO}/?editar"
    print(f"Cartel en modo edición: {url}\nLos cambios se guardan en {ARCHIVO}\nCierra esta ventana para terminar.")
    if "--sin-navegador" not in sys.argv:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
