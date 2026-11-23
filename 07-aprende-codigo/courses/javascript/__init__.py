# -*- coding: utf-8 -*-
"""Curso de JavaScript: se ejecuta con Node.js; prompt() lee del cuadro de entrada como en el navegador."""
import os
import sys
from .lessons import WEEKS, LESSONS
from .fun import FUN, WEEK_FUN
from .checks import CHECKS
from .tests import TESTS
from .. import base

OUTPUTS = base.load_outputs(os.path.dirname(__file__))

ID = "javascript"
NAME = "JavaScript"
FILE = "main.js"
STARTER = "// Escribe tu solución aquí\n"

META = {
    "file": FILE,
    "solFile": "solucion.js",
    "starter": STARTER,
    "compiled": False,
    "headline": "Aprende JavaScript en 8 semanas: del primer console.log a tu primer backend",
    "stdinLabel": "lo que lee prompt()",
    "keywords": "async await break case catch class const continue debugger default delete do else export extends "
                "finally for function if import in instanceof let new of return static super switch this throw try "
                "typeof var void while yield get set true false null undefined NaN Infinity",
    "ranks": [[0, "Huevo de Sintaxis"], [100, "Aprendiz de Variables"], [250, "Domador de Bucles"], [420, "Mago de Funciones"],
              [600, "Arquitecto de Objetos"], [800, "Ninja de Promesas"], [1000, "Maestro JavaScript"]],
    "tool": {
        "name": "Node.js",
        "what": "usa el `node` instalado en tu equipo (el mismo motor V8 de Chrome)",
        "install": ["Descarga **Node.js LTS** desde `nodejs.org` e instálalo.", "Cierra y vuelve a abrir este programa.",
                    "Comprueba en una terminal:"],
        "check": "node --version",
        "tip": "Fuera de este programa ejecutas un archivo con `node archivo.js`. En el navegador, abre la consola con F12.",
    },
}


def client_course():
    return base.client_course(sys.modules[__name__])


def spec(lesson_id):
    return base.spec(sys.modules[__name__], lesson_id)
