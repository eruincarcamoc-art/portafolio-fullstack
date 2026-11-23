# -*- coding: utf-8 -*-
"""Busca textos de la capa divertida (hook, dato, bug) muy parecidos entre cursos distintos.
Java es la referencia: si un texto se parece a uno de Java, se marca el del otro curso; entre dos cursos que no son Java
se marcan ambos. Uso: python tools/frases_repetidas.py [id]  → lista "curso lección campo  ~ otro"."""
import os, re, sys
from difflib import SequenceMatcher
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import courses
from courses import base


def words(t):
    return re.findall(r"[a-záéíóúñü]+", t.lower())


def estricto(a, b):
    """Para los textos de los extras: las misiones son las mismas en todos los cursos, así que los escenarios se
    parecen a propósito. Solo cuenta como copia si comparten 8 palabras seguidas o son casi iguales (> 75 %)."""
    wa, wb = words(a), words(b)
    grams = lambda w: {" ".join(w[i:i + 8]) for i in range(len(w) - 7)}
    if grams(wa) & grams(wb):
        return True
    sm = SequenceMatcher(None, " ".join(wa), " ".join(wb))
    return sm.real_quick_ratio() > 0.75 and sm.quick_ratio() > 0.75 and sm.ratio() > 0.75


def similar(a, b):
    wa, wb = words(a), words(b)
    grams = lambda w: {" ".join(w[i:i + 5]) for i in range(len(w) - 4)}
    return bool(grams(wa) & grams(wb)) or SequenceMatcher(None, " ".join(wa), " ".join(wb)).ratio() > 0.6


items = []
for l in courses.LANGUAGES:
    if l["ready"]:
        mod = courses.get(l["id"])
        for lid, f in mod.FUN.items():
            for k in ("hook", "dato", "bug"):
                items.append((l["id"], lid, k, f[k]))
        # Textos narrativos de los extras (GUIA_EXTRAS y GUIA_PILARES): historias, escenarios y piezas
        for lid, e in base.extras(mod).items():
            for k, sub in (("sabotage", "story"), ("incident", "story"), ("refactor", "story"), ("decide", "q"),
                           ("piece", "why")):
                if (e.get(k) or {}).get(sub):
                    items.append((l["id"], lid, k + "." + sub, e[k][sub]))
only = sys.argv[1] if len(sys.argv) > 1 else None
flag = {}
for i, a in enumerate(items):
    for b in items[i + 1:]:
        extra = "." in a[2] or "." in b[2]
        if extra and a[2] != b[2]:
            continue
        if a[0] != b[0] and (estricto(a[3], b[3]) if extra else similar(a[3], b[3])):
            for x, y in ((a, b), (b, a)):
                if x[0] != "java":
                    flag.setdefault(x[:3], set()).add("%s %s" % y[:2])
n = 0
for (c, lid, k), others in sorted(flag.items()):
    if only in (None, c):
        n += 1
        print("%s %s %s  ~ %s" % (c, lid, k, ", ".join(sorted(others))))
print("marcados:", n)
