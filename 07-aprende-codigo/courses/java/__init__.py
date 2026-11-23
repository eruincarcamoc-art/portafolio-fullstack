# -*- coding: utf-8 -*-
"""Curso de Java: reúne lecciones, textos divertidos, revisiones de estructura, pruebas y salidas verificadas."""
import os
import sys
from .lessons import WEEKS, LESSONS
from .fun import FUN, WEEK_FUN
from .checks import CHECKS
from .tests import TESTS
from .. import base

OUTPUTS = base.load_outputs(os.path.dirname(__file__))

ID = "java"
NAME = "Java"
FILE = "Main.java"   # archivo donde se escribe el código del estudiante
STARTER = "public class Main {\n    public static void main(String[] args) {\n        // Escribe tu solución aquí\n    }\n}\n"

# Lo que la página necesita saber de este lenguaje.
META = {
    "file": FILE,
    "solFile": "Solucion.java",
    "starter": STARTER,
    "compiled": True,
    "headline": "Aprende Java en 8 semanas, sin morir en el intento",
    "stdinLabel": "lo que lee Scanner",
    "keywords": "abstract assert boolean break byte case catch char class const continue default do double else enum "
                "extends final finally float for if implements import instanceof int interface long new package private "
                "protected public return short static super switch this throw throws try var void while record yield "
                "true false null",
    "ranks": [[0, "Huevo de Bytecode"], [100, "Aprendiz de Variables"], [250, "Domador de Bucles"], [420, "Mago de Métodos"],
              [600, "Arquitecto de Objetos"], [800, "Ninja de Excepciones"], [1000, "Maestro Java"]],
    "tool": {
        "name": "JDK",
        "what": "usa el `javac` y el `java` instalados en tu equipo",
        "install": ["Descarga **Temurin 21** desde `adoptium.net` e instálalo.", "Cierra y vuelve a abrir este programa.",
                    "Comprueba en una terminal:"],
        "check": "java -version\njavac -version",
        "tip": "Atajo sin editor: `java Main.java` compila y ejecuta un archivo en un solo paso.",
    },
}


def client_course():
    return base.client_course(sys.modules[__name__])


def spec(lesson_id):
    return base.spec(sys.modules[__name__], lesson_id)
