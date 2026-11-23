# -*- coding: utf-8 -*-
"""API de la nube de Aprende código (FastAPI). Contrato: docs/ARQUITECTURA_NUBE.md. Todo bajo /api."""
import asyncio
import functools
import hashlib
import json
import re
import sys
import time
import uuid

from fastapi import Body, Depends, FastAPI, Header, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, Response
from starlette.concurrency import run_in_threadpool
from starlette.exceptions import HTTPException as StarletteHTTPException
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError

from . import config, jobs, league, security, store
from .db import engine

import courses  # noqa: E402  (la raíz del repo se añade a sys.path en config)
from courses import base  # noqa: E402

MAX_BODY = 400_000
EMAIL_RE = re.compile(r"^[^@\s]{1,100}@[^@\s]{1,200}\.[^@\s]{2,}$")

app = FastAPI(title="Aprende código (nube)", docs_url=None, redoc_url=None, openapi_url=None)

if config.CORS_ORIGINS:
    app.add_middleware(CORSMiddleware, allow_origins=config.CORS_ORIGINS, allow_methods=["GET", "POST", "PUT", "OPTIONS"],
                       allow_headers=["Authorization", "Content-Type"], max_age=600)


@app.middleware("http")
async def limit_body(request: Request, call_next):
    if int(request.headers.get("content-length") or 0) > MAX_BODY:
        return JSONResponse({"error": "Mensaje demasiado grande"}, 413)
    resp = await call_next(request)
    resp.headers.setdefault("Cache-Control", "no-store")
    resp.headers["X-Content-Type-Options"] = "nosniff"
    return resp


@app.exception_handler(StarletteHTTPException)
async def _http_err(request, exc):
    body = exc.detail if isinstance(exc.detail, dict) else {"error": str(exc.detail)}
    return JSONResponse(body, exc.status_code, headers=getattr(exc, "headers", None))


@app.exception_handler(RequestValidationError)
async def _val_err(request, exc):
    return JSONResponse({"error": "Datos no válidos"}, 400)


@app.exception_handler(ValueError)
async def _value_err(request, exc):
    return JSONResponse({"error": str(exc)}, 400)


def err(code, msg, **extra):
    return HTTPException(code, dict({"error": msg}, **extra))


# ---------------------------------------------------------------- auth
def user_json(r):
    return {"id": str(r.id), "email": r.email, "name": r.name, "is_admin": r.is_admin}


def current_user(authorization: str = Header(default="")):
    if not authorization.startswith("Bearer "):
        raise err(401, "Falta iniciar sesión")
    p = security.read_token(authorization[7:].strip())
    if not p:
        raise err(401, "Sesión caducada o no válida")
    with engine().connect() as c:
        r = c.execute(text("SELECT id, email, name, pass_hash, is_admin FROM users WHERE id=:i"), {"i": p["sub"]}).first()
    if not r or security.pass_tag(r.pass_hash) != p.get("pv"):
        raise err(401, "Sesión caducada o no válida")
    return r


_fails = {}   # email -> [instantes de intentos fallidos]; protección básica contra fuerza bruta (por proceso)


def _login_blocked(email):
    now = time.time()
    lst = [t for t in _fails.get(email, []) if now - t < 300]
    _fails[email] = lst
    return len(lst) >= 10


def _clean_email(v):
    e = str(v or "").strip().lower()
    if not EMAIL_RE.match(e):
        raise err(400, "Correo no válido")
    return e


def _check_pw(pw):
    pw = str(pw or "")
    if len(pw) < 8:
        raise err(400, "La contraseña debe tener al menos 8 caracteres")
    if len(pw) > 200:
        raise err(400, "Contraseña demasiado larga")
    return pw


@app.post("/api/auth/register")
def register(data: dict = Body(default={})):
    if not config.REGISTRATION_OPEN:
        raise err(403, "El registro está cerrado")
    email, pw = _clean_email(data.get("email")), _check_pw(data.get("password"))
    name = str(data.get("name") or "").strip()[:100]
    h = security.hash_password(pw)
    try:
        with engine().begin() as c:
            r = c.execute(text("INSERT INTO users(email, name, pass_hash) VALUES (:e,:n,:h) RETURNING id, email, name, is_admin"),
                          {"e": email, "n": name, "h": h}).first()
    except IntegrityError:
        raise err(409, "Ese correo ya está registrado")
    return {"token": security.make_token(r.id, h), "user": user_json(r)}


@app.post("/api/auth/login")
def login(data: dict = Body(default={})):
    email = str(data.get("email") or "").strip().lower()
    if _login_blocked(email):
        raise err(429, "Demasiados intentos; espera unos minutos", retry_after=300)
    with engine().connect() as c:
        r = c.execute(text("SELECT id, email, name, pass_hash, is_admin FROM users WHERE email=:e"), {"e": email}).first()
    if not r or not security.verify_password(str(data.get("password") or ""), r.pass_hash):
        _fails.setdefault(email, []).append(time.time())
        raise err(401, "Correo o contraseña incorrectos")
    _fails.pop(email, None)
    return {"token": security.make_token(r.id, r.pass_hash), "user": user_json(r)}


@app.get("/api/auth/me")
def me(u=Depends(current_user)):
    return {"user": user_json(u)}


@app.post("/api/auth/refresh")
def refresh(u=Depends(current_user)):
    """Renueva el token (otros 30 días). La página puede llamarlo al abrir si le quedan pocos días."""
    return {"token": security.make_token(u.id, u.pass_hash), "user": user_json(u)}


@app.post("/api/auth/password")
def change_password(data: dict = Body(default={}), u=Depends(current_user)):
    if not security.verify_password(str(data.get("old") or data.get("current") or ""), u.pass_hash):
        raise err(401, "La contraseña actual no es correcta")
    h = security.hash_password(_check_pw(data.get("new")))
    with engine().begin() as c:
        c.execute(text("UPDATE users SET pass_hash=:h WHERE id=:i"), {"h": h, "i": u.id})
    return {"ok": True, "token": security.make_token(u.id, h)}   # los tokens anteriores dejan de valer


# ---------------------------------------------------------------- health / course
@app.get("/api/health")
def health():
    try:
        with engine().connect() as c:
            c.execute(text("SELECT 1"))
            tools = jobs.tools(c)
        db = "postgresql"
    except Exception:
        return JSONResponse({"error": "Base de datos no disponible", "mode": "cloud", "db": "error"}, 503)
    return {"version": config.VERSION, "mode": "cloud", "tools": tools, "db": db,
            "python": sys.version.split()[0], "languages": courses.LANGUAGES}


def lang_mod(lang):
    mod = courses.get(str(lang or ""))
    if not mod:
        raise err(400, "Lenguaje no disponible: %s" % lang)
    return mod


@functools.lru_cache(maxsize=32)
def _course_blob(lang):
    body = json.dumps(lang_mod(lang).client_course(), ensure_ascii=False).encode()
    return body, '"%s"' % hashlib.md5(body).hexdigest()


@app.get("/api/course")
def course(request: Request, lang: str = "java"):
    lang_mod(lang)
    body, etag = _course_blob(lang)
    hdr = {"Cache-Control": "public, max-age=300", "ETag": etag}
    if request.headers.get("if-none-match") == etag:
        return Response(status_code=304, headers=hdr)
    return Response(body, media_type="application/json; charset=utf-8", headers=hdr)


# ---------------------------------------------------------------- estado
@functools.lru_cache(maxsize=32)
def _lessons(lang):
    from courses import base as _base   # lecciones + desafíos de la semana
    return frozenset(_base.all_ids(lang_mod(lang)))


def _ctx(data):
    lang = str((data or {}).get("lang") or "java")
    lang_mod(lang)
    return lang


def _lesson(lang, data):
    lesson = str(data.get("lesson", ""))
    if lesson not in _lessons(lang):
        raise err(400, "Lección desconocida")
    return lesson


@app.get("/api/state")
def state(lang: str = "java", u=Depends(current_user)):
    lang_mod(lang)
    with engine().connect() as c:
        return store.get_state(c, u.id, lang)


@app.post("/api/answer")
def answer(data: dict = Body(default={}), u=Depends(current_user)):
    lang = _ctx(data)
    lesson = _lesson(lang, data)
    with engine().begin() as c:
        store.set_answer(c, u.id, lang, lesson, int(data["q"]), int(data["choice"]))
    return {"ok": True}


@app.post("/api/done")
def done(data: dict = Body(default={}), u=Depends(current_user)):
    lang = _ctx(data)
    lesson = _lesson(lang, data)
    with engine().begin() as c:
        store.set_done(c, u.id, lang, lesson, bool(data.get("value")))
    return {"ok": True}


@app.post("/api/draft")
def draft(data: dict = Body(default={}), u=Depends(current_user)):
    lang = _ctx(data)
    lesson = _lesson(lang, data)
    with engine().begin() as c:
        store.set_draft(c, u.id, lang, lesson, str(data.get("code", ""))[:config.MAX_CODE])
    return {"ok": True}


@app.post("/api/reset")
def reset(data: dict = Body(default={}), u=Depends(current_user)):
    lang = _ctx(data)
    if data.get("confirm") != "REINICIAR":
        raise err(400, "Falta la confirmación")
    with engine().begin() as c:
        store.reset(c, u.id, lang)
    return {"ok": True}


@app.get("/api/prefs")
def get_prefs(u=Depends(current_user)):
    with engine().connect() as c:
        return store.get_prefs(c, u.id)


@app.post("/api/prefs")
def post_prefs(data: dict = Body(default={}), u=Depends(current_user)):
    if len(json.dumps(data)) > 20_000:
        raise err(413, "Preferencias demasiado grandes")
    with engine().begin() as c:
        store.set_prefs(c, u.id, data)
        return store.get_prefs(c, u.id)


@app.post("/api/sync")
def sync(data: dict = Body(default={}), u=Depends(current_user)):
    """Aplica los eventos en orden (por `at`), idempotente por `id`; gana el `at` más reciente por dato."""
    events = data.get("events")
    if not isinstance(events, list) or len(events) > 500:
        raise err(400, "events debe ser una lista de hasta 500 eventos")
    applied = skipped = 0
    touched, prefs_touched = set(), False
    with engine().begin() as c:
        for ev in events:
            try:
                eid, at, typ = str(uuid.UUID(str(ev["id"]))), int(ev["at"]), ev["type"]
            except (KeyError, ValueError, TypeError):
                skipped += 1
                continue
            if c.execute(text("INSERT INTO sync_events(id, user_id, at) VALUES (:i,:u,:a) ON CONFLICT DO NOTHING RETURNING id"),
                         {"i": eid, "u": u.id, "a": at}).first() is None:
                skipped += 1
                continue
            try:
                if typ == "prefs":
                    d = ev.get("data")
                    if not isinstance(d, dict) or len(json.dumps(d)) > 20_000:
                        raise ValueError
                    prefs_touched |= store.set_prefs(c, u.id, d, at)
                else:
                    lang = _ctx(ev)
                    lesson = _lesson(lang, ev)
                    if typ == "answer":
                        store.set_answer(c, u.id, lang, lesson, int(ev["q"]), int(ev["choice"]), at, newest_wins=True)
                    elif typ == "done":
                        store.set_done(c, u.id, lang, lesson, bool(ev.get("value", True)), at)
                    elif typ == "draft":
                        store.set_draft(c, u.id, lang, lesson, str(ev.get("code", ""))[:config.MAX_CODE], at)
                    else:
                        raise ValueError
                    touched.add(lang)
                applied += 1
            except (ValueError, KeyError, TypeError, HTTPException):
                skipped += 1
        states = {l: store.get_state(c, u.id, l) for l in sorted(touched)}
        out = {"ok": True, "applied": applied, "skipped": skipped, "states": states}
        if prefs_touched or any(e.get("type") == "prefs" for e in events if isinstance(e, dict)):
            out["prefs"] = store.get_prefs(c, u.id)
    return out


# ---------------------------------------------------------------- liga semanal
@app.put("/api/league/alias")
def league_alias(data: dict = Body(default={}), u=Depends(current_user)):
    alias, hidden = data.get("alias"), data.get("hidden")
    if alias is None and hidden is None:
        raise err(400, "Falta alias u hidden")
    try:
        with engine().begin() as c:
            m = league.set_alias(c, u.id, alias, hidden)
    except KeyError:
        raise err(409, "Ese alias ya está en uso")
    return {"ok": True, "alias": m.alias, "hidden": m.hidden}


@app.get("/api/league")
def league_get(lang: str = "", u=Depends(current_user)):
    if lang:
        lang_mod(lang)   # la liga suma todos los lenguajes; `lang` solo se valida
    with engine().begin() as c:
        return league.view(c, u.id)


# ---------------------------------------------------------------- run / grade (cola de jobs, long-poll)
def _enqueue(uid, kind, lang, lesson, payload):
    with engine().begin() as c:
        if jobs.count_recent(c, uid) >= config.JOBS_PER_MIN:
            raise err(429, "Demasiadas ejecuciones; espera un momento", retry_after=30)
        if jobs.queue_len(c) >= config.QUEUE_MAX:
            raise err(503, "El servidor está ocupado, reintenta en unos segundos", retry_after=10)
        return jobs.enqueue(c, uid, kind, lang, lesson, payload)


def _fetch(job_id):
    with engine().connect() as c:
        return jobs.fetch(c, job_id)


def _cancel(job_id):
    with engine().begin() as c:
        jobs.cancel_if_queued(c, job_id)


async def _wait(job_id):
    deadline = time.monotonic() + config.JOB_WAIT_SECONDS
    delay = 0.1
    while True:
        row = await run_in_threadpool(_fetch, job_id)
        if row is not None and row.status in ("done", "error"):
            if row.status == "error":
                msg = (row.result or {}).get("error", "error")
                raise err(504 if msg == "timeout" else 502, "No se pudo ejecutar: %s" % msg)
            return row.result
        if time.monotonic() > deadline:
            await run_in_threadpool(_cancel, job_id)
            raise err(504, "El servidor tardó demasiado, reintenta")
        await asyncio.sleep(delay)
        delay = min(delay * 1.4, 0.8)


@app.post("/api/run")
async def run(data: dict = Body(default={}), u=Depends(current_user)):
    lang = _ctx(data)
    lesson = str(data.get("lesson", "") or "")
    setup = base.setup(lang_mod(lang), lesson) if lesson else ""
    payload = {"code": str(data.get("code", ""))[:config.MAX_CODE], "stdin": str(data.get("stdin", ""))[:config.MAX_STDIN],
               "setup": setup}
    job = await run_in_threadpool(_enqueue, u.id, "run", lang, lesson, payload)
    return await _wait(job)


def _record(uid, lang, lesson, code, report):
    with engine().begin() as c:
        first, attempts = store.add_submission(c, uid, lang, lesson, code, report)
    return first, attempts


@app.post("/api/grade")
async def grade(data: dict = Body(default={}), u=Depends(current_user)):
    lang = _ctx(data)
    lesson = _lesson(lang, data)
    code = str(data.get("code", ""))[:config.MAX_CODE]
    job = await run_in_threadpool(_enqueue, u.id, "grade", lang, lesson, {"code": code})
    report = dict(await _wait(job))
    if report.get("no_tool"):
        return report
    if "score" not in report or "pass" not in report:
        raise err(502, "Respuesta del runner no válida")
    report["first_pass"], report["attempts"] = await run_in_threadpool(_record, u.id, lang, lesson, code, report)
    return report
