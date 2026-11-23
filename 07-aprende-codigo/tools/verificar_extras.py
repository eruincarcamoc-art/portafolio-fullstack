# -*- coding: utf-8 -*-
"""Verifica courses/<id>/extras.py: que cada lección tenga predice-la-salida, caza-el-bug y 3 pistas, y que sean correctos.
- predict: la salida REAL del código coincide con la opción correcta y con ninguna otra (salvo cursos con vista previa).
- sabotage: el código saboteado NO aprueba la calificación de la lección y es distinto de la solución.
- textos: sin asteriscos sueltos que rompan el mini-markdown.
Uso:  python tools/verificar_extras.py javascript   (o varios ids; sin ids, todos los cursos listos)"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import courses, runner
from courses import base


def norm(s):
    return "\n".join(l.rstrip() for l in s.strip("\n").splitlines()).strip()


def md_ok(t):
    rest = re.sub(r"\*\*[^*]+\*\*", "", re.sub(r"`[^`]*`", lambda m: m.group(0).replace("*", ""), t))
    return "*" not in t or (rest.count("*") % 2 == 0 and not re.search(r"`[^`]*\*[^`]*`[^`]*\*", t))


def opciones_ok(d):
    return d and len(d.get("options", [])) == 4 and 0 <= d.get("correct", -1) < 4 and d.get("why") \
        and len({norm(o) for o in d["options"]}) == 4


def pilares(mod, lang, l, e):
    """docs/GUIA_PILARES.md: piece, incident, decide y refactor (todos opcionales)."""
    errs, proj = [], base.project(mod)
    pc = e.get("piece")
    if pc and (not proj or pc.get("layer") not in proj.get("layers", []) or not pc.get("name") or not pc.get("why")):
        errs.append("piece: falta name/why o la capa no está en PROJECT.layers")
    inc = e.get("incident")
    if inc and not (opciones_ok(inc) and inc.get("story") and inc.get("log") and inc.get("code")):
        errs.append("incident incompleto (story, log, code, 4 opciones, correct, why)")
    dc = e.get("decide")
    if dc and not (opciones_ok(dc) and dc.get("q") and dc.get("kind") in ("edge", "tradeoff")):
        errs.append("decide incompleto (kind edge/tradeoff, q, 4 opciones, correct, why)")
    rf = e.get("refactor")
    if rf:
        if not (rf.get("story") and rf.get("code") and rf.get("solution") and rf.get("rules")):
            return errs + ["refactor incompleto (story, code, rules, solution)"]
        sp = mod.spec("R" + l["id"])
        g = runner.grade(rf["code"], sp, lang)
        if not all(t["ok"] for t in g.get("tests", [])) or not g.get("compiled"):
            errs.append("refactor: el código original debe aprobar las pruebas (funciona pero está mal hecho)")
        elif g.get("pass"):
            errs.append("refactor: el código original ya cumple todas las reglas (no hay nada que limpiar)")
        g = runner.grade(rf["solution"], sp, lang)
        if not g.get("pass"):
            errs.append("refactor: la solución no aprueba: " + "; ".join(
                x["label"] for x in g.get("tests", []) + g.get("checks", []) if not x["ok"])[:300])
    return errs


langs = sys.argv[1:] or [l["id"] for l in courses.LANGUAGES if l["ready"]]
bad = 0
for lang in langs:
    mod = courses.get(lang)
    ex = base.extras(mod)
    print("=== " + mod.NAME, "(sin extras.py)" if not ex else "")
    for l in mod.LESSONS:
        lid, e, errs = l["id"], ex.get(l["id"]), []
        if not e:
            errs.append("falta la lección en EXTRAS")
        else:
            p, s, h = e.get("predict"), e.get("sabotage"), e.get("hints")
            if not (isinstance(h, list) and len(h) == 3 and all(h)):
                errs.append("hints debe tener 3 textos")
            if not p or len(p.get("options", [])) != 4 or not 0 <= p.get("correct", -1) < 4:
                errs.append("predict incompleto (4 opciones y correct 0-3)")
            elif len({norm(o) for o in p["options"]}) != 4:
                errs.append("predict: opciones repetidas")
            elif not mod.META.get("preview"):
                r = runner.run_program(p["code"], p.get("stdin", ""), lang, l.get("setup", ""))
                got = norm(r.get("stdout", ""))
                if not r.get("compiled") or r.get("exit") != 0:
                    errs.append("predict: el código falla: " + (r.get("raw") or r.get("stderr") or "")[:200])
                elif got != norm(p["options"][p["correct"]]):
                    errs.append("predict: la salida real no es la opción correcta. Salida real:\n" + got[:300])
            if not s or not s.get("code") or not s.get("story") or not isinstance(s.get("bugs"), int):
                errs.append("sabotage incompleto (code, story, bugs)")
            elif norm(s["code"]) == norm(l["solution"]):
                errs.append("sabotage: es igual a la solución")
            else:
                g = runner.grade(s["code"], mod.spec(lid), lang)
                if g.get("pass"):
                    errs.append("sabotage: el código saboteado APRUEBA (debe fallar)")
            errs += pilares(mod, lang, l, e)
            texts = h if isinstance(h, list) else []
            texts = texts + [(p or {}).get("why", ""), (s or {}).get("story", "")]
            if any(not md_ok(t) for t in texts if t):
                errs.append("textos: asteriscos sueltos (rompen el formato)")
        bad += bool(errs)
        print(("OK  " if not errs else "MAL ") + lid + ("" if not errs else "  " + " | ".join(errs)))
print("problemas:", bad)
sys.exit(1 if bad else 0)
