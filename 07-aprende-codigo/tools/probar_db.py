# -*- coding: utf-8 -*-
"""Prueba migraciones, prefs, copias y límite de historial sobre una BD temporal."""
import os, sys, sqlite3, tempfile, glob
tmp = tempfile.mkdtemp()
os.environ["APRENDE_DB"] = os.path.join(tmp, "data", "aprende.db")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import db
os.makedirs(os.path.dirname(db.DB_PATH))
c = sqlite3.connect(db.DB_PATH)
c.executescript(db.SCHEMA)
c.execute("INSERT INTO progress(lang,lesson,done,passed,best_score,attempts) VALUES ('js','l1',1,1,90,2)")
c.execute("INSERT INTO drafts VALUES ('js','l1','x=1','t')")
c.commit(); c.close()
db.init()
c = sqlite3.connect(db.DB_PATH)
assert c.execute("PRAGMA user_version").fetchone()[0] == 2
assert c.execute("SELECT best_score FROM progress").fetchone()[0] == 90
assert c.execute("SELECT code FROM drafts").fetchone()[0] == "x=1"
c.close()
db.init()  # idempotente
assert db.get_prefs() == {}
db.set_prefs({"a": 1}); db.set_prefs({"b": [2]})
assert db.get_prefs() == {"b": [2]}
cop = glob.glob(os.path.join(tmp, "data", "copias", "aprende-*.db"))
assert len(cop) == 1, cop
b = sqlite3.connect(cop[0]); assert b.execute("SELECT COUNT(*) FROM progress").fetchone()[0] == 1; b.close()
for i in range(30):
    db.add_submission("js", "l1", "c%d" % i, {"score": i, "pass": i > 25})
c = sqlite3.connect(db.DB_PATH)
assert c.execute("SELECT COUNT(*) FROM submissions").fetchone()[0] == 20
assert c.execute("SELECT MIN(code) FROM submissions WHERE code='c9'").fetchone()[0] is None
c.close()
print("OK probar_db")
