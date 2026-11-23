"""Lanzador de Aprende código (instalación de Windows). Sin ventana de consola.

  pythonw launcher.py            abre la app (arranca el servidor si hace falta)
  pythonw launcher.py --stop     cierra el servidor
  --port N                       puerto (por defecto 8765)
"""
import argparse
import json
import os
import subprocess
import sys
import time
import urllib.request
import webbrowser

BASE = os.path.dirname(os.path.abspath(__file__))
TITLE = "Aprende código"


def msg(text, error=True):
    try:
        import ctypes
        ctypes.windll.user32.MessageBoxW(0, text, TITLE, 0x10 if error else 0x40)
    except Exception:
        print(text, file=sys.stderr)


def port_file():
    """El servidor anota aquí el puerto que usó de verdad (si el 8765 estaba ocupado elige otro)."""
    db = os.environ.get("APRENDE_DB") or os.path.join(os.environ.get("LOCALAPPDATA", BASE), "BilsopAprendeCodigo", "aprende.db")
    return os.path.join(os.path.dirname(db), "server.port")


def current_port(default):
    try:
        with open(port_file(), encoding="ascii") as f:
            return int(f.read().strip())
    except (OSError, ValueError):
        return default


def health(port, timeout=1.0):
    try:
        with urllib.request.urlopen("http://127.0.0.1:%d/api/health" % port, timeout=timeout) as r:
            return r.status == 200
    except Exception:
        return False


def prepare_env():
    data = os.path.join(os.environ.get("LOCALAPPDATA") or os.path.expanduser("~"), "BilsopAprendeCodigo")
    os.environ.setdefault("APRENDE_DB", os.path.join(data, "aprende.db"))
    os.environ.setdefault("APRENDE_TOOLS", os.path.join(data, "tools"))
    node = os.path.join(BASE, "runtime", "node")
    os.environ["PATH"] = node + os.pathsep + os.environ.get("PATH", "")


def stop(port):
    req = urllib.request.Request("http://127.0.0.1:%d/api/shutdown" % port, data=b"{}", method="POST",
                                 headers={"X-Requested-With": "aprende", "Content-Type": "application/json"})
    try:
        urllib.request.urlopen(req, timeout=3).read()
    except Exception:
        pass   # no estaba abierto


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stop", action="store_true")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--no-open", action="store_true", help="no abrir el navegador (pruebas)")
    args = ap.parse_args()
    prepare_env()
    if args.stop:
        stop(current_port(args.port))
        return 0
    open_url = (lambda u: None) if args.no_open else webbrowser.open
    running = current_port(args.port)
    if health(running):
        open_url("http://localhost:%d/" % running)
        return 0
    try:
        os.remove(port_file())   # de una sesión anterior que no cerró bien
    except OSError:
        pass
    py = os.path.join(BASE, "runtime", "python", "python.exe")
    if not os.path.exists(py):
        py = sys.executable
    # python.exe (no pythonw) con CREATE_NO_WINDOW: sin ventana, pero el código del alumno conserva stdout/stderr
    flags = 0x08000000   # CREATE_NO_WINDOW
    try:
        proc = subprocess.Popen([py, os.path.join(BASE, "server.py"), "--no-browser", "--port", str(args.port)],
                                cwd=BASE, creationflags=flags, stdin=subprocess.DEVNULL,
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, close_fds=True)
    except OSError as e:
        msg("No pude iniciar Aprende código.\n\n%s" % e)
        return 1
    for _ in range(120):
        port = current_port(args.port)
        if health(port):
            open_url("http://localhost:%d/" % port)
            return 0
        if proc.poll() is not None:
            break
        time.sleep(0.25)
    msg("Aprende código no respondió.\n\nCierra otros programas que usen el puerto %d y vuelve a intentarlo. "
        "Si sigue igual, reinstala la aplicación." % args.port)
    return 1


if __name__ == "__main__":
    sys.exit(main())
