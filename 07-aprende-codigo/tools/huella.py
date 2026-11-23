# -*- coding: utf-8 -*-
"""Huella de autoría: SHA-256 de cada archivo publicable y una huella raíz, sellada con OpenTimestamps.

  py -3 tools/huella.py            → escribe FIRMA/manifiesto.sha256 y FIRMA/huella.txt y sella huella.txt
  py -3 tools/huella.py verificar  → comprueba que los archivos coinciden con el manifiesto y el estado del sello

El sello (FIRMA/huella.txt.ots) prueba, anclado en Bitcoin, que esta huella existía en esa fecha. A los servidores
de OpenTimestamps solo se envía la huella, nunca el código. El sello tarda unas horas en confirmarse:
luego `verificar` descarga y guarda la prueba completa. También se comprueba en https://opentimestamps.org
subiendo huella.txt.ots junto a huella.txt. Requiere: py -3 -m pip install opentimestamps
"""
import hashlib
import os
import subprocess
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIRMA = os.path.join(RAIZ, "FIRMA")
MANIFIESTO = os.path.join(FIRMA, "manifiesto.sha256")
HUELLA = os.path.join(FIRMA, "huella.txt")


def archivos():
    """Lo que se publicaría: lo versionado más lo nuevo que no ignora .gitignore (sin la carpeta FIRMA)."""
    out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"], cwd=RAIZ,
                         capture_output=True, text=True, check=True).stdout.split("\n")
    return sorted(f for f in out if f and not f.startswith("FIRMA/") and os.path.isfile(os.path.join(RAIZ, f)))


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


CALENDARIOS = ["https://a.pool.opentimestamps.org", "https://b.pool.opentimestamps.org",
               "https://a.pool.eternitywall.com", "https://ots.btc.catallaxy.com"]


def sellar(path):
    """Igual que `ots stamp`: envía a los calendarios solo el hash (con un nonce aleatorio) y guarda <path>.ots."""
    from opentimestamps.calendar import RemoteCalendar
    from opentimestamps.core.op import OpAppend, OpSHA256
    from opentimestamps.core.serialize import StreamSerializationContext
    from opentimestamps.core.timestamp import DetachedTimestampFile
    with open(path, "rb") as f:
        dt = DetachedTimestampFile.from_fd(OpSHA256(), f)
    raiz = dt.timestamp.ops.add(OpAppend(os.urandom(16))).ops.add(OpSHA256())
    ok = 0
    for url in CALENDARIOS:
        try:
            raiz.merge(RemoteCalendar(url).submit(raiz.msg, timeout=15))
            ok += 1
        except Exception as e:   # un calendario caído no impide el sello si responde otro
            print("  calendario sin respuesta:", url, "-", type(e).__name__)
    if not ok:
        raise RuntimeError("ningún calendario respondió")
    with open(path + ".ots", "wb") as f:
        dt.serialize(StreamSerializationContext(f))
    return ok


def actualizar(path):
    """Igual que `ots upgrade`: pide a los calendarios la prueba en Bitcoin. Devuelve True si ya está confirmada."""
    from opentimestamps.calendar import RemoteCalendar
    from opentimestamps.core.notary import BitcoinBlockHeaderAttestation, PendingAttestation
    from opentimestamps.core.serialize import StreamDeserializationContext, StreamSerializationContext
    from opentimestamps.core.timestamp import DetachedTimestampFile
    with open(path + ".ots", "rb") as f:
        dt = DetachedTimestampFile.deserialize(StreamDeserializationContext(f))
    for sub, att in list(dt.timestamp.all_attestations()):
        if isinstance(att, PendingAttestation):
            try:
                sub.merge(RemoteCalendar(att.uri).get_timestamp(sub.msg, timeout=15))
            except Exception:
                pass   # todavía no está en un bloque
    with open(path + ".ots", "wb") as f:
        dt.serialize(StreamSerializationContext(f))
    return any(isinstance(a, BitcoinBlockHeaderAttestation) for _, a in dt.timestamp.all_attestations())


def generar():
    os.makedirs(FIRMA, exist_ok=True)
    lineas = [sha(os.path.join(RAIZ, f)) + "  " + f for f in archivos()]
    manifiesto = "\n".join(lineas) + "\n"
    with open(MANIFIESTO, "w", encoding="utf-8", newline="\n") as f:
        f.write(manifiesto)
    raiz = hashlib.sha256(manifiesto.encode("utf-8")).hexdigest()
    with open(HUELLA, "w", encoding="utf-8", newline="\n") as f:
        f.write("Aprende código by Bilsop. © 2026 Bilsop Solutions. Todos los derechos reservados.\n"
                "Huella raíz (SHA-256 de manifiesto.sha256): " + raiz + "\n"
                "Archivos: " + str(len(lineas)) + "\n")
    print("Huella raíz:", raiz, "(" + str(len(lineas)) + " archivos)")
    if os.path.exists(HUELLA + ".ots"):
        os.remove(HUELLA + ".ots")
    n = sellar(HUELLA)
    print("Sello OpenTimestamps creado (FIRMA/huella.txt.ots) en", n, "calendarios. Se confirma en Bitcoin en unas horas.")


def verificar():
    malos = 0
    esperados = {}
    for linea in open(MANIFIESTO, encoding="utf-8"):
        h, f = linea.rstrip("\n").split("  ", 1)
        esperados[f] = h
    for f, h in esperados.items():
        p = os.path.join(RAIZ, f)
        if not os.path.isfile(p) or sha(p) != h:
            malos += 1
            print("CAMBIÓ o falta:", f)
    nuevos = set(archivos()) - set(esperados)
    for f in sorted(nuevos):
        print("NUEVO (no está en la huella):", f)
    print("Archivos distintos de la huella:", malos, "· nuevos:", len(nuevos))
    print("Sello:", "confirmado en Bitcoin" if actualizar(HUELLA)
          else "pendiente: vuelve a ejecutar `verificar` en unas horas para guardar la prueba de Bitcoin")


if __name__ == "__main__":
    verificar() if sys.argv[1:] == ["verificar"] else generar()
