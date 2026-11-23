# -*- coding: utf-8 -*-
"""Curso de C#: se compila con Roslyn (SDK de .NET) y Console.ReadLine() lee del cuadro de entrada."""
import os
import sys
from .lessons import WEEKS, LESSONS
from .fun import FUN, WEEK_FUN
from .checks import CHECKS
from .tests import TESTS
from .. import base

OUTPUTS = base.load_outputs(os.path.dirname(__file__))

ID = "csharp"
NAME = "C#"
FILE = "main.cs"
STARTER = "// Escribe tu solución aquí\n"

META = {
    "file": FILE,
    "solFile": "Solucion.cs",
    "starter": STARTER,
    "compiled": True,
    "headline": "Aprende C# en 8 semanas: del primer Console.WriteLine a tu primer backend",
    "stdinLabel": "lo que lee Console.ReadLine()",
    "keywords": "abstract as async await base bool break byte case catch char checked class const continue decimal default "
                "delegate do double else enum event explicit extern false finally fixed float for foreach goto if implicit in "
                "init int interface internal is lock long namespace new null object operator out override params private "
                "protected public readonly record ref return sbyte sealed short sizeof static string struct switch this throw "
                "true try typeof uint ulong unchecked unsafe ushort using var virtual void volatile when where while with yield",
    "ranks": [[0, "Huevo de Compilador"], [100, "Aprendiz de Variables"], [250, "Domador de Bucles"], [420, "Mago de Métodos"],
              [600, "Arquitecto de Clases"], [800, "Ninja de LINQ"], [1000, "Maestro C#"]],
    "tool": {
        "name": ".NET SDK",
        "what": "usa el SDK de .NET (`dotnet`) instalado en tu equipo y su compilador Roslyn",
        "install": ["Descarga el **SDK de .NET 10** desde `dotnet.microsoft.com/download` e instálalo.",
                    "Cierra y vuelve a abrir este programa.", "Comprueba en una terminal:"],
        "check": "dotnet --version",
        "tip": "Fuera de este programa creas un proyecto con `dotnet new console` y lo ejecutas con `dotnet run`. Aquí el código se compila con las sentencias de nivel superior de C# y usings implícitos (System, System.Linq, System.Collections.Generic...).",
    },
}


def client_course():
    return base.client_course(sys.modules[__name__])


def spec(lesson_id):
    return base.spec(sys.modules[__name__], lesson_id)
