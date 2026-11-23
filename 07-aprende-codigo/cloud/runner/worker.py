#!/usr/bin/env python3
"""Worker del runner en la nube: toma jobs de PostgreSQL (FOR UPDATE SKIP LOCKED), ejecuta runner.run_program /
runner.grade del repo (sin modificarlos) y guarda el resultado en jobs.result. Cada proceso que lanza el codigo del
alumno va DENTRO de nsjail (se parchea runner._run / runner.run_process aqui; runner.py queda intacto)."""
import logging
import os
import shutil
import sys
import tempfile
import threading
import time
import traceback

APP = os.environ.get("APP_DIR", "/app")
sys.path.insert(0, APP)

import psycopg2          # noqa: E402
import psycopg2.extras   # noqa: E402

import runner            # noqa: E402  (del repo)
import courses           # noqa: E402

log = logging.getLogger("worker")
DSN = os.environ.get("DATABASE_URL", "postgresql://postgres:postgres@postgres:5432/aprende")
WORKERS = int(os.environ.get("RUNNER_WORKERS", "2"))
POLL = float(os.environ.get("RUNNER_POLL", "0.4"))
STALE_SECS = int(os.environ.get("RUNNER_STALE_SECS", "120"))
JOBS_ROOT = os.environ.get("RUNNER_JOBS_ROOT", "/work/jobs")
USE_JAIL = os.environ.get("NSJAIL", "1") != "0"
NSJAIL = os.environ.get("NSJAIL_BIN", "nsjail")
JAIL_UID = int(os.environ.get("JAIL_UID", "65534"))
GO_CACHE = os.environ.get("GOCACHE_WARM", "/opt/gocache")
# Limite de memoria REAL por cgroup v2 (necesita que el contenedor pueda escribir en /sys/fs/cgroup).
CGROUP = os.environ.get("NSJAIL_CGROUP", "0") == "1"

MB = 1024 * 1024
# rlimit_as (MB de memoria virtual) por herramienta. JVM, .NET, Go y V8 reservan muchisima memoria virtual, asi que
# ahi no se usa (0 = sin limite virtual); su memoria real la acotan las banderas del propio runner (-Xmx256m,
# --max-old-space-size=256, HeapHardLimit 384 MB, GOMEMLIMIT) y, con NSJAIL_CGROUP=1, el cgroup.
AS_MB = {"python": 512, "ruby": 512, "php": 512}
CGROUP_MB = {"java": 1024, "javac": 1024, "dotnet": 1024, "go": 1024, "node": 768}   # resto: 512
CPU_SECS = 15
CPU_SECS_BY_TOOL = {"javac": 40, "dotnet": 40, "go": 60, "node": 40}   # compilar cuesta mas que ejecutar
MAX_PROCS = 64


def _tool_of(cmd):
    exe = os.path.basename(str(cmd[0]))
    for pre in ("python", "php", "ruby"):
        if exe.startswith(pre):
            return pre
    return exe


def jail_cmd(cmd, cwd):
    tool = _tool_of(cmd)
    cwd = os.path.realpath(cwd)
    j = [NSJAIL, "-Mo", "-Q", "--user", str(JAIL_UID), "--group", str(JAIL_UID), "--time_limit", "0",
         "--disable_proc",
         # sin red: espacio de nombres de red nuevo y vacio; /tmp propio; raiz de solo lectura
         "-R", "/", "-m", "none:/tmp:tmpfs:size=%d" % ((192 if tool == "go" else 64) * MB), "-m", "none:%s:tmpfs:size=4096" % JOBS_ROOT]
    if cwd.startswith(os.path.realpath(JOBS_ROOT) + os.sep):
        j += ["-B", cwd]                       # unico directorio escribible: el del job
    j += ["--cwd", cwd,
          "--rlimit_cpu", str(CPU_SECS_BY_TOOL.get(tool, CPU_SECS)), "--rlimit_nproc", str(MAX_PROCS),
          "--rlimit_nofile", "1024", "--rlimit_fsize", "256", "--rlimit_core", "0", "--rlimit_stack", "16",
          "--rlimit_as", str(AS_MB[tool]) if tool in AS_MB else "inf"]
    for k, v in (("HOME", "/tmp"), ("TMPDIR", "/tmp"), ("LANG", "C.UTF-8"), ("PATH", os.environ.get("PATH", "/usr/bin:/bin")),
                 ("DOTNET_CLI_HOME", "/tmp"), ("DOTNET_NOLOGO", "1"), ("DOTNET_CLI_TELEMETRY_OPTOUT", "1"),
                 ("DOTNET_SYSTEM_GLOBALIZATION_INVARIANT", "1"), ("DOTNET_gcServer", "0"),
                 ("GOCACHE", "/tmp/gocache"), ("GOPATH", "/tmp/gopath"), ("GOTOOLCHAIN", "local"), ("CGO_ENABLED", "0"),
                 ("GOMAXPROCS", "2"), ("GOMEMLIMIT", "400MiB"), ("GOFLAGS", "-mod=mod"),
                 ("JAVA_HOME", os.environ.get("JAVA_HOME", "")), ("DOTNET_ROOT", os.environ.get("DOTNET_ROOT", "")),
                 ("GOROOT", os.environ.get("GOROOT", "/usr/local/go"))):
        j += ["-E", "%s=%s" % (k, v)]
    if CGROUP:
        j += ["--use_cgroupv2", "--cgroupv2_mount", "/sys/fs/cgroup", "--cgroup_pids_max", str(MAX_PROCS),
              "--cgroup_mem_max", str(CGROUP_MB.get(tool, 512) * MB)]
    cmd = [str(c) for c in cmd]
    cmd[0] = shutil.which(cmd[0]) or cmd[0]   # nsjail no busca en PATH
    if tool == "go" and cmd[1:2] in (["build"], ["test"]) and os.path.isdir(GO_CACHE):
        # cache de la biblioteca estandar precalentado en la imagen: se copia al /tmp propio del job
        # (asi un alumno no puede envenenar un cache compartido).
        cmd = ["/bin/sh", "-c", 'mkdir -p /tmp/gocache && cp -a "$1"/. /tmp/gocache/ 2>/dev/null; shift; exec "$@"',
               "sh", GO_CACHE] + cmd
    return j + ["--"] + cmd


_orig_run = runner._run


def _jailed_run(cmd, cwd, stdin="", timeout=runner.TIMEOUT_RUN):
    return _orig_run(jail_cmd(cmd, cwd), cwd, stdin, timeout)


def install_jail():
    os.makedirs(JOBS_ROOT, exist_ok=True)
    os.chmod(JOBS_ROOT, 0o755)
    tempfile.tempdir = JOBS_ROOT      # los directorios de trabajo viven aqui; solo el del job se monta rw
    # runner usa su global _run; los motores usan runner.run_process (se busca al llamar): se parchean los dos.
    runner._run = _jailed_run
    runner.run_process = _jailed_run


# ---------------------------------------------------------------- cola
def connect():
    c = psycopg2.connect(DSN)
    c.autocommit = True
    return c


CLAIM = """
UPDATE jobs SET status='running', started_at=now() WHERE id = (
  SELECT id FROM jobs WHERE status='queued' ORDER BY id FOR UPDATE SKIP LOCKED LIMIT 1)
RETURNING id, kind, lang, lesson, payload"""


def requeue_stale(cur):
    """Colgados > STALE_SECS en 'running': vuelven a 'queued' una vez (marca payload._retried) y luego 'error'."""
    cur.execute("""UPDATE jobs SET status='error', finished_at=now(),
                     result=jsonb_build_object('error','El trabajo se colgo dos veces y se cancelo')
                   WHERE status='running' AND started_at < now() - make_interval(secs => %s)
                     AND COALESCE((payload->>'_retried')::boolean, false)""", (STALE_SECS,))
    cur.execute("""UPDATE jobs SET status='queued', started_at=NULL, payload = payload || '{"_retried": true}'::jsonb
                   WHERE status='running' AND started_at < now() - make_interval(secs => %s)
                     AND NOT COALESCE((payload->>'_retried')::boolean, false)""", (STALE_SECS,))


def execute(kind, lang, lesson, payload):
    code = str(payload.get("code", ""))[:100_000]
    mod = courses.get(lang)
    if mod is None or lang not in runner.ENGINES:
        return {"error": "Lenguaje desconocido: %s" % lang}
    if kind == "run":
        setup = str(payload.get("setup", ""))   # la API ya resolvio el codigo oculto de la leccion
        return runner.run_program(code, str(payload.get("stdin", ""))[:10_000], lang, setup)
    if kind == "grade":
        if not any(l["id"] == str(lesson) for l in mod.LESSONS):
            return {"error": "Leccion desconocida"}
        return runner.grade(code, mod.spec(str(lesson)), lang)
    return {"error": "Tipo de job desconocido: %s" % kind}


def process(cur, job):
    jid, kind, lang, lesson, payload = job
    t0 = time.time()
    try:
        res, status = execute(kind, lang, lesson, payload or {}), "done"
        if isinstance(res, dict) and list(res) == ["error"]:
            status = "error"
    except Exception as e:
        log.error("job %s: %s", jid, traceback.format_exc())
        res, status = {"error": "Error interno del runner: %r" % e}, "error"
    cur.execute("UPDATE jobs SET status=%s, result=%s, finished_at=now() WHERE id=%s AND status='running'",
                (status, psycopg2.extras.Json(res), jid))
    log.info("job %s %s/%s -> %s %.1fs", jid, kind, lang, status, time.time() - t0)


def loop(n):
    conn = None
    while True:
        try:
            if conn is None or conn.closed:
                conn = connect()
            cur = conn.cursor()
            cur.execute(CLAIM)
            job = cur.fetchone()
            if job:
                process(cur, job)
            else:
                time.sleep(POLL)
        except psycopg2.Error as e:
            log.warning("hilo %s: BD no disponible (%s)", n, str(e).strip()[:100])
            conn = None
            time.sleep(2)
        except Exception:
            log.error(traceback.format_exc())
            time.sleep(1)


def publish_tools(conn):
    """Herramientas para /api/health: upsert en runner_info(key='tools') (la tabla la crea la migracion de la API)."""
    cur = conn.cursor()
    data = runner.tools_info(fresh=True)
    cur.execute("""INSERT INTO runner_info(key, data, at) VALUES ('tools', %s, now())
                   ON CONFLICT (key) DO UPDATE SET data=EXCLUDED.data, at=EXCLUDED.at""", (psycopg2.extras.Json(data),))


def housekeeping():
    conn = None
    last_tools = 0
    while True:
        try:
            if conn is None or conn.closed:
                conn = connect()
            requeue_stale(conn.cursor())
            if time.time() - last_tools > 300:
                publish_tools(conn)
                last_tools = time.time()
        except Exception as e:
            log.warning("mantenimiento: %s", str(e).strip()[:100])
            conn = None
        time.sleep(15)


def main():
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    if USE_JAIL:
        install_jail()
    log.info("runner listo: %d hilos, nsjail=%s", WORKERS, USE_JAIL)
    threading.Thread(target=housekeeping, daemon=True).start()
    for i in range(WORKERS):
        threading.Thread(target=loop, args=(i,), daemon=True).start()
    while True:
        time.sleep(3600)


if __name__ == "__main__":
    main()
