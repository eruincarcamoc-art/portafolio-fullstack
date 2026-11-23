# Arquitectura en la nube (móvil + 100 usuarios) — guía para los agentes

Regla de oro: **lo más barato posible** y sin piezas de pago evitables. Todo open source. Una sola máquina.

## Piezas
```
Teléfono / PC (PWA en public/)  ──HTTPS──▶  Caddy (TLS gratis)  ──▶  api (FastAPI, cloud/api/)
   │ ejecuta EN EL DISPOSITIVO: JS, TS, Python, SQL, HTML/CSS            │  PostgreSQL 16 (Docker, misma máquina)
   │ (public/runners/, WebAssembly)                                     │  tabla jobs (cola con SKIP LOCKED)
   └ copia local offline: IndexedDB + cola de cambios                   └▶ runner (cloud/runner/): saca jobs, ejecuta y
                                                                             califica con runner.py/engines/courses en
                                                                             sandbox nsjail (sin red, límites)
```
- Instancia: EC2 **t4g.small** (ARM64, 2 GB + 2 GB swap), Ubuntu 24.04, EBS gp3 20 GB, Elastic IP. Todo por docker compose.
- Copias: `pg_dump` diario comprimido a un bucket S3 (retención 14 días). Nada de RDS, Redis, Cognito ni SES por ahora.
- El modo **local** actual (server.py + SQLite + instalador) DEBE seguir funcionando igual. La nube es un modo adicional.

## Contrato de la API (igual que la local + cuentas) — base `/api`
Todas las respuestas JSON. Autenticación: `Authorization: Bearer <token>` (token firmado HMAC-SHA256, 30 días, renovable;
contraseñas con bcrypt/argon2). Las rutas de curso y estado son las MISMAS que en server.py, para que la página no cambie.
- `POST /api/auth/register {email, password, name}` → `{token, user}`; `POST /api/auth/login` → `{token, user}`;
  `GET /api/auth/me`; `POST /api/auth/password` (cambiar). Recuperación de contraseña: por ahora un admin la resetea (CLI).
- `GET /api/health` (sin auth) → igual que local: `{version, tools, languages, db}`; `tools` = herramientas del runner.
- `GET /api/course?lang=` (sin auth, cacheable) → mismo JSON que `courses.<lang>.client_course()` (incluye extras).
- `GET /api/state?lang=` → mismo formato que `db.get_state(lang)` pero del usuario.
- `POST /api/answer|done|draft|reset` → mismos cuerpos que server.py.
- `GET/POST /api/prefs` → `{lives, lives_at, gems, goal, sound, theme, ...}` (JSON libre por usuario, último gana).
- `POST /api/sync {events:[{id(uuid), at(ms), type: answer|done|draft|prefs, lang, lesson, ...}]}` → aplica en orden,
  idempotente por `id`; conflicto = gana el `at` más reciente. Devuelve el estado de los lenguajes tocados.
- `POST /api/run {lang, lesson?, code, stdin}` y `POST /api/grade {lang, lesson, code}` → encolan un job y esperan
  (long-poll, máx 60 s) el resultado; mismo JSON de resultado que runner.run_program / runner.grade (+ `first_pass`,
  `attempts` en grade). Si la cola está llena: 503 `{error, retry_after}`. Límite: 30 jobs/min por usuario.
- Admin (CLI `python -m app.admin`): crear/resetear usuario, listar progreso por usuario (base de un panel futuro).

## Base de datos (PostgreSQL, migraciones con Alembic)
`users(id uuid pk, email unique, name, pass_hash, created_at, is_admin)`;
`progress(user_id, lang, lesson, done, passed, best_score, attempts, updated_at, pk(user_id,lang,lesson))`;
`answers(user_id, lang, lesson, q, choice, at, pk(user_id,lang,lesson,q))`; `drafts(user_id, lang, lesson, code, at, pk)`;
`submissions(id, user_id, lang, lesson, code, score, passed, report jsonb, at)` (se guardan las últimas 20 por lección);
`activity(user_id, day, pk)`; `prefs(user_id pk, data jsonb, at)`; `sync_events(id uuid pk, user_id, at)`;
`jobs(id bigserial, user_id, kind run|grade, lang, lesson, payload jsonb, status queued|running|done|error, result jsonb,
created_at, started_at, finished_at)` + índice en (status, id). Todas las FK a users con ON DELETE CASCADE.

## Runner (cloud/runner/)
- Imagen Docker multi-arquitectura (arm64 prioritaria) con: Python 3.12, Node LTS + TypeScript (vendor/), Temurin JDK 21,
  .NET SDK 10, Go, Ruby, PHP 8.4 (+mbstring), nsjail. Copia `runner.py`, `engines/`, `courses/` del repo (sin tocarlos).
- Bucle: `SELECT ... FROM jobs WHERE status='queued' ORDER BY id FOR UPDATE SKIP LOCKED LIMIT 1`; N hilos = `RUNNER_WORKERS`
  (por defecto 2). Ejecuta `runner.run_program` / `runner.grade` con el código del usuario DENTRO de nsjail: sin red,
  usuario sin privilegios, /tmp propio, 512 MB, 15 s CPU, 64 procesos, sistema de archivos de solo lectura salvo el
  directorio de trabajo. Si un compilador necesita más memoria (JDK/.NET), ajusta límites por lenguaje y documenta.
- Jobs colgados > 2 min vuelven a `queued` una vez y luego `error`.

## PWA (public/)
- `manifest.webmanifest` (marca Bilsop, iconos desde public/img/bilsop-icon-512.png), `sw.js` (caché de la app, cursos y
  runtimes WASM; estrategia stale-while-revalidate para cursos), pantalla de entrar/registrarse, `API_BASE` configurable.
- Modo se detecta: si `/api/health` responde con `mode:"local"` (server.py) → modo local sin cuentas (como hoy); si
  `mode:"cloud"` → exige sesión. (server.py devolverá `mode:"local"`; la API de la nube `mode:"cloud"`.)
- Offline: todo cambio va a IndexedDB + cola `sync_events`; se envía a `/api/sync` al recuperar conexión. Vidas, gemas,
  meta, sonido y tema pasan de localStorage a `prefs` (servidor en nube; tabla local en SQLite en modo local).
- Ejecutar: JS, TS, Python, SQL, HTML/CSS con `public/runners/` (en el dispositivo, sin red, funciona offline);
  el resto y TODAS las calificaciones (`grade`) van al servidor (necesitan conexión; mostrar aviso claro si no hay).

## Runners en el dispositivo (public/runners/)
`window.LocalRun = { supports(lang), async run(lang, code, stdin, setup) }` → MISMO JSON que `/api/run`
(`compiled, stdout, stderr, exit, timeout, ms, errors[{line,msg,code,hint}], hint`). Cada uno en un Web Worker con
límite de tiempo (10 s, se termina el worker). JS: Worker + `prompt()` sobre stdin. TS: compilador `typescript.js`
(de vendor/) → JS. Python: Pyodide. SQL: sql.js (SQLite WASM) con `setup` + tablas de texto con el MISMO formato que
engines/sql.py. HTML/CSS: lo hace ya la vista previa. Archivos de terceros en `public/vendor/` (self-host, CSP 'self';
añade `'wasm-unsafe-eval'` al script-src del CSP en la nube y en server.py solo si hace falta, y documéntalo).

## Despliegue (cloud/deploy/)
docker-compose (caddy, api, runner, postgres, backup), `.env.example`, Terraform para EC2 t4g.small + SG (80/443 y SSH
solo desde una IP) + EIP + bucket S3 de copias + rol IAM mínimo, `user-data` que instala Docker y levanta todo, y
`DESPLIEGUE.md` paso a paso en español. **No ejecutar `terraform apply` ni crear recursos en AWS** (lo hace el usuario).

## Reglas para todos los agentes
- Solo tocas TUS archivos (se indican en tu tarea). Si necesitas algo de otro, dilo en tu informe.
- No toques `data/aprende.db` ni el servidor del usuario en el puerto 8765. Pruebas con puertos 8790-8799 y bases de prueba.
- Ahorra tokens: lee por partes, filtra salidas largas a archivos del scratchpad.
- Informe final ≤ 200 palabras: archivos, cómo se probó, pendientes y lo que necesites de otros.
