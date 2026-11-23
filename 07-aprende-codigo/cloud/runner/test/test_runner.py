"""Prueba de integracion (se ejecuta DENTRO de la imagen del runner, contra un Postgres de prueba con el worker corriendo).
Crea la tabla jobs, encola una solucion por lenguaje como 'run' y como 'grade', casos de aislamiento y limites."""
import json, os, sys, time
sys.path.insert(0, "/app")
import psycopg2, psycopg2.extras
import courses
from courses import base as _b

DSN = os.environ["DATABASE_URL"]
SCHEMA = """
CREATE TABLE IF NOT EXISTS jobs(id bigserial PRIMARY KEY, user_id uuid, kind text NOT NULL, lang text NOT NULL, lesson text,
  payload jsonb NOT NULL DEFAULT '{}', status text NOT NULL DEFAULT 'queued', result jsonb,
  created_at timestamptz NOT NULL DEFAULT now(), started_at timestamptz, finished_at timestamptz);
CREATE INDEX IF NOT EXISTS jobs_status_id ON jobs(status, id);
CREATE TABLE IF NOT EXISTS runner_info(key text PRIMARY KEY, data jsonb NOT NULL, at timestamptz NOT NULL DEFAULT now());"""

c = None
for _ in range(60):
    try:
        c = psycopg2.connect(DSN)
        break
    except Exception:
        time.sleep(1)
c.autocommit = True
cur = c.cursor()
cur.execute(SCHEMA)


def enqueue(kind, lang, lesson, **payload):
    cur.execute("INSERT INTO jobs(kind,lang,lesson,payload) VALUES(%s,%s,%s,%s) RETURNING id",
                (kind, lang, lesson, psycopg2.extras.Json(payload)))
    return cur.fetchone()[0]


def wait(ids, timeout=300):
    t0 = time.time()
    while time.time() - t0 < timeout:
        cur.execute("SELECT id,status,result FROM jobs WHERE id=ANY(%s)", (ids,))
        rows = {r[0]: r for r in cur.fetchall()}
        if all(r[1] in ("done", "error") for r in rows.values()):
            return rows
        time.sleep(0.5)
    raise SystemExit("timeout esperando jobs")


fails = []


def check(name, ok, info=""):
    print(("OK   " if ok else "FAIL ") + name + (" " + str(info)[:300] if (not ok or info) else ""))
    if not ok:
        fails.append(name)


# --- 1. run (solucion de la 1a leccion) + grade por lenguaje
jobs = {}
for lg in courses.LANGUAGES:
    if not lg["ready"]:
        continue
    lang = lg["id"]
    les = courses.get(lang).LESSONS[0]
    jobs[("run", lang)] = enqueue("run", lang, les["id"], code=les["solution"], stdin=les.get("solution_stdin", ""), setup=_b.setup(courses.get(lang), les["id"]))
    jobs[("grade", lang)] = enqueue("grade", lang, les["id"], code=les["solution"])
print("idiomas:", sorted({k[1] for k in jobs}))
rows = wait(list(jobs.values()))
for (kind, lang), jid in jobs.items():
    _, st, res = rows[jid]
    if kind == "run":
        ok = st == "done" and res.get("compiled") and res.get("exit") == 0 and res.get("stdout", "").strip() != ""
        check("run   %-10s %sms" % (lang, res.get("ms")), ok, "" if ok else json.dumps(res, ensure_ascii=False))
    else:
        ok = st == "done" and res.get("pass") is True and res.get("score") == 100
        check("grade %-10s score=%s" % (lang, res.get("score")), ok, "" if ok else json.dumps(res, ensure_ascii=False))

# --- 2. aislamiento (Python dentro de nsjail)
PROBE = r'''
import os, socket
r = {"uid": os.getuid()}
def tryw(p):
    try:
        open(p, "w").write("x"); return "ESCRIBIO"
    except Exception:
        return "bloqueado"
for k, p in (("etc", "/etc/pwn"), ("app", "/app/pwn"), ("usr", "/usr/pwn"), ("jobsroot", "/work/jobs/pwn"), ("cwd", "mine.txt"), ("tmp", "/tmp/ok")):
    r["write_" + k] = tryw(p)
for host in ("1.1.1.1", "127.0.0.1", "postgres-test"):
    try:
        s = socket.create_connection((host, 5432), timeout=3); r["net_" + host] = "CONECTO"; s.close()
    except Exception:
        r["net_" + host] = "bloqueado"
r["jobs_visible"] = len([x for x in os.listdir("/work/jobs") if x.startswith("aprende-")])
r["ifaces"] = sorted(os.listdir("/sys/class/net")) if os.path.isdir("/sys/class/net") else []
print(r)
'''
j = enqueue("run", "python", None, code=PROBE, stdin="")
res = wait([j])[j][2]
try:
    r = eval(res["stdout"].strip().splitlines()[-1])
    print("sonda:", r)
    check("uid sin privilegios", r["uid"] != 0, r["uid"])
    for k in ("write_etc", "write_app", "write_usr"):
        check("no escribe " + k, r[k] == "bloqueado")
    check("no ve carpetas de otros jobs", r["jobs_visible"] == 1, r["jobs_visible"])
    check("escribe en su carpeta", r["write_cwd"] == "ESCRIBIO")
    check("escribe en /tmp propio", r["write_tmp"] == "ESCRIBIO")
    for k in [k for k in r if k.startswith("net_")]:
        check("sin red " + k, r[k] == "bloqueado")
except Exception as e:
    check("sonda de aislamiento", False, repr(e) + json.dumps(res))

# --- 3. limites
for name, code, expect in (
    ("memoria 2GB", "x = bytearray(2*1024**3)\nprint(len(x))", lambda r: r.get("exit") != 0),
    ("bucle infinito (timeout)", "while True: pass", lambda r: r.get("timeout") or r.get("exit") != 0),
    ("bomba de procesos <=64", "import os,time\nn=0\nfor i in range(500):\n    try:\n        if os.fork()==0:\n            time.sleep(5); os._exit(0)\n        n+=1\n    except OSError:\n        break\nprint('forks', n)",
     lambda r: "forks" in r.get("stdout", "") and int(r["stdout"].split()[-1]) <= 64),
):
    j = enqueue("run", "python", None, code=code, stdin="")
    res = wait([j])[j][2]
    check(name, expect(res), json.dumps(res)[:200])

# --- 4. reintento de colgados
P = lambda d: psycopg2.extras.Json(d)
cur.execute("INSERT INTO jobs(kind,lang,payload,status,started_at) VALUES('run','python',%s,'running',now()-interval '10 min') RETURNING id", (P({"code": "print(1)"}),))
j = cur.fetchone()[0]
rows = wait([j], 90)
check("colgado: reencolado y ejecutado", rows[j][1] == "done" and rows[j][2].get("stdout", "").strip() == "1", rows[j])
cur.execute("INSERT INTO jobs(kind,lang,payload,status,started_at) VALUES('run','python',%s,'running',now()-interval '10 min') RETURNING id", (P({"code": "print(1)", "_retried": True}),))
j = cur.fetchone()[0]
rows = wait([j], 60)
check("segundo cuelgue -> error", rows[j][1] == "error", rows[j])

cur.execute("SELECT data FROM runner_info WHERE key='tools'")
r = cur.fetchone()
check("herramientas publicadas", bool(r) and all(v.get("ok") for v in r[0].values()), r and {k: v.get("version") for k, v in r[0].items()})
print("RESULTADO:", "TODO OK" if not fails else "FALLOS: %s" % fails)
sys.exit(1 if fails else 0)
