#!/bin/sh
# Aplica las migraciones y arranca la API. Con argumentos ejecuta ese comando (p. ej. python -m app.admin list).
set -e
if [ "$#" -gt 0 ]; then exec "$@"; fi
alembic upgrade head
exec uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers "${API_WORKERS:-1}" --proxy-headers --forwarded-allow-ips='*'
