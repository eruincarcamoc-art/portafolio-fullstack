# -*- coding: utf-8 -*-
"""Cola `jobs`. Contrato con el runner (cloud/runner/):
  run   -> payload {code, stdin, setup}   (setup = código oculto de la lección, ya resuelto por la API; "" si no hay)
  grade -> payload {code}                 (el runner obtiene el spec con courses.get(lang).spec(lesson))
  result: run = JSON de runner.run_program; grade = JSON de runner.grade (sin first_pass/attempts: los añade la API).
  Una excepción del runner = status 'error' y result {"error": "mensaje"}.
Información de herramientas: el runner hace upsert en runner_info(key='tools', data=runner.tools_info()) al arrancar
y cada ~5 min; /api/health la publica tal cual."""
import json

from sqlalchemy import text


def count_recent(c, uid):
    return c.execute(text("SELECT count(*) FROM jobs WHERE user_id=:u AND created_at > now() - interval '1 minute'"),
                     {"u": uid}).scalar()


def queue_len(c):
    return c.execute(text("SELECT count(*) FROM jobs WHERE status IN ('queued','running')")).scalar()


def enqueue(c, uid, kind, lang, lesson, payload):
    return c.execute(text("""INSERT INTO jobs(user_id, kind, lang, lesson, payload, status)
                             VALUES (:u,:k,:l,:le,CAST(:p AS jsonb),'queued') RETURNING id"""),
                     {"u": uid, "k": kind, "l": lang, "le": lesson or None, "p": json.dumps(payload)}).scalar()


def fetch(c, job_id):
    return c.execute(text("SELECT status, result FROM jobs WHERE id=:i"), {"i": job_id}).first()


def cancel_if_queued(c, job_id):
    c.execute(text("""UPDATE jobs SET status='error', result=CAST(:r AS jsonb), finished_at=now()
                      WHERE id=:i AND status='queued'"""), {"i": job_id, "r": json.dumps({"error": "timeout"})})


def tools(c):
    r = c.execute(text("SELECT data FROM runner_info WHERE key='tools'")).first()
    return r.data if r else {}
