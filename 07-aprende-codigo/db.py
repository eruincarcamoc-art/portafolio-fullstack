# -*- coding: utf-8 -*-
"""Base de datos local (SQLite). Un solo archivo: data/aprende.db. Haz copia de ese archivo para respaldar tu progreso."""
import datetime
import json
import os
import sqlite3
import time

BASE = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.environ.get("APRENDE_DB") or os.path.join(BASE, "data", "aprende.db")

SCHEMA = """
CREATE TABLE IF NOT EXISTS progress (
  lang TEXT NOT NULL, lesson TEXT NOT NULL,
  done INTEGER NOT NULL DEFAULT 0,
  passed INTEGER NOT NULL DEFAULT 0,
  best_score INTEGER NOT NULL DEFAULT 0,
  attempts INTEGER NOT NULL DEFAULT 0,
  updated_at TEXT,
  PRIMARY KEY (lang, lesson)
);
CREATE TABLE IF NOT EXISTS answers (
  lang TEXT NOT NULL, lesson TEXT NOT NULL, q INTEGER NOT NULL, choice INTEGER NOT NULL,
  answered_at TEXT,
  PRIMARY KEY (lang, lesson, q)
);
CREATE TABLE IF NOT EXISTS drafts (
  lang TEXT NOT NULL, lesson TEXT NOT NULL, code TEXT NOT NULL, updated_at TEXT,
  PRIMARY KEY (lang, lesson)
);
CREATE TABLE IF NOT EXISTS submissions (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  lang TEXT NOT NULL, lesson TEXT NOT NULL, code TEXT NOT NULL,
  score INTEGER NOT NULL, passed INTEGER NOT NULL, report TEXT NOT NULL, created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_sub ON submissions (lang, lesson, id);
CREATE TABLE IF NOT EXISTS activity (day TEXT PRIMARY KEY);
"""


def now():
    return datetime.datetime.now().isoformat(timespec="seconds")


def connect():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    c = sqlite3.connect(DB_PATH, timeout=10)
    c.row_factory = sqlite3.Row
    return c


# Migraciones ordenadas: (version, sql). La 1 es el esquema original (idempotente).
MIGRATIONS = [
    (1, SCHEMA),
    (2, "CREATE TABLE IF NOT EXISTS prefs (id INTEGER PRIMARY KEY CHECK(id=1), data TEXT, at INTEGER);"),
]
KEEP_SUBMISSIONS = 20
KEEP_BACKUPS = 7


def migrate(c):
    cur = c.execute("PRAGMA user_version").fetchone()[0]
    for ver, sql in MIGRATIONS:
        if ver <= cur:
            continue
        c.executescript("BEGIN;\n" + sql + "\nPRAGMA user_version=%d;\nCOMMIT;" % ver)


def backup():
    """Copia diaria (máx. una por día) con sqlite3.backup; conserva las más recientes."""
    if not os.path.isfile(DB_PATH):
        return
    folder = os.path.join(os.path.dirname(DB_PATH), "copias")
    os.makedirs(folder, exist_ok=True)
    today = datetime.date.today().strftime("%Y%m%d")
    if any(f.startswith("aprende-" + today) for f in os.listdir(folder)):
        return
    dest = os.path.join(folder, "aprende-%s.db" % datetime.datetime.now().strftime("%Y%m%d-%H%M%S"))
    src = sqlite3.connect(DB_PATH, timeout=10)
    dst = sqlite3.connect(dest)
    try:
        src.backup(dst)
    finally:
        dst.close()
        src.close()
    olds = sorted(f for f in os.listdir(folder) if f.startswith("aprende-") and f.endswith(".db"))
    for f in olds[:-KEEP_BACKUPS]:
        try:
            os.remove(os.path.join(folder, f))
        except OSError:
            pass


def init():
    existed = os.path.isfile(DB_PATH)
    with connect() as c:
        c.execute("PRAGMA journal_mode=WAL")
        c.isolation_level = None
        migrate(c)
    if existed:
        try:
            backup()
        except Exception:
            pass


def get_prefs():
    with connect() as c:
        r = c.execute("SELECT data FROM prefs WHERE id=1").fetchone()
        return json.loads(r["data"]) if r and r["data"] else {}


def set_prefs(data):
    with connect() as c:
        c.execute("""INSERT INTO prefs(id, data, at) VALUES (1,?,?)
                     ON CONFLICT(id) DO UPDATE SET data=excluded.data, at=excluded.at""",
                  (json.dumps(data, ensure_ascii=False), int(time.time())))


def touch_day(c):
    c.execute("INSERT OR IGNORE INTO activity(day) VALUES (?)", (datetime.date.today().isoformat(),))


def get_state(lang):
    with connect() as c:
        st = {"done": {}, "passed": {}, "attempts": {}, "best": {}, "answers": {}, "drafts": {}, "results": {}, "days": []}
        for r in c.execute("SELECT * FROM progress WHERE lang=?", (lang,)):
            if r["done"]: st["done"][r["lesson"]] = True
            if r["passed"]: st["passed"][r["lesson"]] = True
            st["attempts"][r["lesson"]] = r["attempts"]
            st["best"][r["lesson"]] = r["best_score"]
        for r in c.execute("SELECT lesson, q, choice FROM answers WHERE lang=?", (lang,)):
            st["answers"].setdefault(r["lesson"], {})[str(r["q"])] = r["choice"]
        for r in c.execute("SELECT lesson, code FROM drafts WHERE lang=?", (lang,)):
            st["drafts"][r["lesson"]] = r["code"]
        for r in c.execute("""SELECT s.lesson, s.report FROM submissions s
                              JOIN (SELECT lesson, MAX(id) mid FROM submissions WHERE lang=? GROUP BY lesson) m ON s.id = m.mid""", (lang,)):
            st["results"][r["lesson"]] = json.loads(r["report"])
        st["days"] = [r["day"] for r in c.execute("SELECT day FROM activity ORDER BY day")]
        return st


def set_answer(lang, lesson, q, choice):
    with connect() as c:
        c.execute("INSERT OR IGNORE INTO answers(lang, lesson, q, choice, answered_at) VALUES (?,?,?,?,?)", (lang, lesson, q, choice, now()))
        touch_day(c)


def set_done(lang, lesson, value):
    with connect() as c:
        c.execute("""INSERT INTO progress(lang, lesson, done, updated_at) VALUES (?,?,?,?)
                     ON CONFLICT(lang, lesson) DO UPDATE SET done=excluded.done, updated_at=excluded.updated_at""",
                  (lang, lesson, 1 if value else 0, now()))
        if value:
            touch_day(c)


def set_draft(lang, lesson, code):
    with connect() as c:
        c.execute("""INSERT INTO drafts(lang, lesson, code, updated_at) VALUES (?,?,?,?)
                     ON CONFLICT(lang, lesson) DO UPDATE SET code=excluded.code, updated_at=excluded.updated_at""",
                  (lang, lesson, code, now()))


def add_submission(lang, lesson, code, report):
    """Guarda el intento y actualiza el progreso. Devuelve (primera_vez_aprobado, intentos)."""
    with connect() as c:
        c.execute("INSERT INTO submissions(lang, lesson, code, score, passed, report, created_at) VALUES (?,?,?,?,?,?,?)",
                  (lang, lesson, code, report["score"], 1 if report["pass"] else 0, json.dumps(report, ensure_ascii=False), now()))
        row = c.execute("SELECT passed FROM progress WHERE lang=? AND lesson=?", (lang, lesson)).fetchone()
        first = bool(report["pass"]) and not (row and row["passed"])
        c.execute("""INSERT INTO progress(lang, lesson, passed, best_score, attempts, updated_at) VALUES (?,?,?,?,1,?)
                     ON CONFLICT(lang, lesson) DO UPDATE SET
                        passed = MAX(passed, excluded.passed),
                        best_score = MAX(best_score, excluded.best_score),
                        attempts = attempts + 1,
                        updated_at = excluded.updated_at""",
                  (lang, lesson, 1 if report["pass"] else 0, report["score"], now()))
        c.execute("""DELETE FROM submissions WHERE lang=? AND lesson=? AND id NOT IN
                     (SELECT id FROM submissions WHERE lang=? AND lesson=? ORDER BY id DESC LIMIT ?)""",
                  (lang, lesson, lang, lesson, KEEP_SUBMISSIONS))
        touch_day(c)
        n = c.execute("SELECT attempts FROM progress WHERE lang=? AND lesson=?", (lang, lesson)).fetchone()["attempts"]
        return first, n


def reset(lang):
    with connect() as c:
        for t in ("progress", "answers", "drafts", "submissions"):
            c.execute(f"DELETE FROM {t} WHERE lang=?", (lang,))
        c.execute("DELETE FROM activity")
