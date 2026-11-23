# -*- coding: utf-8 -*-
"""Registro de cursos. Un lenguaje queda listo solo cuando existen courses/<id>/__init__.py y su motor
(runner.ENGINES: Java y JavaScript en runner.py, el resto en engines/<id>.py). El orden es la ruta fullstack sugerida."""
import importlib
import os

import runner

_HERE = os.path.dirname(os.path.abspath(__file__))
LANGUAGES = [
    {"id": "java", "name": "Java", "area": "Backend"},
    {"id": "javascript", "name": "JavaScript", "area": "Frontend y backend"},
    {"id": "htmlcss", "name": "HTML y CSS", "area": "Frontend"},
    {"id": "sql", "name": "SQL", "area": "Bases de datos"},
    {"id": "python", "name": "Python", "area": "Backend"},
    {"id": "typescript", "name": "TypeScript", "area": "Frontend y backend"},
    {"id": "csharp", "name": "C#", "area": "Backend"},
    {"id": "php", "name": "PHP", "area": "Backend"},
    {"id": "go", "name": "Go", "area": "Backend"},
    {"id": "ruby", "name": "Ruby", "area": "Backend"},
]
for _l in LANGUAGES:
    _l["ready"] = os.path.isfile(os.path.join(_HERE, _l["id"], "__init__.py")) and _l["id"] in runner.ENGINES


def get(lang):
    if not any(l["id"] == lang and l["ready"] for l in LANGUAGES):
        return None
    return importlib.import_module(f"courses.{lang}")
