# API de la nube (cloud/api)

FastAPI + Uvicorn, PostgreSQL 16 (SQLAlchemy 2, psycopg 3, Alembic), contraseñas con argon2, tokens HMAC-SHA256.
Contrato completo en `docs/ARQUITECTURA_NUBE.md`. Reutiliza el paquete `courses` (y `runner.py`/`engines/`) del repo
sin copiarlo: en local vía `REPO_PATH` (se detecta la raíz sola), en Docker se copian a `/repo`.

## Variables (`.env.example`)
`DATABASE_URL`, `SECRET_KEY` (obligatoria), `CORS_ORIGINS` (origen de la PWA, coma-separados), `TOKEN_DAYS`,
`REGISTRATION_OPEN`, `JOB_WAIT_SECONDS` (60), `QUEUE_MAX` (50 jobs en cola/en curso -> 503), `JOBS_PER_MIN` (30 -> 429), `API_WORKERS`.

## Ejecutar
```
docker build -f cloud/api/Dockerfile -t aprende-api .        # contexto = raíz del repo
docker run --env-file cloud/api/.env -p 8000:8000 aprende-api  # migra (alembic upgrade head) y arranca
docker run --env-file cloud/api/.env aprende-api python -m app.admin create yo@correo.com --admin
```
Sin Docker: `pip install -r requirements.txt && alembic upgrade head && uvicorn app.main:app` (desde `cloud/api`).

## Admin (CLI)
`python -m app.admin create EMAIL [--name N] [--password P] [--admin]` · `reset EMAIL` · `list` · `progress EMAIL` · `delete EMAIL`.
Reset de contraseña cierra las sesiones abiertas (el token lleva una huella de la contraseña).

## Rutas (`/api`)
Las del contrato: `auth/register|login|me|password` (+ `auth/refresh` renueva el token), `health` (`mode:"cloud"`),
`course`, `state`, `answer`, `done`, `draft`, `reset`, `prefs`, `sync`, `run`, `grade`. Errores: `{"error": "..."}`
(400 datos, 401 sesión, 409 correo repetido, 413 tamaño, 429 límite, 502/504 fallo/espera del runner, 503 cola llena con `retry_after`).
Notas: `course` lleva `ETag` y `Cache-Control: public, max-age=300`. `sync` devuelve `{ok, applied, skipped, states:{lang:estado}, prefs?}`.
Las columnas `at`/`updated_at` de progreso/respuestas/borradores/prefs son milisegundos Unix del cliente.
`/api/reset` no borra `activity` (la racha es global, no por lenguaje).

## Contrato con el runner (cloud/runner)
Tabla `jobs` según la guía. Payload: `run` -> `{code, stdin, setup}` (la API ya resuelve el `setup` oculto de la lección);
`grade` -> `{code}` (el runner saca el spec con `courses.get(lang).spec(lesson)`). `result` = JSON de `runner.run_program` /
`runner.grade` tal cual; la API añade `first_pass`/`attempts` y guarda el intento al terminar. Fallo del runner: `status='error'`,
`result={"error": "..."}` (la API responde 502). Si nadie lo toma en `JOB_WAIT_SECONDS`, la API lo marca `error`/`timeout` (504).
**Tools en `/api/health`**: el runner hace upsert en la tabla extra `runner_info (key text pk, data jsonb, at timestamptz)`
con `key='tools'`, `data=runner.tools_info()`, al arrancar y cada ~5 min.

## Pruebas
Necesitan un PostgreSQL real (borra y recrea el esquema `public` de esa base, usa una desechable):
```
docker run -d --name aprende-test-pg -e POSTGRES_PASSWORD=test -e POSTGRES_DB=aprende -p 55432:5432 postgres:16
pip install -r requirements-dev.txt
python -m pytest            # TEST_DATABASE_URL para otra base
```
run/grade se prueban con un worker simulado (`tests/conftest.py: FakeWorker`).

## Liga semanal
`GET /api/league?lang=` (suma todos los lenguajes; `lang` solo se valida) y `PUT /api/league/alias {alias?, hidden?}` (409 si el alias está en uso).
XP de la semana (lunes 00:00 UTC-5) calculado en el servidor: +10 acierto (quiz/predicción), +20 lección hecha (`progress.done_at`),
+30 misión aprobada por 1.ª vez (`passed_at`), +50 semana completa. Grupos de ≤30 por tier. Cierre: `python -m app.admin league-rollover`
(idempotente; también corre solo al primer acceso tras el cierre): suben los 3 primeros con XP>0, bajan los 3 últimos (solo grupos ≥6).
Tablas: `league_members`, `league_entries`, `league_history`, `league_rollovers` (migración 0002, que añade `progress.done_at/passed_at`).
