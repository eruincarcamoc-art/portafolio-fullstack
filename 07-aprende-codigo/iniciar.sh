#!/bin/sh
cd "$(dirname "$0")" || exit 1
if command -v python3 >/dev/null 2>&1; then
  exec python3 server.py
elif command -v python >/dev/null 2>&1; then
  exec python server.py
else
  echo "No encontré Python 3. Instálalo desde https://www.python.org/downloads/ y vuelve a ejecutar este archivo."
  exit 1
fi
