# -*- coding: utf-8 -*-
"""Motor SQL: SQLite mediante el módulo sqlite3 de Python (sin instalar nada).
Un script auxiliar (corre con sys.executable) crea una BD en memoria, ejecuta setup.sql y luego las sentencias del
estudiante una por una. Modos: check (build), run (imprime tablas), test (harness)."""
import json
import os
import re
import sqlite3
import sys

import runner

HINTS = [
    (r'near "from": syntax error', "Hay un error justo antes de FROM: ¿sobra una coma después de la última columna o falta alguna columna?"),
    (r'near ",": syntax error', "Hay una coma que sobra o falta una columna o un valor junto a ella."),
    (r'near "\)": syntax error', "Hay un paréntesis `)` de más, o falta algo antes de cerrarlo."),
    (r'near "where": syntax error', "Revisa lo que va antes de WHERE: ¿falta el nombre de la tabla o sobra una coma?"),
    (r'near "(group|order|having|limit)": syntax error', "Las cláusulas van en este orden: SELECT, FROM, WHERE, GROUP BY, HAVING, ORDER BY, LIMIT."),
    (r'near "(select|insert|update|delete|create)": syntax error', "Seguramente falta el `;` al final de la sentencia anterior."),
    (r"incomplete input", "La sentencia quedó a medias: falta el `;` final, o cerrar un paréntesis o unas comillas."),
    (r"unrecognized token", "Hay unas comillas sin cerrar o un carácter extraño (¿comillas tipográficas “ ” copiadas de un documento?). Los textos van con comillas simples 'así'."),
    (r"syntax error", "SQL no entendió la sentencia: revisa comas, paréntesis, comillas y que termine en `;`."),
    (r"no such (table|view|index)", "Esa tabla (o vista, o índice) no existe. Revisa cómo se escribe su nombre en el enunciado."),
    (r"no such column", "Esa columna no existe en la tabla. Revisa su nombre; si querías un texto, va entre comillas simples 'así'."),
    (r"ambiguous column name", "Ese nombre de columna está en más de una tabla: ponle el alias de la tabla delante, como `c.id`."),
    (r"no such function", "SQLite no conoce esa función. Revisa cómo se escribe (COUNT, SUM, AVG, ROUND, UPPER...)."),
    (r"misuse of aggregate|aggregate functions are not allowed", "No puedes usar COUNT, SUM, AVG... en WHERE: para filtrar por un agregado usa HAVING (después de GROUP BY)."),
    (r"UNIQUE constraint failed", "Ese valor ya existe en una columna que debe ser única (UNIQUE o clave primaria)."),
    (r"NOT NULL constraint failed", "Esa columna no acepta NULL: te falta darle un valor en el INSERT."),
    (r"FOREIGN KEY constraint failed", "Esa clave foránea apunta a una fila que no existe (o la fila que borras aún está referenciada)."),
    (r"CHECK constraint failed", "El valor no cumple la regla CHECK de la tabla."),
    (r"table \S+ has \d+ columns? but \d+ values? (was|were) supplied|values for \d+ columns?", "La cantidad de valores no coincide con la de columnas. Nombra las columnas: INSERT INTO tabla (a, b) VALUES (1, 2)."),
    (r"already exists", "Ya existe una tabla, vista o índice con ese nombre."),
    (r"within a transaction|no transaction is active", "Cada BEGIN se cierra con un COMMIT o un ROLLBACK; no abras otra transacción antes ni cierres una que no abriste."),
    (r"sub-select returns \d+ columns|only a single result allowed", "La subconsulta debe devolver exactamente una columna."),
    (r"ORDER BY term|GROUP BY term", "Ese ORDER BY (o GROUP BY) usa un nombre o número de columna que no existe en el SELECT."),
    (r"datatype mismatch", "Un valor no es del tipo que la columna exige."),
    (r"interrupted", "La consulta trabajó demasiado: ¿falta una condición de parada o un JOIN sin ON?"),
]


def hint(stderr):
    for pat, h in HINTS:
        if re.search(pat, stderr or "", re.I):
            return h
    return None


SCRIPT = r'''
import sys, os, re, json, sqlite3
sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
mode = sys.argv[1]
LEAD = re.compile(r"^(?:\s|--[^\n]*|/\*[\s\S]*?\*/)*")

def split(text):
    out = []; buf = []; line = 1; start = 1
    for ch in text:
        buf.append(ch)
        if ch == "\n":
            line += 1
        if ch == ";":
            s = "".join(buf)
            if sqlite3.complete_statement(s):
                out.append((start, s)); buf = []; start = line
        if not buf:
            start = line
    rest = "".join(buf)
    if LEAD.sub("", rest).strip():
        out.append((start, rest))
    res = []
    for st, s in out:
        lead = LEAD.match(s).group(0)
        body = s[len(lead):].strip()
        if body:
            res.append((st + lead.count("\n"), body))
    return res

def read(p):
    return open(p, encoding="utf-8").read() if os.path.exists(p) else ""

def fmt(v):
    if v is None: return "NULL"
    if isinstance(v, float): return repr(round(v, 6))
    if isinstance(v, bytes): return "<blob>"
    return str(v)

def table(cols, rows):
    shown = rows[:50]
    cells = [[fmt(v) for v in r] for r in shown]
    w = [max([len(str(c))] + [len(r[i]) for r in cells]) for i, c in enumerate(cols)]
    num = [all(isinstance(r[i], (int, float)) for r in shown if r[i] is not None) for i in range(len(cols))]
    def line(vals, head=False):
        return " | ".join((str(v).rjust(w[i]) if (num[i] and not head) else str(v).ljust(w[i])) for i, v in enumerate(vals)).rstrip()
    out = [line(cols, True), "-+-".join("-" * x for x in w)]
    out += [line(r) for r in cells]
    n = len(rows)
    if n > 50: out.append("... (se muestran las primeras 50)")
    out.append("(%d fila%s)" % (n, "" if n == 1 else "s"))
    return "\n".join(out)

def errinfo(line, stmt, msg):
    off = 0
    m = re.search(r'near "([^"]+)"', msg) or re.search(r"no such (?:table|column): (\S+)", msg)
    if m:
        i = stmt.find(m.group(1))
        if i >= 0: off = stmt[:i].count("\n")
    lines = stmt.splitlines() or [""]
    return {"file": "main.sql", "line": line + off, "msg": msg, "code": lines[min(off, len(lines) - 1)].strip()}

con = sqlite3.connect(":memory:", isolation_level=None)
con.execute("PRAGMA foreign_keys = ON")
for _, s in split(read("setup.sql")):
    con.execute(s)
cnt = [0]
def prog():
    cnt[0] += 1
    return 1 if cnt[0] > 30000 else 0
con.set_progress_handler(prog, 1000)

selects = []; error = None
for line, stmt in split(read("main.sql")):
    cnt[0] = 0
    try:
        cur = con.execute(stmt)
        if cur.description is not None:
            rows = cur.fetchall(); selects.append(rows)
            if mode == "run":
                print(table([d[0] for d in cur.description], rows)); print()
        elif mode == "run":
            kw = re.match(r"\w+", stmt).group(0).upper()
            if kw in ("INSERT", "UPDATE", "DELETE", "REPLACE"):
                print("%d fila(s) afectada(s)" % cur.rowcount)
            else:
                print("Listo (%s)." % kw)
            print()
    except Exception as e:
        error = errinfo(line, stmt, str(e)); break

if mode == "check":
    print(json.dumps({"errors": [error] if error else []}, ensure_ascii=False))
    sys.exit(0)
if mode == "run":
    if error:
        sys.stderr.write("main.sql:%d: %s\n%s\n" % (error["line"], error["msg"], error["code"])); sys.exit(1)
    sys.exit(0)

def num(x): return isinstance(x, (int, float)) and not isinstance(x, bool)
def same(a, b):
    if len(a) != len(b): return False
    for ra, rb in zip(a, b):
        if len(ra) != len(rb): return False
        for x, y in zip(ra, rb):
            if num(x) and num(y):
                if abs(x - y) > 1e-6: return False
            elif x != y: return False
    return True
def key(r): return json.dumps([round(v, 6) if isinstance(v, float) else v for v in r], ensure_ascii=False, default=str)
def show(rows):
    s = json.dumps([[round(v, 6) if isinstance(v, float) else v for v in r] for r in rows], ensure_ascii=False, default=str)
    s = s.replace("|", "/").replace("\n", " ")
    return s if len(s) < 300 else s[:300] + "..."

if error:
    print("@@LOAD|main.sql:%d: %s" % (error["line"], error["msg"])); sys.exit(0)
tests = json.load(open("_tests.json", encoding="utf-8"))

def fresh(setup):
    c = sqlite3.connect(":memory:", isolation_level=None)
    c.execute("PRAGMA foreign_keys = ON")
    for _, s in split(setup):
        c.execute(s)
    return c

ALT = {}
def alt_state(setup):
    """Base alternativa: vuelve a ejecutar TODO el SQL del estudiante sobre otro setup. -> (conexión, SELECTs, error, base limpia)"""
    if setup not in ALT:
        c = fresh(setup); sel = []; err = None
        c.set_progress_handler(prog, 1000)
        for line, stmt in split(read("main.sql")):
            cnt[0] = 0
            try:
                cur = c.execute(stmt)
                if cur.description is not None:
                    sel.append(cur.fetchall())
            except Exception as e:
                err = str(e); break
        ALT[setup] = (c, sel, err, fresh(setup))
    return ALT[setup]

for item in tests:
    label, q, exp = item[0], item[1], item[2]
    alt = item[3] if len(item) > 3 else ""
    label = label.replace("|", "/")
    unordered = q.startswith("~")
    q = q.lstrip("~")
    tcon, tsel = con, selects
    if alt:
        tcon, tsel, aerr, clean = alt_state(alt)
        if aerr:
            print("@@FAIL|%s|%s|lanzó %s (con otros datos)" % (label, "(oculto)", aerr.replace("\n", " "))); continue
        if isinstance(exp, str):
            exp = [list(r) for r in clean.execute(exp).fetchall()]
    try:
        if q.startswith("!"):
            cp = sqlite3.connect(":memory:", isolation_level=None)
            tcon.backup(cp); cp.execute("PRAGMA foreign_keys = ON")
            try:
                cp.executescript(q[1:]); got = [("ok",)]
            except sqlite3.Error:
                got = [("error",)]
        elif q.startswith("@"):
            n = -1 if q == "@ultima" else int(q[1:]) - 1
            got = tsel[n]
        else:
            got = tcon.execute(q).fetchall()
    except IndexError:
        print("@@FAIL|%s|%s|tu código no tiene ese SELECT (hay %d)" % (label, show(exp), len(tsel))); continue
    except Exception as e:
        print("@@FAIL|%s|%s|lanzó %s" % (label, show(exp), str(e).replace("\n", " "))); continue
    a, b = list(got), [tuple(r) for r in exp]
    if unordered: a, b = sorted(a, key=key), sorted(b, key=key)
    print("@@%s|%s|%s|%s" % ("PASS" if same(a, b) else "FAIL", label, show(exp), show(got)))
'''


def _py(d, mode):
    with open(os.path.join(d, "_aprende_sql.py"), "w", encoding="utf-8") as f:
        f.write(SCRIPT)
    return runner.run_process([sys.executable, "-I", "-X", "utf8", "_aprende_sql.py", mode], cwd=d, stdin="")


def info():
    return {"ok": True, "version": sqlite3.sqlite_version}


def build(d):
    r = _py(d, "check")
    try:
        errs = json.loads(r["stdout"].strip().splitlines()[-1])["errors"]
    except Exception:
        return {"ok": False, "errors": [], "raw": (r["stderr"] or "No pude revisar el SQL")[-600:], "timeout": r["timeout"]}
    for e in errs:
        e["hint"] = hint(e["msg"])
    return {"ok": not errs, "errors": errs, "raw": "", "timeout": r["timeout"]}


def run(d, stdin=""):
    return _py(d, "run")


def harness(d, tests):
    # h = (etiqueta, consulta, esperado[, setup_alterno]). `esperado` es una lista de filas o, con setup_alterno, puede ser un SELECT de
    # referencia que se evalúa sobre esa base limpia. Con setup_alterno el SQL del estudiante se vuelve a ejecutar sobre OTROS datos
    # (antitrampa: una respuesta con valores escritos a mano ya no coincide).
    items = [[h[0], h[1], h[2] if isinstance(h[2], str) else [list(x) for x in h[2]]] + list(h[3:4]) for h in tests["harness"]]
    with open(os.path.join(d, "_tests.json"), "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False)
    r = _py(d, "test")
    need = "\nLa misión pide: " + tests["requires"] if tests.get("requires") else ""
    results = []
    for l in r["stdout"].splitlines():
        if not l.startswith("@@"):
            continue
        if l.startswith("@@LOAD|"):
            err = l.split("|", 1)[1]
            results.append({"label": "Tu SQL se ejecuta sin errores", "ok": False,
                            "detail": err + ("\n" + (hint(err) or "")).rstrip() + need})
            continue
        status, label, exp, val = (l.split("|", 3) + ["", "", ""])[:4]
        ok = status == "@@PASS"
        detail = ""
        if not ok:
            detail = "Esperaba %s y obtuve %s" % (exp, val)
            if "no tiene ese SELECT" in val or "lanzó" in val or val in ("[]", '[["error"]]'):
                detail += need
        results.append({"label": label, "ok": ok, "detail": detail})
    if not results:
        results.append({"label": "Las pruebas no pudieron correr", "ok": False,
                        "detail": ("Tardó demasiado. " if r["timeout"] else "") + (r["stderr"] or "sin detalles")[-300:]})
    return results


runner.register("sql", {
    "file": "main.sql",
    "setup_file": "setup.sql",
    "available": lambda: True,
    "info": info,
    "build": build,
    "run": run,
    "harness": harness,
    "hint": hint,
    "missing": "No encontré el módulo sqlite3 de Python. Reinstala Python y reinicia el programa.",
})
