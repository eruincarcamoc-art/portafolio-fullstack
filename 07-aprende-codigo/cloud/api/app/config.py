# -*- coding: utf-8 -*-
"""Configuración por variables de entorno (ver .env.example)."""
import os
import sys

VERSION = "1.0-cloud"


def _int(name, default):
    return int(os.environ.get(name, default))


DATABASE_URL = os.environ.get("DATABASE_URL", "postgresql+psycopg://aprende:aprende@localhost:5432/aprende")
SECRET_KEY = os.environ.get("SECRET_KEY", "")
CORS_ORIGINS = [o.strip().rstrip("/") for o in os.environ.get("CORS_ORIGINS", "").split(",") if o.strip()]
TOKEN_DAYS = _int("TOKEN_DAYS", 30)
JOB_WAIT_SECONDS = _int("JOB_WAIT_SECONDS", 60)
QUEUE_MAX = _int("QUEUE_MAX", 50)             # jobs en cola a partir de los cuales se responde 503
JOBS_PER_MIN = _int("JOBS_PER_MIN", 30)       # por usuario
REGISTRATION_OPEN = os.environ.get("REGISTRATION_OPEN", "1") not in ("0", "false", "no")
MAX_CODE = 100_000
MAX_STDIN = 10_000

# El paquete `courses` (y runner.py / engines/) vive en la raíz del repo: se reutiliza sin copiarlo.
_REPO = os.environ.get("REPO_PATH") or os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO not in sys.path:
    sys.path.insert(0, _REPO)
