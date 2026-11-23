# -*- coding: utf-8 -*-
"""Curso de Go: se compila con `go build` y se ejecuta el binario; la entrada se lee de os.Stdin."""
import os
import sys
from .lessons import WEEKS, LESSONS
from .fun import FUN, WEEK_FUN
from .checks import CHECKS
from .tests import TESTS
from .. import base

OUTPUTS = base.load_outputs(os.path.dirname(__file__))

ID = "go"
NAME = "Go"
FILE = "main.go"
STARTER = "package main\n\nfunc main() {\n\t// Escribe tu solución aquí\n}\n"

META = {
    "file": FILE,
    "solFile": "solucion.go",
    "starter": STARTER,
    "compiled": True,
    "headline": "Aprende Go en 8 semanas: del primer fmt.Println a tu primer backend",
    "stdinLabel": "lo que lee bufio.Scanner (os.Stdin)",
    "keywords": "break case chan const continue default defer else fallthrough for func go goto if import interface map "
                "package range return select struct switch type var true false nil iota int float64 string bool error any rune byte",
    "ranks": [[0, "Huevo de Gopher"], [100, "Aprendiz de Variables"], [250, "Domador de Bucles"], [420, "Mago de Funciones"],
              [600, "Arquitecto de Structs"], [800, "Ninja de Goroutines"], [1000, "Maestro Go"]],
    "tool": {
        "name": "Go",
        "what": "usa el compilador `go` instalado en tu equipo (compila tu código a un ejecutable real)",
        "install": ["Descarga **Go** desde `go.dev/dl` e instálalo.", "Cierra y vuelve a abrir este programa.",
                    "Comprueba en una terminal:"],
        "check": "go version",
        "tip": "Fuera de este programa ejecutas un archivo con `go run main.go` y le das formato con `gofmt`. La primera compilación tarda un poco más.",
    },
}


def client_course():
    return base.client_course(sys.modules[__name__])


def spec(lesson_id):
    return base.spec(sys.modules[__name__], lesson_id)
