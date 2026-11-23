# -*- coding: utf-8 -*-
"""Curso de TypeScript: tsc comprueba los tipos y el JavaScript emitido corre con Node.js; prompt() lee del cuadro de entrada."""
import os
import sys
from .lessons import WEEKS, LESSONS
from .fun import FUN, WEEK_FUN
from .checks import CHECKS
from .tests import TESTS
from .. import base

OUTPUTS = base.load_outputs(os.path.dirname(__file__))

ID = "typescript"
NAME = "TypeScript"
FILE = "main.ts"
STARTER = "// Escribe tu solución aquí\n"

META = {
    "file": FILE,
    "solFile": "solucion.ts",
    "starter": STARTER,
    "compiled": True,
    "headline": "Aprende TypeScript en 8 semanas: JavaScript con red de seguridad, hasta tu primer backend tipado",
    "stdinLabel": "lo que lee prompt()",
    "comment": "//[^\\n]*|/\\*[\\s\\S]*?\\*/",
    "keywords": "abstract any as async await boolean break case catch class const constructor continue declare default "
                "delete do else enum export extends finally for from function get if implements import in infer instanceof "
                "interface is keyof let namespace never new null number of private protected public readonly return set "
                "static string super switch this throw try type typeof undefined unknown var void while yield true false",
    "ranks": [[0, "Huevo de Tipos"], [100, "Aprendiz de Anotaciones"], [250, "Domador de Interfaces"], [420, "Mago de Uniones"],
              [600, "Arquitecto de Clases"], [800, "Ninja de Genéricos"], [1000, "Maestro TypeScript"]],
    "tool": {
        "name": "TypeScript",
        "what": "usa el compilador `tsc` incluido en la carpeta `vendor` y Node.js para ejecutar el resultado",
        "install": ["Instala **Node.js LTS** desde `nodejs.org`.", "En la carpeta `vendor` del programa ejecuta `npm install` (trae `typescript`) y reinicia el programa.",
                    "Comprueba en una terminal:"],
        "check": "node --version",
        "tip": "Fuera de este programa: `npm install -g typescript`, luego `tsc archivo.ts` y `node archivo.js`. Los tipos desaparecen al compilar.",
    },
}


def client_course():
    return base.client_course(sys.modules[__name__])


def spec(lesson_id):
    return base.spec(sys.modules[__name__], lesson_id)
