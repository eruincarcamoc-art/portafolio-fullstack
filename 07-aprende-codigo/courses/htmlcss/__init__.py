# -*- coding: utf-8 -*-
"""Curso de HTML y CSS: la página se dibuja en un iframe sin scripts; el calificador analiza el DOM y las reglas CSS."""
import os
import sys
from .lessons import WEEKS, LESSONS
from .fun import FUN, WEEK_FUN
from .checks import CHECKS
from .tests import TESTS
from .. import base

OUTPUTS = base.load_outputs(os.path.dirname(__file__))

ID = "htmlcss"
NAME = "HTML y CSS"
FILE = "index.html"
STARTER = """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Mi página</title>
</head>
<body>
  <!-- Escribe tu solución aquí -->
</body>
</html>
"""

META = {
    "file": FILE,
    "solFile": "solucion.html",
    "starter": STARTER,
    "compiled": False,
    "preview": True,
    "noStdin": True,
    "comment": "<!--[\\s\\S]*?-->|\\/\\*[\\s\\S]*?\\*\\/",
    "headline": "Aprende HTML y CSS en 8 semanas: de la primera etiqueta a una landing page responsive",
    "stdinLabel": "",
    "keywords": "display position flex grid color background margin padding border width height font-size font-family "
                "transition animation transform opacity var media important hover root absolute relative fixed sticky "
                "none block inline inline-block auto solid",
    "ranks": [[0, "Huevo de Etiqueta"], [100, "Aprendiz de Párrafos"], [250, "Domador de Selectores"], [420, "Mago de Cajas"],
              [600, "Arquitecto de Layouts"], [800, "Ninja Responsive"], [1000, "Maestro HTML y CSS"]],
    "tool": {
        "name": "Navegador",
        "what": "usa el navegador de este mismo programa: tu página se dibuja al pulsar Ejecutar, sin instalar nada",
        "install": ["No necesitas instalar nada.", "Pulsa **Ejecutar** para ver tu página dibujada.", "Fuera de aquí, abre el archivo `.html` con doble clic:"],
        "check": "index.html",
        "tip": "En tu navegador, pulsa F12 para inspeccionar cualquier página: verás su HTML y su CSS.",
    },
}


def client_course():
    return base.client_course(sys.modules[__name__])


def spec(lesson_id):
    return base.spec(sys.modules[__name__], lesson_id)
