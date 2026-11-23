"""Descarga a demanda de herramientas (JDK, .NET SDK, Go, PHP, Ruby) desde sus fuentes oficiales, con verificación
de integridad. Solo stdlib. Carpeta: $APRENDE_TOOLS o %LOCALAPPDATA%\\BilsopAprendeCodigo\\tools\\<lang>\\."""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
import zipfile

UA = {"User-Agent": "AprendeCodigo-toolchains/1.0"}
EXE = ".exe" if os.name == "nt" else ""
LANGS = ("java", "csharp", "go", "ruby", "php")
NAMES = {"java": "JDK 21 (Temurin)", "csharp": ".NET SDK 10", "go": "Go", "ruby": "Ruby", "php": "PHP"}
# tamaño aproximado de la descarga (MB), para mostrarlo antes de empezar
APPROX_MB = {"java": 205, "csharp": 290, "go": 79, "ruby": 17, "php": 35}
# (subcarpeta del bin respecto a tools/<lang>, ejecutable que prueba que está instalado)
LAYOUT = {"java": ("bin", "java"), "csharp": ("", "dotnet"), "go": ("bin", "go"), "ruby": ("bin", "ruby"), "php": ("", "php")}

_lock = threading.Lock()
_state = {}


def tools_dir():
    d = os.environ.get("APRENDE_TOOLS")
    if not d:
        base = os.environ.get("LOCALAPPDATA") or os.path.join(os.path.expanduser("~"), ".local", "share")
        d = os.path.join(base, "BilsopAprendeCodigo", "tools")
    return d


def _root(lang):
    return os.path.join(tools_dir(), lang)


def installed(lang):
    sub, exe = LAYOUT[lang]
    return os.path.exists(os.path.join(_root(lang), sub, exe + EXE))


# ---------------------------------------------------------------- activación
def activate():
    """Antepone al PATH las herramientas descargadas y fija JAVA_HOME / DOTNET_ROOT. Idempotente."""
    paths = os.environ.get("PATH", "").split(os.pathsep)
    for lang in LANGS:
        if not installed(lang):
            continue
        root = _root(lang)
        b = os.path.join(root, LAYOUT[lang][0]) if LAYOUT[lang][0] else root
        if b not in paths:
            paths.insert(0, b)
        if lang == "java":
            os.environ["JAVA_HOME"] = root
        elif lang == "csharp":
            os.environ["DOTNET_ROOT"] = root
            os.environ.setdefault("DOTNET_CLI_TELEMETRY_OPTOUT", "1")
            os.environ.setdefault("DOTNET_NOLOGO", "1")
    os.environ["PATH"] = os.pathsep.join(paths)


def _refresh():
    """Tras instalar: PATH al día, caché de C# vacía y estado de herramientas recalculado."""
    activate()
    cs = sys.modules.get("engines.csharp")
    if cs is not None and hasattr(cs, "_cache"):
        cs._cache.clear()
    try:
        import runner
        runner.tools_info(fresh=True)
    except Exception:
        pass


# ---------------------------------------------------------------- fuentes oficiales
def _json(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return json.load(r)


def _vkey(s):
    return [int(x) for x in re.findall(r"\d+", s)]


def resolve(lang):
    """-> {url, algo, hash, size (bytes o 0), name, kind}. Lanza excepción si la fuente oficial no responde."""
    if lang == "java":
        a = _json("https://api.adoptium.net/v3/assets/latest/21/hotspot?architecture=x64&image_type=jdk&os=windows&vendor=eclipse")
        p = next(x["binary"]["package"] for x in a if x["binary"]["package"]["name"].endswith(".zip"))
        return {"url": p["link"], "algo": "sha256", "hash": p["checksum"], "size": p.get("size", 0), "name": p["name"]}
    if lang == "csharp":
        r = _json("https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json")
        for rel in r["releases"]:
            for f in [rel["sdk"]] + list(rel.get("sdks", [])):
                for fi in f.get("files", []):
                    if fi.get("rid") == "win-x64" and fi["name"].endswith(".zip") and "sdk" in fi["name"]:
                        return {"url": fi["url"], "algo": "sha512", "hash": fi["hash"], "size": 0, "name": fi["url"].rsplit("/", 1)[-1]}
        raise RuntimeError("no hay SDK win-x64 en releases.json")
    if lang == "go":
        d = _json("https://go.dev/dl/?mode=json")
        f = next(x for rel in d if rel.get("stable") for x in rel["files"]
                 if x["os"] == "windows" and x["arch"] == "amd64" and x["kind"] == "archive")
        return {"url": "https://go.dev/dl/" + f["filename"], "algo": "sha256", "hash": f["sha256"], "size": f["size"], "name": f["filename"]}
    if lang == "php":
        d = _json("https://windows.php.net/downloads/releases/releases.json")
        for ver in ("8.4",):   # rama fija: vs17, la que funciona con el runtime de VC++ habitual
            for k, v in d[ver].items():
                if isinstance(v, dict) and re.match(r"^nts-vs\d+-x64$", k) and "zip" in v:
                    z = v["zip"]
                    return {"url": "https://windows.php.net/downloads/releases/" + z["path"], "algo": "sha256",
                            "hash": z["sha256"], "size": 0, "name": z["path"]}
        raise RuntimeError("no hay PHP x64 NTS en releases.json")
    if lang == "ruby":
        rel = _json("https://api.github.com/repos/oneclick/rubyinstaller2/releases/latest")
        for a in rel["assets"]:
            if re.match(r"^rubyinstaller-[\d.\-]+-x64\.7z$", a["name"]):
                dg = a.get("digest") or ""
                if not dg.startswith("sha256:"):
                    raise RuntimeError("GitHub no dio el hash sha256 del paquete")
                return {"url": a["browser_download_url"], "algo": "sha256", "hash": dg[7:], "size": a["size"], "name": a["name"]}
        raise RuntimeError("no encontré el .7z de RubyInstaller")
    raise ValueError(lang)


# ---------------------------------------------------------------- estado
def _set(lang, **kw):
    with _lock:
        s = _state.setdefault(lang, {"state": "idle", "progress": 0, "mb": 0, "total_mb": APPROX_MB.get(lang, 0), "message": ""})
        s.update(kw)


def status(lang):
    if lang not in LANGS:
        return {"state": "error", "progress": 0, "mb": 0, "total_mb": 0, "message": "Lenguaje sin descarga disponible."}
    with _lock:
        s = dict(_state.get(lang) or {"state": "idle", "progress": 0, "mb": 0, "total_mb": APPROX_MB[lang], "message": ""})
    if s["state"] in ("idle", "error") and installed(lang):
        s.update(state="done", progress=1, message="Instalado.")
    return s


def start_install(lang):
    if lang not in LANGS:
        return {"started": False, "error": "Este lenguaje no tiene descarga disponible."}
    with _lock:
        cur = _state.get(lang)
        if cur and cur["state"] in ("downloading", "extracting"):
            return dict(cur)
    if installed(lang):
        _refresh()
        return dict(status(lang))
    _set(lang, state="downloading", progress=0, mb=0, total_mb=APPROX_MB[lang], message="Buscando la versión oficial...")
    threading.Thread(target=_run, args=(lang,), daemon=True).start()
    return {"started": True}


# ---------------------------------------------------------------- instalación
def _run(lang):
    base = tools_dir()
    part = os.path.join(base, lang + ".part")
    tmp = os.path.join(base, lang + ".tmp")
    try:
        os.makedirs(base, exist_ok=True)
        shutil.rmtree(tmp, ignore_errors=True)
        info = resolve(lang)
        _download(lang, info, part)
        _set(lang, state="extracting", progress=0, message="Descomprimiendo %s..." % NAMES[lang])
        os.makedirs(tmp)
        if info["name"].endswith(".7z"):
            _extract_7z(part, tmp)
        else:
            _extract_zip(lang, part, tmp)
        src = _strip(tmp)
        if lang == "php":
            _php_ini(src)
        final = _root(lang)
        shutil.rmtree(final, ignore_errors=True)
        os.replace(src, final)          # movimiento atómico en el mismo volumen
        if not installed(lang):
            shutil.rmtree(final, ignore_errors=True)
            raise RuntimeError("el paquete no contiene el ejecutable esperado")
        if lang == "php":
            _check_php()
        _refresh()
        _set(lang, state="done", progress=1, message="Listo: %s instalado." % NAMES[lang])
    except Exception as e:
        _set(lang, state="error", message="No pude instalar %s: %s" % (NAMES[lang], _human(e)))
    finally:
        for p in (part,):
            try:
                os.remove(p)
            except OSError:
                pass
        shutil.rmtree(tmp, ignore_errors=True)


VC_URL = "https://aka.ms/vs/17/release/vc_redist.x64.exe"


def _check_php():
    """php.exe no arranca sin el runtime de Visual C++ (VCRUNTIME140.dll): se avisa en español y se deshace."""
    exe = os.path.join(_root("php"), "php" + EXE)
    try:
        r = subprocess.run([exe, "-v"], capture_output=True, text=True, timeout=30)
        ok = r.returncode == 0
    except Exception:
        ok = False
    if not ok:
        shutil.rmtree(_root("php"), ignore_errors=True)
        raise RuntimeError("PHP no arranca porque falta el runtime de Visual C++ (VCRUNTIME140.dll). Instala el redistribuible x64 de Microsoft: %s y vuelve a intentarlo." % VC_URL)


def _human(e):
    if isinstance(e, (urllib.error.URLError, TimeoutError, ConnectionError)):
        return "sin conexión o el servidor no responde. Revisa tu internet e inténtalo de nuevo."
    s = str(e)
    return s if s else e.__class__.__name__


def _download(lang, info, part):
    h = hashlib.new(info["algo"])
    req = urllib.request.Request(info["url"], headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r, open(part, "wb") as f:
        total = int(r.headers.get("Content-Length") or info["size"] or 0)
        if total:
            _set(lang, total_mb=round(total / 1048576, 1))
        done, t0 = 0, time.time()
        while True:
            b = r.read(262144)
            if not b:
                break
            f.write(b)
            h.update(b)
            done += len(b)
            _set(lang, mb=round(done / 1048576, 1), progress=round(min(done / total, 0.99), 3) if total else 0,
                 message="Descargando %s..." % NAMES[lang])
    if h.hexdigest().lower() != info["hash"].lower():
        raise RuntimeError("la descarga está corrupta (el hash no coincide); no se instaló nada.")


def _extract_zip(lang, part, tmp):
    with zipfile.ZipFile(part) as z:
        names = z.infolist()
        root = os.path.realpath(tmp)
        for i, m in enumerate(names):
            if not os.path.realpath(os.path.join(tmp, m.filename)).startswith(root):
                raise RuntimeError("paquete con rutas no válidas")
            z.extract(m, tmp)
            if i % 200 == 0:
                _set(lang, progress=round(i / len(names), 3), message="Descomprimiendo %s (%d%%)..." % (NAMES[lang], 100 * i // len(names)))


def _extract_7z(part, tmp):
    """Windows 10+ trae bsdtar (tar.exe en System32), que lee 7z. Se usa la ruta absoluta (no el tar de Git)."""
    tar = os.path.join(os.environ.get("SystemRoot", r"C:\Windows"), "System32", "tar.exe")
    if not os.path.exists(tar):
        tar = shutil.which("bsdtar") or shutil.which("tar")
    if not tar:
        raise RuntimeError("este Windows no puede abrir archivos .7z")
    r = subprocess.run([tar, "-xf", part, "-C", tmp], capture_output=True, text=True, timeout=600)
    if r.returncode != 0:
        raise RuntimeError("no pude descomprimir el paquete: " + (r.stderr or "")[-200:])


def _strip(tmp):
    """Si el paquete trae una sola carpeta raíz (jdk-21..., go, rubyinstaller-...), esa es la raíz real."""
    items = os.listdir(tmp)
    if len(items) == 1 and os.path.isdir(os.path.join(tmp, items[0])):
        return os.path.join(tmp, items[0])
    return tmp


def _php_ini(d):
    """PHP de Windows no trae php.ini: se crea con extension_dir y las extensiones que usan los cursos."""
    src = os.path.join(d, "php.ini-development")
    text = open(src, encoding="utf-8", errors="replace").read() if os.path.exists(src) else ""
    ext = os.path.join(os.path.abspath(_root("php")), "ext").replace("\\", "/")
    lines = text.splitlines()
    out, seen = [], set()
    want = {"mbstring", "openssl", "curl", "fileinfo"}
    for ln in lines:
        m = re.match(r"^\s*;?\s*extension_dir\s*=\s*\"ext\"\s*$", ln)
        if m:
            ln = 'extension_dir = "%s"' % ext
            seen.add("dir")
        m = re.match(r"^\s*;\s*extension=(\w+)\s*$", ln)
        if m and m.group(1) in want:
            ln = "extension=" + m.group(1)
            seen.add(m.group(1))
        out.append(ln)
    if "dir" not in seen:
        out.append('extension_dir = "%s"' % ext)
    for w in sorted(want - seen):
        if os.path.exists(os.path.join(d, "ext", "php_%s.dll" % w)):
            out.append("extension=" + w)
    with open(os.path.join(d, "php.ini"), "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
