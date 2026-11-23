# -*- coding: utf-8 -*-
"""Curso de Python: se ejecuta con el mismo Python del servidor; input() lee del cuadro de entrada."""
import os
import sys
from .lessons import WEEKS, LESSONS
from .fun import FUN, WEEK_FUN
from .checks import CHECKS
from .tests import TESTS
from .. import base

OUTPUTS = base.load_outputs(os.path.dirname(__file__))

ID = "python"
NAME = "Python"
FILE = "main.py"
STARTER = "# Escribe tu solución aquí\n"

META = {
    "file": FILE,
    "solFile": "solucion.py",
    "starter": STARTER,
    "compiled": False,
    "headline": "Aprende Python en 8 semanas: del primer print a tu primer backend",
    "stdinLabel": "lo que lee input()",
    "comment": "#[^\\n]*",
    "keywords": "and as assert async await break class continue def del elif else except finally for from global if import "
                "in is lambda nonlocal not or pass raise return try while with yield match case True False None",
    "ranks": [[0, "Huevo de Sintaxis"], [100, "Aprendiz de Variables"], [250, "Domador de Bucles"], [420, "Mago de Funciones"],
              [600, "Arquitecto de Clases"], [800, "Ninja de Excepciones"], [1000, "Maestro Python"]],
    "tool": {
        "name": "Python",
        "what": "usa el mismo `python` que ejecuta este programa (el intérprete oficial, CPython)",
        "install": ["Descarga **Python 3** desde `python.org` e instálalo (marca \"Add Python to PATH\").",
                    "Cierra y vuelve a abrir este programa.",
                    "Comprueba en una terminal:"],
        "check": "python --version",
        "tip": "Fuera de este programa ejecutas un archivo con `python archivo.py`. Para probar ideas rápido, escribe `python` y usa la consola interactiva.",
    },
}


def client_course():
    return base.client_course(sys.modules[__name__])


def spec(lesson_id):
    return base.spec(sys.modules[__name__], lesson_id)
