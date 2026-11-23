import uuid

import courses
from courses import base
from sqlalchemy import text

from app import db, jobs, security
from conftest import FakeWorker


def test_health_and_cors(client):
    r = client.get("/api/health")
    j = r.json()
    assert r.status_code == 200 and j["mode"] == "cloud" and j["db"] == "postgresql" and j["languages"] and "version" in j
    r = client.options("/api/state", headers={"Origin": "https://pwa.example.com", "Access-Control-Request-Method": "GET",
                                               "Access-Control-Request-Headers": "authorization"})
    assert r.headers["access-control-allow-origin"] == "https://pwa.example.com"
    r = client.options("/api/state", headers={"Origin": "https://evil.com", "Access-Control-Request-Method": "GET"})
    assert "access-control-allow-origin" not in r.headers


def test_health_tools_from_runner(client):
    with db.engine().begin() as c:
        c.execute(text("""INSERT INTO runner_info(key, data) VALUES ('tools', '{"java": {"ok": true, "version": "21"}}')"""))
    assert client.get("/api/health").json()["tools"]["java"]["version"] == "21"


def test_auth_flow(client):
    r = client.post("/api/auth/register", json={"email": "Bob@Example.com", "password": "secreto123", "name": "Bob"})
    assert r.status_code == 200 and r.json()["user"]["email"] == "bob@example.com"
    assert client.post("/api/auth/register", json={"email": "bob@example.com", "password": "otra-clave-1"}).status_code == 409
    assert client.post("/api/auth/register", json={"email": "x", "password": "secreto123"}).status_code == 400
    assert client.post("/api/auth/register", json={"email": "c@d.com", "password": "corta"}).status_code == 400
    assert client.post("/api/auth/login", json={"email": "bob@example.com", "password": "mala"}).status_code == 401
    r = client.post("/api/auth/login", json={"email": "bob@example.com", "password": "secreto123"})
    h = {"Authorization": "Bearer " + r.json()["token"]}
    assert client.get("/api/auth/me", headers=h).json()["user"]["name"] == "Bob"
    assert client.get("/api/auth/me").status_code == 401
    assert client.get("/api/auth/me", headers={"Authorization": "Bearer abc.def"}).status_code == 401
    tok = r.json()["token"]
    assert client.get("/api/auth/me", headers={"Authorization": "Bearer " + tok[:-2] + "xx"}).status_code == 401
    assert client.post("/api/auth/refresh", headers=h).json()["token"]
    assert client.post("/api/auth/password", headers=h, json={"old": "no", "new": "nueva-clave-1"}).status_code == 401
    r = client.post("/api/auth/password", headers=h, json={"old": "secreto123", "new": "nueva-clave-1"})
    assert r.status_code == 200
    assert client.get("/api/auth/me", headers=h).status_code == 401   # el token viejo ya no vale
    assert client.get("/api/auth/me", headers={"Authorization": "Bearer " + r.json()["token"]}).status_code == 200
    assert client.post("/api/auth/login", json={"email": "bob@example.com", "password": "nueva-clave-1"}).status_code == 200


def test_token_expiry():
    assert security.read_token(security.make_token("u1", "hash", days=-1)) is None
    assert security.read_token(security.make_token("u1", "hash"))["sub"] == "u1"


def test_login_bruteforce_limit(client, user):
    for _ in range(10):
        client.post("/api/auth/login", json={"email": "ana@example.com", "password": "mala-mala"})
    assert client.post("/api/auth/login", json={"email": "ana@example.com", "password": "secreto123"}).status_code == 429


def test_course_public_and_cached(client):
    r = client.get("/api/course?lang=python")
    assert r.status_code == 200 and r.json()["lessons"] and "max-age" in r.headers["cache-control"]
    assert client.get("/api/course?lang=python", headers={"If-None-Match": r.headers["etag"]}).status_code == 304
    assert client.get("/api/course?lang=nope").status_code == 400


def test_state_requires_auth(client):
    assert client.get("/api/state?lang=python").status_code == 401
    assert client.post("/api/answer", json={}).status_code == 401


def _lesson(client, lang="python"):
    return client.get("/api/course?lang=" + lang).json()["lessons"][0]["id"]


def test_state_answer_done_draft_reset(client, user):
    L = _lesson(client)
    assert client.post("/api/answer", headers=user, json={"lang": "python", "lesson": L, "q": 0, "choice": 2}).json() == {"ok": True}
    client.post("/api/answer", headers=user, json={"lang": "python", "lesson": L, "q": 0, "choice": 1})  # la primera cuenta
    client.post("/api/done", headers=user, json={"lang": "python", "lesson": L, "value": True})
    client.post("/api/draft", headers=user, json={"lang": "python", "lesson": L, "code": "print(1)"})
    st = client.get("/api/state?lang=python", headers=user).json()
    assert st["answers"][L] == {"0": 2} and st["done"][L] is True and st["drafts"][L] == "print(1)" and len(st["days"]) == 1
    assert set(st) == {"done", "passed", "attempts", "best", "answers", "drafts", "results", "days"}
    assert client.post("/api/answer", headers=user, json={"lang": "python", "lesson": "zzz", "q": 0, "choice": 0}).status_code == 400
    assert client.post("/api/reset", headers=user, json={"lang": "python"}).status_code == 400
    assert client.post("/api/reset", headers=user, json={"lang": "python", "confirm": "REINICIAR"}).status_code == 200
    st = client.get("/api/state?lang=python", headers=user).json()
    assert not st["done"] and not st["answers"] and not st["drafts"]


def test_users_isolated(client, user):
    L = _lesson(client)
    client.post("/api/done", headers=user, json={"lang": "python", "lesson": L, "value": True})
    r = client.post("/api/auth/register", json={"email": "otro@example.com", "password": "secreto123"})
    h2 = {"Authorization": "Bearer " + r.json()["token"]}
    assert client.get("/api/state?lang=python", headers=h2).json()["done"] == {}


def test_prefs(client, user):
    assert client.get("/api/prefs", headers=user).json() == {}
    client.post("/api/prefs", headers=user, json={"lives": 3, "gems": 10, "theme": "dark"})
    client.post("/api/prefs", headers=user, json={"lives": 2, "gems": 12})
    assert client.get("/api/prefs", headers=user).json() == {"lives": 2, "gems": 12}


def test_sync_idempotent_and_newest_wins(client, user):
    L = _lesson(client)
    e1, e2, e3 = (str(uuid.uuid4()) for _ in range(3))
    ev = [
        {"id": e1, "at": 2000, "type": "answer", "lang": "python", "lesson": L, "q": 0, "choice": 1},
        {"id": e2, "at": 1000, "type": "answer", "lang": "python", "lesson": L, "q": 0, "choice": 3},  # más viejo: pierde
        {"id": e3, "at": 1500, "type": "draft", "lang": "python", "lesson": L, "code": "x=1"},
        {"id": str(uuid.uuid4()), "at": 1600, "type": "done", "lang": "python", "lesson": L, "value": True},
        {"id": str(uuid.uuid4()), "at": 1700, "type": "prefs", "data": {"gems": 5}},
        {"id": str(uuid.uuid4()), "at": 1, "type": "bogus", "lang": "python", "lesson": L},
        {"id": "no-uuid", "at": 1, "type": "done"},
    ]
    r = client.post("/api/sync", headers=user, json={"events": ev}).json()
    assert r["applied"] == 5 and r["skipped"] == 2
    st = r["states"]["python"]
    assert st["answers"][L]["0"] == 1 and st["drafts"][L] == "x=1" and st["done"][L] and r["prefs"] == {"gems": 5}
    again = client.post("/api/sync", headers=user, json={"events": ev[:3]}).json()
    assert again["applied"] == 0 and again["skipped"] == 3
    client.post("/api/sync", headers=user, json={"events": [{"id": str(uuid.uuid4()), "at": 10, "type": "prefs", "data": {"gems": 99}}]})
    assert client.get("/api/prefs", headers=user).json() == {"gems": 5}   # un prefs más viejo no pisa


def test_run_with_worker(client, user):
    res = {"compiled": True, "stdout": "hola\n", "stderr": "", "exit": 0, "timeout": False, "ms": 5, "errors": [], "hint": ""}
    with FakeWorker(lambda j: ("done", dict(res, echo=j.payload))) as w:
        r = client.post("/api/run", headers=user, json={"lang": "python", "code": "print('hola')", "stdin": "x"})
    assert r.status_code == 200 and r.json()["stdout"] == "hola\n"
    assert r.json()["echo"] == {"code": "print('hola')", "stdin": "x", "setup": ""} and w.seen[0].kind == "run"


def test_run_sql_setup_resolved(client, user):
    mod = courses.get("sql")
    lid = next(l["id"] for l in mod.LESSONS if l.get("setup"))
    with FakeWorker(lambda j: ("done", {"p": j.payload})):
        r = client.post("/api/run", headers=user, json={"lang": "sql", "lesson": lid, "code": "select 1"})
    assert r.json()["p"]["setup"] == base.setup(mod, lid) != ""


def test_grade_records_progress(client, user):
    L = _lesson(client)
    rep = {"compiled": True, "errors": [], "tests": [], "checks": [], "score": 100, "pass": True}
    with FakeWorker(lambda j: ("done", rep)):
        r = client.post("/api/grade", headers=user, json={"lang": "python", "lesson": L, "code": "print(1)"}).json()
        assert r["first_pass"] is True and r["attempts"] == 1 and r["score"] == 100
        r = client.post("/api/grade", headers=user, json={"lang": "python", "lesson": L, "code": "print(2)"}).json()
        assert r["first_pass"] is False and r["attempts"] == 2
    st = client.get("/api/state?lang=python", headers=user).json()
    assert st["passed"][L] and st["attempts"][L] == 2 and st["best"][L] == 100 and st["results"][L]["pass"] is True


def test_grade_keeps_last_20_and_no_tool(client, user):
    L = _lesson(client)
    rep = {"compiled": True, "errors": [], "tests": [], "checks": [], "score": 50, "pass": False}
    with FakeWorker(lambda j: ("done", rep)):
        for i in range(22):
            client.post("/api/grade", headers=user, json={"lang": "python", "lesson": L, "code": str(i)})
    with db.engine().connect() as c:
        assert c.execute(text("SELECT count(*) FROM submissions")).scalar() == 20
    with FakeWorker(lambda j: ("done", {"no_tool": True, "message": "falta", "score": 0, "pass": False})):
        r = client.post("/api/grade", headers=user, json={"lang": "python", "lesson": L, "code": "x"}).json()
    assert r["no_tool"] and "attempts" not in r


def test_job_error_and_timeout(client, user):
    with FakeWorker(lambda j: ("error", {"error": "boom"})):
        r = client.post("/api/run", headers=user, json={"lang": "python", "code": "x"})
    assert r.status_code == 502
    r = client.post("/api/run", headers=user, json={"lang": "python", "code": "x"})   # sin worker: espera 5 s y cancela
    assert r.status_code == 504
    with db.engine().connect() as c:
        assert c.execute(text("SELECT status FROM jobs ORDER BY id DESC LIMIT 1")).scalar() == "error"


def test_rate_limit_and_queue_full(client, user, monkeypatch):
    from app import config
    with db.engine().begin() as c:
        uid = c.execute(text("SELECT id FROM users")).scalar()
        for _ in range(30):
            jobs.enqueue(c, uid, "run", "python", None, {})
    assert client.post("/api/run", headers=user, json={"lang": "python", "code": "x"}).status_code == 429
    monkeypatch.setattr(config, "JOBS_PER_MIN", 1000)
    monkeypatch.setattr(config, "QUEUE_MAX", 30)
    r = client.post("/api/run", headers=user, json={"lang": "python", "code": "x"})
    assert r.status_code == 503 and r.json()["retry_after"] > 0


def test_cascade_and_admin_cli(client, capsys):
    from app import admin
    admin.main(["create", "adm@example.com", "--password", "clave-larga-1", "--admin", "--name", "Adm"])
    r = client.post("/api/auth/login", json={"email": "adm@example.com", "password": "clave-larga-1"})
    assert r.json()["user"]["is_admin"] is True
    h = {"Authorization": "Bearer " + r.json()["token"]}
    L = _lesson(client)
    client.post("/api/done", headers=h, json={"lang": "python", "lesson": L, "value": True})
    admin.main(["list"])
    assert "adm@example.com" in capsys.readouterr().out
    admin.main(["progress", "adm@example.com"])
    assert "python" in capsys.readouterr().out
    admin.main(["reset", "adm@example.com", "--password", "otra-clave-2"])
    assert client.get("/api/auth/me", headers=h).status_code == 401
    assert client.post("/api/auth/login", json={"email": "adm@example.com", "password": "otra-clave-2"}).status_code == 200
    admin.main(["delete", "adm@example.com"])
    with db.engine().connect() as c:
        assert c.execute(text("SELECT count(*) FROM progress")).scalar() == 0
        assert c.execute(text("SELECT count(*) FROM activity")).scalar() == 0
