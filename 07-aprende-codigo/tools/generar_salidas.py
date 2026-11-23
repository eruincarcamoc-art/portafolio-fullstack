# -*- coding: utf-8 -*-
"""Ejecuta los ejemplos y soluciones de un curso con el motor real y guarda sus salidas en outputs.json.
Úsalo después de editar o añadir lecciones:  python tools/generar_salidas.py javascript   (por defecto: java)"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import courses, runner

lang = sys.argv[1] if len(sys.argv) > 1 else "java"
mod = courses.get(lang)
if not mod:
    sys.exit("Curso no disponible: " + lang)
out, bad = {}, 0
for l in mod.LESSONS:
    out[l["id"]] = {}
    for kind, src, stdin in (("ej", l["code"], l.get("stdin", "")), ("sol", l["solution"], l.get("solution_stdin", ""))):
        r = runner.run_program(src, stdin, lang, l.get("setup", ""))
        if not r.get("compiled") or r.get("exit") != 0 or r.get("timeout"):
            bad += 1
            print("FALLA", l["id"], kind, (r.get("raw") or r.get("stderr") or r.get("message") or "")[-400:])
            continue
        out[l["id"]][kind] = r["stdout"].rstrip("\n") + "\n"
with open(os.path.join(ROOT, "courses", lang, "outputs.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print("listo;", "errores:", bad)
sys.exit(1 if bad else 0)
