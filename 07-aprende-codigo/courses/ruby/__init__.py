# -*- coding: utf-8 -*-
"""Curso de Ruby: se ejecuta con el `ruby` instalado; gets lee del cuadro de entrada."""
import os
import sys
from .lessons import WEEKS, LESSONS
from .fun import FUN, WEEK_FUN
from .checks import CHECKS
from .tests import TESTS
from .. import base

OUTPUTS = base.load_outputs(os.path.dirname(__file__))

ID = "ruby"
NAME = "Ruby"
FILE = "main.rb"
STARTER = "# Escribe tu solución aquí\n"

META = {
    "file": FILE,
    "solFile": "solucion.rb",
    "starter": STARTER,
    "compiled": False,
    "headline": "Aprende Ruby en 8 semanas: del primer puts a tu primer backend",
    "stdinLabel": "lo que lee gets",
    "comment": "#[^\\n]*",
    "keywords": "alias and begin break case class def defined? do else elsif end ensure for if in module next not or redo "
                "rescue retry return self super then undef unless until when while yield true false nil puts print p gets "
                "require attr_accessor attr_reader attr_writer include extend private protected raise lambda proc loop",
    "ranks": [[0, "Huevo de Sintaxis"], [100, "Aprendiz de Variables"], [250, "Domador de Bucles"], [420, "Mago de Bloques"],
              [600, "Arquitecto de Clases"], [800, "Ninja de Excepciones"], [1000, "Maestro Ruby"]],
    "tool": {
        "name": "Ruby",
        "what": "usa el `ruby` instalado en tu equipo (el intérprete oficial, CRuby)",
        "install": ["Descarga **Ruby** desde `ruby-lang.org` (en Windows, el instalador RubyInstaller) e instálalo.",
                    "Cierra y vuelve a abrir este programa.", "Comprueba en una terminal:"],
        "check": "ruby --version",
        "tip": "Fuera de este programa ejecutas un archivo con `ruby archivo.rb`, y `irb` abre una consola para probar ideas al instante.",
    },
}


def client_course():
    return base.client_course(sys.modules[__name__])


def spec(lesson_id):
    return base.spec(sys.modules[__name__], lesson_id)
