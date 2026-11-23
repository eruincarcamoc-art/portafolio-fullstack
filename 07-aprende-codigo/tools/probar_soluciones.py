# -*- coding: utf-8 -*-
"""Prueba el calificador: cada solución de referencia debe aprobar; el código vacío y el roto, no.
Uso:  python tools/probar_soluciones.py            (todos los cursos listos)
      python tools/probar_soluciones.py javascript (solo uno)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import courses, runner

langs = sys.argv[1:] or [l["id"] for l in courses.LANGUAGES if l["ready"]]
bad = 0
for lang in langs:
    mod = courses.get(lang)
    print("=== " + mod.NAME)
    for l in mod.LESSONS:
        sp = mod.spec(l["id"])
        r = runner.grade(l["solution"], sp, lang)
        fails = [t["label"] + " -> " + t.get("detail", "") for t in r["tests"] if not t["ok"]] + [c["label"] for c in r["checks"] if not c["ok"]]
        status = "OK " if r["pass"] else "FALLA"
        if not r["pass"]: bad += 1
        e = runner.grade(mod.STARTER, sp, lang)
        broken = runner.grade(l["solution"].rstrip() + "\n}}\n", sp, lang)
        if e["pass"]: bad += 1; print("  !! el código vacío APRUEBA", l["id"])
        if broken["pass"] or broken["compiled"]: bad += 1; print("  !! el código roto no debería pasar la revisión", l["id"])
        print(f'{status} {l["id"]:4} puntaje={r["score"]:3}  vacío={e["score"]:3}  roto={broken["score"]:3}  {fails[:3] if fails else ""}')
    from courses import base
    for ch in base.challenges(mod):   # desafíos de la semana: la solución aprueba; el inicio vacío no
        sp = mod.spec(ch["id"])
        r = runner.grade(ch["solution"], sp, lang)
        e = runner.grade(ch.get("starter") or mod.STARTER, sp, lang)
        if not r["pass"]: bad += 1
        if e["pass"]: bad += 1; print("  !! el inicio vacío APRUEBA el desafío", ch["id"])
        fails = [t["label"] + " -> " + t.get("detail", "") for t in r["tests"] if not t["ok"]]
        print(f'{"OK " if r["pass"] else "FALLA"} {ch["id"]:4} desafío puntaje={r["score"]:3}  {fails[:3] if fails else ""}')
print("problemas:", bad)
sys.exit(1 if bad else 0)
