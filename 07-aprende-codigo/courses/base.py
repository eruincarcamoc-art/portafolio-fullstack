# -*- coding: utf-8 -*-
"""Partes comunes a todos los cursos. Cada curso (courses/<id>/__init__.py) define:
ID, NAME, META, WEEKS, LESSONS, FUN, WEEK_FUN, CHECKS, TESTS y OUTPUTS, y llama a estas funciones."""
import importlib
import json
import os


def load_outputs(here):
    p = os.path.join(here, "outputs.json")
    if not os.path.exists(p):
        return {}
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def extras(mod):
    """Contenido extra por lección (courses/<id>/extras.py → EXTRAS): predice la salida, caza el bug y 3 pistas."""
    try:
        return importlib.import_module(mod.__name__ + ".extras").EXTRAS
    except ModuleNotFoundError:
        return {}


def challenges(mod):
    """Desafíos de la semana (courses/<id>/challenges.py → CHALLENGES): uno por semana, cronometrado y sin ayudas."""
    try:
        return importlib.import_module(mod.__name__ + ".challenges").CHALLENGES
    except ModuleNotFoundError:
        return []


def project(mod):
    """Proyecto que se arma pieza a pieza con las misiones (courses/<id>/extras.py → PROJECT). None si no hay."""
    try:
        return getattr(importlib.import_module(mod.__name__ + ".extras"), "PROJECT", None)
    except ModuleNotFoundError:
        return None


def all_ids(mod):
    """Ids calificables: lecciones, desafíos y refactorizaciones ("R" + id de la lección)."""
    ex = extras(mod)
    return ({l["id"] for l in mod.LESSONS} | {c["id"] for c in challenges(mod)}
            | {"R" + i for i, e in ex.items() if e.get("refactor")})


def client_course(mod):
    """Lo que ve el navegador (sin pruebas ni revisiones: esas se quedan en el servidor)."""
    lessons = []
    ex = extras(mod)
    for l in mod.LESSONS:
        o = mod.OUTPUTS.get(l["id"], {})
        f = mod.FUN[l["id"]]
        e = ex.get(l["id"], {})
        lessons.append({
            "predict": e.get("predict"), "sabotage": e.get("sabotage"), "hints": e.get("hints", []),
            "incident": e.get("incident"), "decide": e.get("decide"), "piece": e.get("piece"),
            "refactor": _client_refactor(e.get("refactor")),
            "setup": l.get("setup", ""),   # código oculto (tablas de SQL): lo usan los runners del dispositivo
            "id": l["id"], "week": l["week"], "title": l["title"], "ideas": l["ideas"],
            "code": l["code"], "out": o.get("ej", ""), "stdin": l.get("stdin", ""),
            "exercise": l["exercise"], "solution": l["solution"], "solOut": o.get("sol", ""),
            "solStdin": l.get("solution_stdin", ""),
            "hook": f["hook"], "dato": f["dato"], "bug": f["bug"],
            "quiz": [{"q": q[0], "options": q[1], "correct": q[2], "why": q[3]} for q in l["quiz"]],
        })
    weeks = [{"n": n, "title": mod.WEEK_FUN[n][0], "topic": t, "badge": mod.WEEK_FUN[n][1], "goal": mod.WEEK_FUN[n][2],
              "detail": g} for n, t, g in mod.WEEKS]
    chs = [{k: c.get(k, d) for k, d in (("id", ""), ("week", 0), ("title", ""), ("statement", ""), ("minutes", 20),
                                         ("attempts", 3), ("starter", ""), ("stdin", ""), ("min_grade", 8))}
           for c in challenges(mod)]   # sin solución: el desafío no se puede "ver"
    return dict(mod.META, id=mod.ID, name=mod.NAME, weeks=weeks, lessons=lessons, challenges=chs, project=project(mod))


def _client_refactor(r):
    """Refactor sin la solución de referencia ni las expresiones de revisión (se quedan en el servidor)."""
    if not r:
        return None
    return {"story": r["story"], "code": r["code"], "smells": r.get("smells", []),
            "goals": [x[0] for x in r["rules"]]}


def setup(mod, lesson_id):
    """Código oculto de la lección (campo `setup` de la lección), por ejemplo las tablas de SQL. Vacío si no hay."""
    l = next((x for x in list(mod.LESSONS) + list(challenges(mod)) if x["id"] == lesson_id), None)
    return (l or {}).get("setup", "")


def spec(mod, lesson_id):
    """Pruebas y revisiones de estructura de una lección. "R<id>": refactor de esa lección (mismas pruebas, para
    no romper el comportamiento, y reglas de calidad con mínimo y máximo, todas obligatorias)."""
    if lesson_id.startswith("R"):
        base_id = lesson_id[1:]
        r = extras(mod)[base_id]["refactor"]
        return {"tests": mod.TESTS.get(base_id, {}), "strict": True, "setup": setup(mod, base_id),
                "checks": [{"label": x[0], "pattern": x[1], "min": x[2], "max": x[3]} for x in r["rules"]]}
    t = mod.TESTS.get(lesson_id, {})
    return {
        "tests": t,
        "checks": [{"label": c[0], "pattern": c[1], "min": c[2]} for c in mod.CHECKS.get(lesson_id, [])],
        "strict": bool(t.get("strict")),
        "setup": setup(mod, lesson_id),
    }
