"""Construye el instalador de Windows: dist/AprendeCodigo-Bilsop-Setup-<version>.exe

Uso: python tools/build_installer.py [--skip-compile]
Descarga (con verificación SHA-256) Python embebido 3.13.x y Node.js LTS a build/cache/, arma build/stage/,
genera el ícono y installer/aprende-codigo.iss, y compila con Inno Setup (ISCC).
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "build")
CACHE = os.path.join(BUILD, "cache")
STAGE = os.path.join(BUILD, "stage")
DIST = os.path.join(ROOT, "dist")
INSTALLER = os.path.join(ROOT, "installer")
EXCLUDE_TOP = {"build", "dist", "installer", "data", "docs", "tools", ".git", "__pycache__", "iniciar.sh"}
UA = {"User-Agent": "aprende-codigo-build"}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read().decode("utf-8")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def download(url, name, expected):
    os.makedirs(CACHE, exist_ok=True)
    dest = os.path.join(CACHE, name)
    if not (os.path.exists(dest) and sha256(dest) == expected.lower()):
        print("Descargando", url)
        tmp = dest + ".part"
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r, open(tmp, "wb") as f:
            shutil.copyfileobj(r, f)
        got = sha256(tmp)
        if got != expected.lower():
            os.remove(tmp)
            sys.exit("SHA-256 no coincide para %s: %s != %s" % (name, got, expected))
        os.replace(tmp, dest)
    print("OK SHA-256", name)
    return dest


def python_embed():
    """Último 3.13.x con paquete embebido; el SHA-256 sale de la API de python.org."""
    patches = sorted({int(m) for m in re.findall(r"3\.13\.(\d+)", get("https://www.python.org/ftp/python/"))},
                     reverse=True)
    for patch in patches:
        v = "3.13.%d" % patch
        rel = json.loads(get("https://www.python.org/api/v2/downloads/release/?name=Python%%20%s" % v))
        if not rel:
            continue
        rid = rel[0]["resource_uri"].rstrip("/").split("/")[-1]
        for f in json.loads(get("https://www.python.org/api/v2/downloads/release_file/?release=" + rid)):
            if f["url"].endswith("-embed-amd64.zip") and f.get("sha256_sum"):
                return v, f["url"], f["sha256_sum"]
    sys.exit("No encontré Python 3.13 embebido")


def node_lts():
    idx = json.loads(get("https://nodejs.org/dist/index.json"))
    ver = next(x["version"] for x in idx if x["lts"] and "win-x64-zip" in x["files"])
    name = "node-%s-win-x64.zip" % ver
    sums = get("https://nodejs.org/dist/%s/SHASUMS256.txt" % ver)
    sha = next(l.split()[0] for l in sums.splitlines() if l.strip().endswith(name))
    return ver, "https://nodejs.org/dist/%s/%s" % (ver, name), name, sha


def copy_app():
    shutil.rmtree(STAGE, ignore_errors=True)
    os.makedirs(STAGE)

    def ignore(d, names):
        return [n for n in names if n in ("__pycache__", ".git") or n.endswith((".pyc", "-wal", "-shm"))]
    for n in os.listdir(ROOT):
        if n in EXCLUDE_TOP:
            continue
        s, d = os.path.join(ROOT, n), os.path.join(STAGE, n)
        if os.path.isdir(s):
            shutil.copytree(s, d, ignore=ignore)
        else:
            shutil.copy2(s, d)


def make_ico():
    from PIL import Image
    os.makedirs(INSTALLER, exist_ok=True)
    ico = os.path.join(INSTALLER, "bilsop.ico")
    Image.open(os.path.join(ROOT, "public", "img", "bilsop-icon-512.png")).convert("RGBA").save(
        ico, sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
    return ico


def licenses(pyver, nodever):
    lic = os.path.join(STAGE, "licencias")
    os.makedirs(lic, exist_ok=True)
    for src, dst in (("runtime/python/LICENSE.txt", "Python-LICENSE.txt"), ("runtime/node/LICENSE", "Node-LICENSE.txt"),
                     ("vendor/node_modules/typescript/LICENSE.txt", "TypeScript-LICENSE.txt"),
                     ("public/img/lang/LICENCIA-devicon.txt", "Devicon-LICENSE.txt"),
                     ("public/fonts/OFL-Inter.txt", "Inter-OFL.txt"),
                     ("public/fonts/OFL-JetBrainsMono.txt", "JetBrainsMono-OFL.txt")):
        shutil.copy(os.path.join(STAGE, *src.split("/")), os.path.join(lic, dst))
    with open(os.path.join(lic, "LEEME.txt"), "w", encoding="utf-8") as f:
        f.write("Aprende código - Bilsop Solutions\n\n"
                "Incluido en esta instalación: Python %s (PSF), Node.js %s (MIT y otras), TypeScript (Apache 2.0), "
                "íconos Devicon (MIT), fuentes Inter y JetBrains Mono (SIL OFL 1.1). Sus licencias están en esta carpeta.\n\n"
                "Java (JDK), .NET, Go, Ruby y PHP NO se incluyen: si el alumno los pide, la aplicación los descarga "
                "desde los sitios oficiales de cada proyecto y quedan bajo las licencias de sus autores.\n"
                % (pyver, nodever))


def find_iscc():
    cands = [shutil.which("ISCC"), os.path.expandvars(r"%LOCALAPPDATA%\Programs\Inno Setup 6\ISCC.exe"),
             r"C:\Program Files (x86)\Inno Setup 6\ISCC.exe", r"C:\Program Files\Inno Setup 6\ISCC.exe"]
    return next((c for c in cands if c and os.path.exists(c)), None)


ISS = r'''; Generado por tools/build_installer.py - no editar a mano
#define AppName "Aprende código"
#define AppVer "@VER@"
#define PyW "{app}\runtime\python\pythonw.exe"
[Setup]
AppId={{6F3A7C52-2B1E-4D0A-9C47-B1150B5AC0DE}
AppName={#AppName}
AppVersion={#AppVer}
AppPublisher=Bilsop Solutions
DefaultDirName={localappdata}\Programs\BilsopAprendeCodigo
DefaultGroupName={#AppName}
PrivilegesRequired=lowest
OutputDir=@DIST@
OutputBaseFilename=AprendeCodigo-Bilsop-Setup-@VER@
SetupIconFile=@ICO@
UninstallDisplayIcon={app}\bilsop.ico
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern
DisableProgramGroupPage=yes
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
[Languages]
Name: "spanish"; MessagesFile: "compiler:Languages\Spanish.isl"
[Tasks]
Name: "desktopicon"; Description: "Crear un acceso directo en el escritorio"; Flags: unchecked
[Files]
Source: "@STAGE@\*"; DestDir: "{app}"; Flags: recursesubdirs createallsubdirs ignoreversion
[Icons]
Name: "{userprograms}\{#AppName}"; Filename: "{#PyW}"; Parameters: """{app}\launcher.py"""; WorkingDir: "{app}"; IconFilename: "{app}\bilsop.ico"
Name: "{userprograms}\Cerrar {#AppName}"; Filename: "{#PyW}"; Parameters: """{app}\launcher.py"" --stop"; WorkingDir: "{app}"; IconFilename: "{app}\bilsop.ico"
Name: "{userdesktop}\{#AppName}"; Filename: "{#PyW}"; Parameters: """{app}\launcher.py"""; WorkingDir: "{app}"; IconFilename: "{app}\bilsop.ico"; Tasks: desktopicon
[Run]
Filename: "{#PyW}"; Parameters: """{app}\launcher.py"""; WorkingDir: "{app}"; Description: "Abrir Aprende código"; Flags: nowait postinstall skipifsilent
[UninstallRun]
Filename: "{#PyW}"; Parameters: """{app}\launcher.py"" --stop"; WorkingDir: "{app}"; Flags: runhidden; RunOnceId: "StopServer"
[UninstallDelete]
Type: filesandordirs; Name: "{app}"
[Code]
procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
var Data: String;
begin
  if CurUninstallStep = usPostUninstall then begin
    Data := ExpandConstant('{localappdata}\BilsopAprendeCodigo');
    if DirExists(Data) and (not UninstallSilent) then
      if MsgBox('¿Quieres borrar también tu progreso y las herramientas descargadas (Java, .NET, Go, Ruby, PHP)?' + #13#10 + Data + #13#10#13#10 + 'Si dices que No, se conservan por si vuelves a instalar.', mbConfirmation, MB_YESNO or MB_DEFBUTTON2) = IDYES then
        DelTree(Data, True, True, True);
  end;
end;
'''


def main():
    skip = "--skip-compile" in sys.argv
    pyver, pyurl, pysha = python_embed()
    nodever, nodeurl, nodename, nodesha = node_lts()
    pyzip = download(pyurl, os.path.basename(pyurl), pysha)
    nodezip = download(nodeurl, nodename, nodesha)
    copy_app()
    py = os.path.join(STAGE, "runtime", "python")
    with zipfile.ZipFile(pyzip) as z:
        z.extractall(py)
    pth = next(f for f in os.listdir(py) if f.endswith("._pth"))
    with open(os.path.join(py, pth), "w", encoding="ascii") as f:   # rutas relativas a runtime\python
        f.write("%s\n.\n..\\..\nimport site\n" % pth.replace("._pth", ".zip"))
    nd = os.path.join(STAGE, "runtime", "node")
    os.makedirs(nd)
    with zipfile.ZipFile(nodezip) as z:   # solo node.exe y su licencia (npm no hace falta)
        for n in z.namelist():
            base = n.split("/", 1)[-1]
            if base in ("node.exe", "LICENSE"):
                with z.open(n) as src, open(os.path.join(nd, base), "wb") as dst:
                    shutil.copyfileobj(src, dst)
    ico = make_ico()
    shutil.copy(ico, os.path.join(STAGE, "bilsop.ico"))
    licenses(pyver, nodever)
    m = re.search(r'^VERSION\s*=\s*"([^"]+)"', open(os.path.join(ROOT, "server.py"), encoding="utf-8").read(), re.M)
    ver = m.group(1) if m else "1.0"
    iss = os.path.join(INSTALLER, "aprende-codigo.iss")
    text = ISS
    for k, v in (("@VER@", ver), ("@DIST@", DIST), ("@ICO@", ico), ("@STAGE@", STAGE)):
        text = text.replace(k, v)
    with open(iss, "w", encoding="utf-8-sig") as f:
        f.write(text)
    if skip:
        return
    iscc = find_iscc()
    if not iscc:
        print("Instalando Inno Setup con winget...")
        subprocess.run(["winget", "install", "--id", "JRSoftware.InnoSetup", "-e", "--silent",
                        "--accept-package-agreements", "--accept-source-agreements"], check=False)
        iscc = find_iscc()
    if not iscc:
        sys.exit("No encuentro ISCC.exe")
    os.makedirs(DIST, exist_ok=True)
    subprocess.run([iscc, "/Q", iss], check=True)
    out = os.path.join(DIST, "AprendeCodigo-Bilsop-Setup-%s.exe" % ver)
    print("Listo: %s (%.1f MB)" % (out, os.path.getsize(out) / 1048576))


if __name__ == "__main__":
    main()
