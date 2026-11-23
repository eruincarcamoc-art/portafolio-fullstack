# -*- coding: utf-8 -*-
"""Curso de SQL: se ejecuta con SQLite (módulo sqlite3 de Python); cada lección trae sus tablas ocultas (`setup`)."""
import os
import sys
from .lessons import WEEKS, LESSONS
from .fun import FUN, WEEK_FUN
from .checks import CHECKS
from .tests import TESTS
from .. import base

OUTPUTS = base.load_outputs(os.path.dirname(__file__))

ID = "sql"
NAME = "SQL"
FILE = "main.sql"
STARTER = "-- Escribe tu consulta aquí\n"

META = {
    "file": FILE,
    "solFile": "solucion.sql",
    "starter": STARTER,
    "compiled": False,
    "noStdin": True,
    "headline": "Aprende SQL en 8 semanas: de tu primer SELECT a diseñar la base de datos de una tienda",
    "stdinLabel": "",
    "keywordsCaseInsensitive": True,
    "comment": "--[^\\n]*|\\/\\*[\\s\\S]*?\\*\\/",
    "keywords": "select from where and or not in between like is null order by group having limit offset distinct as "
                "join inner left outer on case when then else end insert into values update set delete create table "
                "primary key foreign references unique check default index view with union all exists begin commit "
                "rollback transaction drop alter asc desc autoincrement integer text real count sum avg min max",
    "ranks": [[0, "Huevo de Tabla"], [100, "Aprendiz de SELECT"], [250, "Domador de Filtros"], [420, "Mago de Agrupaciones"],
              [600, "Arquitecto de JOINs"], [800, "Ninja de Subconsultas"], [1000, "Maestro SQL"]],
    "tool": {
        "name": "SQLite",
        "what": "usa SQLite, la base de datos que ya viene dentro de Python (no hay que instalar nada más)",
        "install": ["Instala **Python 3** desde `python.org` si aún no lo tienes.", "Cierra y vuelve a abrir este programa.",
                    "Comprueba la versión de SQLite en una terminal:"],
        "check": "python -c \"import sqlite3; print(sqlite3.sqlite_version)\"",
        "tip": "Fuera de este programa puedes practicar con la herramienta `sqlite3` o con DB Browser for SQLite.",
    },
}


def client_course():
    return base.client_course(sys.modules[__name__])


def spec(lesson_id):
    return base.spec(sys.modules[__name__], lesson_id)
