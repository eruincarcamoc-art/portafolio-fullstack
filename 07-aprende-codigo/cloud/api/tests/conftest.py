import json
import os
import threading
import time

os.environ["DATABASE_URL"] = os.environ.get("TEST_DATABASE_URL", "postgresql+psycopg://postgres:test@localhost:55432/aprende")
os.environ["SECRET_KEY"] = "test-secret-key"
os.environ["CORS_ORIGINS"] = "https://pwa.example.com"
os.environ["JOB_WAIT_SECONDS"] = "5"

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy import text

from app import db

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


@pytest.fixture(scope="session", autouse=True)
def schema():
    with db.engine().begin() as c:
        c.execute(text("DROP SCHEMA public CASCADE"))
        c.execute(text("CREATE SCHEMA public"))
    cfg = Config(os.path.join(ROOT, "alembic.ini"))
    cfg.set_main_option("script_location", os.path.join(ROOT, "alembic"))
    command.upgrade(cfg, "head")
    yield


@pytest.fixture(autouse=True)
def clean(schema):
    from app import main
    main._fails.clear()
    with db.engine().begin() as c:
        c.execute(text("TRUNCATE users, jobs, runner_info, league_rollovers CASCADE"))
    yield


@pytest.fixture()
def client():
    from app.main import app
    return TestClient(app)


@pytest.fixture()
def user(client):
    r = client.post("/api/auth/register", json={"email": "ana@example.com", "password": "secreto123", "name": "Ana"})
    assert r.status_code == 200, r.text
    return {"Authorization": "Bearer " + r.json()["token"]}


class FakeWorker:
    """Simula al runner: toma jobs en cola y los marca como hechos con el resultado que devuelva `fn(job)`."""

    def __init__(self, fn):
        self.fn, self.stop, self.seen = fn, False, []
        self.t = threading.Thread(target=self.loop, daemon=True)

    def loop(self):
        while not self.stop:
            with db.engine().begin() as c:
                j = c.execute(text("""SELECT id, kind, lang, lesson, payload FROM jobs WHERE status='queued'
                                      ORDER BY id FOR UPDATE SKIP LOCKED LIMIT 1""")).first()
                if j:
                    self.seen.append(j)
                    st, res = self.fn(j)
                    c.execute(text("UPDATE jobs SET status=:s, result=CAST(:r AS jsonb), started_at=now(), finished_at=now() WHERE id=:i"),
                              {"s": st, "r": json.dumps(res), "i": j.id})
                    continue
            time.sleep(0.05)

    def __enter__(self):
        self.t.start()
        return self

    def __exit__(self, *a):
        self.stop = True
        self.t.join()
