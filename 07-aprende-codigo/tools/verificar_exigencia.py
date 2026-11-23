# -*- coding: utf-8 -*-
"""Antitrampa: intenta aprobar cada misión y cada desafío IMPRIMIENDO A MANO la salida de la solución.
Debe REPROBAR siempre (si aprueba, la misión se puede resolver sin programar: añade pruebas ocultas 🔒 con otras
entradas o comprueba funciones con el harness). También informa cuántas pruebas ocultas tiene cada misión.
Uso: python tools/verificar_exigencia.py javascript   (HTML/CSS y SQL se omiten: no aplica)"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import courses, runner
from courses import base

LOCK = "\U0001F512"


def hardcode(lang, out):
    j = json.dumps(out, ensure_ascii=True)
    return {
        "python": "print(%r, end='')" % out,
        "javascript": "process.stdout.write(%s);" % j,
        "typescript": "process.stdout.write(%s);" % j,
        "java": "public class Main { public static void main(String[] a) { System.out.print(%s); } }" % j,
        "csharp": "System.Console.Write(%s);" % j,
        "go": 'package main\nimport "fmt"\nfunc main() { fmt.Print(%s) }\n' % j,
        "php": "<?php echo json_decode(%s);" % ("'" + j.replace("\\", "\\\\").replace("'", "\'") + "'"),
        "ruby": "print %s" % j,
    }.get(lang)


def hidden_count(t):
    n = sum(1 for case in t.get("stdout", []) for a in case.get("asserts", []) if str(a[0]).startswith(LOCK))
    return n + sum(1 for h in t.get("harness", []) if not isinstance(h, str) and str(h[0]).startswith(LOCK))


langs = sys.argv[1:] or [l["id"] for l in courses.LANGUAGES if l["ready"]]
bad = 0
for lang in langs:
    mod = courses.get(lang)
    if lang in ("sql", "htmlcss"):
        print("=== %s: no aplica" % mod.NAME); continue
    print("=== " + mod.NAME)
    items = [(l["id"], l["solution"], l.get("solution_stdin", ""), l.get("setup", "")) for l in mod.LESSONS]
    items += [(c["id"], c["solution"], c.get("stdin", ""), c.get("setup", "")) for c in base.challenges(mod)]
    for lid, sol, stdin, setup in items:
        out = runner.run_program(sol, stdin, lang, setup).get("stdout", "")
        r = runner.grade(hardcode(lang, out), mod.spec(lid), lang)
        hid = hidden_count(mod.TESTS.get(lid, {}))
        if r["pass"]:
            bad += 1
        print(("MAL " if r["pass"] else "OK  ") + "%-4s salida escrita a mano %s · pruebas ocultas: %d" % (lid, "APRUEBA" if r["pass"] else "reprueba", hid))
print("problemas:", bad)
sys.exit(1 if bad else 0)
