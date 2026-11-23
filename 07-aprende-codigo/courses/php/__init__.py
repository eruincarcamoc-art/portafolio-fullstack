# -*- coding: utf-8 -*-
"""Curso de PHP: se ejecuta con el `php` instalado; la entrada se lee con fgets(STDIN)."""
import os
import sys
from .lessons import WEEKS, LESSONS
from .fun import FUN, WEEK_FUN
from .checks import CHECKS
from .tests import TESTS
from .. import base

OUTPUTS = base.load_outputs(os.path.dirname(__file__))

ID = "php"
NAME = "PHP"
FILE = "main.php"
STARTER = "<?php\n// Escribe tu solución aquí\n"

META = {
    "file": FILE,
    "solFile": "solucion.php",
    "starter": STARTER,
    "compiled": False,
    "comment": "\\/\\/[^\\n]*|#[^\\n]*|\\/\\*[\\s\\S]*?\\*\\/",
    "headline": "Aprende PHP en 8 semanas: del primer echo a tu primer backend",
    "stdinLabel": "lo que lee fgets(STDIN)",
    "keywords": "abstract and array as break case catch class clone const continue default do echo else elseif empty enum "
                "extends final finally fn for foreach function if implements include instanceof interface isset list match "
                "namespace new or print private protected public readonly require return static switch throw trait try "
                "unset use var while yield true false null self parent int float string bool void mixed",
    "ranks": [[0, "Huevo de Sintaxis"], [100, "Aprendiz de Variables"], [250, "Domador de Bucles"], [420, "Mago de Funciones"],
              [600, "Arquitecto de Clases"], [800, "Cazador de Excepciones"], [1000, "Maestro PHP"]],
    "tool": {
        "name": "PHP",
        "what": "usa el `php` instalado en tu equipo (el mismo motor que mueve gran parte de la web)",
        "install": ["Descarga **PHP** desde `php.net` (o instala XAMPP) y agrégalo al PATH.", "Cierra y vuelve a abrir este programa.",
                    "Comprueba en una terminal:"],
        "check": "php --version",
        "tip": "Fuera de este programa ejecutas un archivo con `php archivo.php`. Tu código siempre empieza con `<?php`.",
    },
}


def client_course():
    return base.client_course(sys.modules[__name__])


def spec(lesson_id):
    return base.spec(sys.modules[__name__], lesson_id)
