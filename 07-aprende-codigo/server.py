# -*- coding: utf-8 -*-
"""Aprende código: servidor HTTP local (solo tu computadora) + base de datos SQLite.

Uso:  python server.py            (abre el navegador solo)
      python server.py --port 9000 --no-browser
"""
import argparse
import gzip
import json
import socket
import mimetypes
import os
import sys
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

mimetypes.add_type("font/ttf", ".ttf")
mimetypes.add_type("font/woff2", ".woff2")

import courses
from courses import base
import db
import runner

BASE = os.path.dirname(os.path.abspath(__file__))
PUBLIC = os.path.join(BASE, "public")
MAX_BODY = 300_000
PORT = 8765
VERSION = "1.0"


def _toolchains():
    """Módulo de descargas a demanda (toolchains.py). Se importa al usarlo para no frenar el arranque."""
    import toolchains
    return toolchains


class Handler(BaseHTTPRequestHandler):
    server_version = "AprendeCodigo/" + VERSION
    protocol_version = "HTTP/1.1"

    # ---------- utilidades
    def log_message(self, fmt, *args):
        if os.environ.get("APRENDE_LOG"):
            sys.stderr.write("[%s] %s\n" % (self.log_date_time_string(), fmt % args))

    def _send(self, code, body, ctype="application/json; charset=utf-8", extra=None):
        if isinstance(body, (dict, list)):
            body = json.dumps(body, ensure_ascii=False).encode("utf-8")
        elif isinstance(body, str):
            body = body.encode("utf-8")
        extra = dict(extra or {})
        # Comprimir texto (JSON, JS, CSS, HTML, SVG) si el navegador lo acepta: el curso pesa ~60-200 KB.
        if (len(body) > 1024 and "gzip" in (self.headers.get("Accept-Encoding") or "")
                and (ctype.startswith(("text/", "application/json", "application/javascript", "image/svg")))):
            body = gzip.compress(body, compresslevel=6)
            extra["Content-Encoding"] = "gzip"
            extra["Vary"] = "Accept-Encoding"
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", extra.pop("Cache-Control", "no-store"))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy",
                         "default-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
                         "font-src 'self' https://fonts.gstatic.com; script-src 'self' 'wasm-unsafe-eval'; worker-src 'self' blob:; img-src 'self' data:; connect-src 'self'")
        for k, v in extra.items():
            self.send_header(k, v)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def _err(self, code, msg):
        self._send(code, {"error": msg})

    def _host_ok(self):
        """Evita ataques de DNS rebinding: solo se acepta localhost / 127.0.0.1 con nuestro puerto."""
        host = (self.headers.get("Host") or "").lower()
        port = self.server.server_address[1]
        return host in (f"localhost:{port}", f"127.0.0.1:{port}", f"[::1]:{port}")

    def _origin_ok(self):
        origin = self.headers.get("Origin")
        if not origin:
            return True
        port = self.server.server_address[1]
        return origin.lower() in (f"http://localhost:{port}", f"http://127.0.0.1:{port}")

    def _body(self):
        n = int(self.headers.get("Content-Length") or 0)
        if n > MAX_BODY:
            raise ValueError("Mensaje demasiado grande")
        raw = self.rfile.read(n) if n else b"{}"
        return json.loads(raw.decode("utf-8") or "{}")

    # ---------- GET
    def do_GET(self):
        self._dispatch("GET")

    def do_HEAD(self):
        self._dispatch("GET")

    def do_POST(self):
        self._dispatch("POST")

    def _dispatch(self, method):
        if not self._host_ok():
            return self._err(403, "Host no permitido")
        url = urlparse(self.path)
        q = parse_qs(url.query)
        try:
            if url.path.startswith("/api/"):
                if method == "POST":
                    # Exigir cabecera propia: un sitio web ajeno no puede enviarla sin permiso (CORS).
                    if self.headers.get("X-Requested-With") != "aprende" or not self._origin_ok():
                        return self._err(403, "Petición no permitida")
                return self._api(method, url.path[5:], q)
            if method == "GET":
                return self._static(url.path)
            self._err(405, "Método no permitido")
        except ValueError as e:
            self._err(400, str(e))
        except Exception as e:  # nunca dejar al navegador colgado
            sys.stderr.write("Error: %r\n" % (e,))
            self._err(500, "Error interno: " + str(e))

    def _static(self, path):
        if path in ("", "/"):
            path = "/index.html"
        full = os.path.normpath(os.path.join(PUBLIC, path.lstrip("/")))
        if not full.startswith(PUBLIC + os.sep) or not os.path.isfile(full):
            return self._err(404, "No encontrado")
        ctype = mimetypes.guess_type(full)[0] or "application/octet-stream"
        if ctype.startswith("text/") or ctype in ("application/javascript", "application/json"):
            ctype += "; charset=utf-8"
        # Caché: imágenes una semana; HTML/JS/CSS se revalidan con ETag (respuesta 304 vacía si no cambiaron).
        st = os.stat(full)
        etag = '"%x-%x"' % (int(st.st_mtime_ns), st.st_size)
        cache = "public, max-age=604800" if ctype.startswith("image/") else "no-cache"
        if self.headers.get("If-None-Match") == etag:
            self.send_response(304)
            self.send_header("ETag", etag)
            self.send_header("Cache-Control", cache)
            self.end_headers()
            return
        with open(full, "rb") as f:
            self._send(200, f.read(), ctype, {"ETag": etag, "Cache-Control": cache})

    # ---------- API
    def _lang(self, data=None, q=None):
        lang = (data or {}).get("lang") or ((q or {}).get("lang") or ["java"])[0]
        mod = courses.get(lang)
        if not mod:
            raise ValueError("Lenguaje no disponible: %s" % lang)
        return lang, mod

    def _api(self, method, route, q):
        if method == "GET":
            if route == "install-status":
                lang = ((q or {}).get("lang") or [""])[0]
                return self._send(200, _toolchains().status(lang))
            if route == "health":
                return self._send(200, {"version": VERSION, "mode": "local", "tools": runner.tools_info(), "db": os.path.relpath(db.DB_PATH, BASE),
                                        "python": sys.version.split()[0], "languages": courses.LANGUAGES})
            if route == "course":
                lang, mod = self._lang(q=q)
                return self._send(200, mod.client_course())
            if route == "prefs":
                return self._send(200, db.get_prefs())
            if route == "state":
                lang, _ = self._lang(q=q)
                return self._send(200, db.get_state(lang))
            return self._err(404, "Ruta desconocida")

        data = self._body()
        if route == "prefs":
            db.set_prefs(data)
            return self._send(200, {"ok": True})
        if route == "answer":
            lang, mod = self._lang(data)
            lesson, qi, choice = str(data["lesson"]), int(data["q"]), int(data["choice"])
            db.set_answer(lang, lesson, qi, choice)
            return self._send(200, {"ok": True})
        if route == "done":
            lang, _ = self._lang(data)
            db.set_done(lang, str(data["lesson"]), bool(data.get("value")))
            return self._send(200, {"ok": True})
        if route == "draft":
            lang, _ = self._lang(data)
            db.set_draft(lang, str(data["lesson"]), str(data.get("code", ""))[:100_000])
            return self._send(200, {"ok": True})
        if route == "run":
            lang, mod = self._lang(data)
            setup = base.setup(mod, str(data.get("lesson", ""))) if data.get("lesson") else ""
            return self._send(200, runner.run_program(str(data.get("code", ""))[:100_000], str(data.get("stdin", ""))[:10_000],
                                                      lang, setup))
        if route == "grade":
            lang, mod = self._lang(data)
            lesson = str(data["lesson"])
            if lesson not in base.all_ids(mod):
                raise ValueError("Lección desconocida")
            code = str(data.get("code", ""))[:100_000]
            report = runner.grade(code, mod.spec(lesson), lang)
            if report.get("no_tool"):
                return self._send(200, report)
            first, attempts = db.add_submission(lang, lesson, code, report)
            report["first_pass"] = first
            report["attempts"] = attempts
            return self._send(200, report)
        if route == "reset":
            lang, _ = self._lang(data)
            if data.get("confirm") != "REINICIAR":
                raise ValueError("Falta la confirmación")
            db.reset(lang)
            return self._send(200, {"ok": True})
        if route == "install":     # descarga a demanda de la herramienta de un lenguaje (toolchains.py)
            lang = str(data.get("lang", ""))
            if not any(l["id"] == lang for l in courses.LANGUAGES):
                raise ValueError("Lenguaje desconocido")
            return self._send(200, _toolchains().start_install(lang))
        if route == "shutdown":    # lo usa el acceso directo "Cerrar Aprende código"
            self._send(200, {"ok": True})
            threading.Thread(target=self.server.shutdown, daemon=True).start()
            return None
        return self._err(404, "Ruta desconocida")


def main():
    global PORT
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="replace")   # consolas de Windows sin UTF-8
        except Exception:
            pass
    ap = argparse.ArgumentParser(description="Aprende código (servidor local)")
    ap.add_argument("--port", type=int, default=PORT)
    ap.add_argument("--no-browser", action="store_true")
    args = ap.parse_args()

    db.init()
    httpd = None
    for port in range(args.port, args.port + 20):
        try:
            httpd = ThreadingHTTPServer(("127.0.0.1", port), Handler)   # solo esta computadora
            break
        except OSError:
            continue
    if httpd is None:
        print("No pude abrir ningún puerto cerca de %d." % args.port)
        sys.exit(1)
    httpd.daemon_threads = True
    # Escuchar también en ::1 (IPv6 local): los navegadores prueban "localhost" primero por IPv6 y, si nadie
    # responde, reintentan por IPv4 con ~200 ms de espera en CADA conexión. Sigue siendo solo esta computadora.
    try:
        class Server6(ThreadingHTTPServer):
            address_family = socket.AF_INET6
        httpd6 = Server6(("::1", httpd.server_address[1]), Handler)
        httpd6.daemon_threads = True
        threading.Thread(target=httpd6.serve_forever, daemon=True).start()
    except OSError:
        pass   # sin IPv6: se queda solo IPv4
    url = "http://localhost:%d/" % httpd.server_address[1]
    port_file = os.path.join(os.path.dirname(db.DB_PATH), "server.port")
    try:   # el lanzador lee aquí el puerto real (si el pedido estaba ocupado se usa el siguiente libre)
        with open(port_file, "w", encoding="ascii") as f:
            f.write(str(httpd.server_address[1]))
    except OSError:
        port_file = None
    try:   # herramientas descargadas a demanda (Java, C#, Go, Ruby, PHP): ponerlas en el PATH antes de revisarlas
        _toolchains().activate()
    except ImportError:
        pass
    except Exception as e:
        print("Aviso: no pude activar las herramientas descargadas: %r" % (e,))
    tools = runner.tools_info()
    print("=" * 56)
    print("  Aprende código está corriendo en:  " + url)
    print("  Base de datos: " + db.DB_PATH)
    for l in courses.LANGUAGES:
        if l["ready"]:
            t = tools.get(l["id"], {})
            print("  %-11s %s" % (l["name"] + ":", ("listo " + str(t.get("version") or "")) if t.get("ok") else "falta su herramienta"))
    print("  Para salir presiona Ctrl + C")
    print("=" * 56)
    if not args.no_browser:
        threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nHasta pronto.")
    finally:
        httpd.server_close()
        if port_file:
            try:
                os.remove(port_file)
            except OSError:
                pass


if __name__ == "__main__":
    main()
