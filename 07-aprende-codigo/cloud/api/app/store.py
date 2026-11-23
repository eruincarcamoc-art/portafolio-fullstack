# -*- coding: utf-8 -*-
"""Acceso a datos del progreso. Todas las funciones reciben una conexión SQLAlchemy dentro de una transacción.
Columnas `at` / `updated_at` de progress, answers, drafts, prefs y sync_events: milisegundos Unix (hora del cliente)."""
import json
import time

from sqlalchemy import text

KEEP_SUBMISSIONS = 20


def now_ms():
    return int(time.time() * 1000)


def touch_day(c, uid, at=None):
    day = time.strftime("%Y-%m-%d", time.gmtime((at or now_ms()) / 1000))
    c.execute(text("INSERT INTO activity(user_id, day) VALUES (:u, :d) ON CONFLICT DO NOTHING"), {"u": uid, "d": day})


def get_state(c, uid, lang):
    p = {"u": uid, "l": lang}
    st = {"done": {}, "passed": {}, "attempts": {}, "best": {}, "answers": {}, "drafts": {}, "results": {}, "days": []}
    for r in c.execute(text("SELECT lesson, done, passed, attempts, best_score FROM progress WHERE user_id=:u AND lang=:l"), p):
        if r.done:
            st["done"][r.lesson] = True
        if r.passed:
            st["passed"][r.lesson] = True
        st["attempts"][r.lesson] = r.attempts
        st["best"][r.lesson] = r.best_score
    for r in c.execute(text("SELECT lesson, q, choice FROM answers WHERE user_id=:u AND lang=:l"), p):
        st["answers"].setdefault(r.lesson, {})[str(r.q)] = r.choice
    for r in c.execute(text("SELECT lesson, code FROM drafts WHERE user_id=:u AND lang=:l"), p):
        st["drafts"][r.lesson] = r.code
    for r in c.execute(text("""SELECT DISTINCT ON (lesson) lesson, report FROM submissions
                               WHERE user_id=:u AND lang=:l ORDER BY lesson, id DESC"""), p):
        st["results"][r.lesson] = r.report
    st["days"] = [r.day.isoformat() for r in c.execute(text("SELECT day FROM activity WHERE user_id=:u ORDER BY day"), {"u": uid})]
    return st


def set_answer(c, uid, lang, lesson, q, choice, at=None, newest_wins=False):
    at = at or now_ms()
    p = {"u": uid, "l": lang, "le": lesson, "q": q, "ch": choice, "at": at}
    if newest_wins:   # sync: gana el `at` más reciente
        c.execute(text("""INSERT INTO answers(user_id, lang, lesson, q, choice, at) VALUES (:u,:l,:le,:q,:ch,:at)
                          ON CONFLICT (user_id, lang, lesson, q) DO UPDATE SET choice=excluded.choice, at=excluded.at
                          WHERE answers.at < excluded.at"""), p)
    else:             # como en local: la primera respuesta es la que cuenta
        c.execute(text("""INSERT INTO answers(user_id, lang, lesson, q, choice, at) VALUES (:u,:l,:le,:q,:ch,:at)
                          ON CONFLICT DO NOTHING"""), p)
    touch_day(c, uid, at)


def set_done(c, uid, lang, lesson, value, at=None):
    at = at or now_ms()
    c.execute(text("""INSERT INTO progress(user_id, lang, lesson, done, updated_at, done_at)
                      VALUES (:u,:l,:le,:d,:at, CASE WHEN :d THEN :at END)
                      ON CONFLICT (user_id, lang, lesson) DO UPDATE SET done=excluded.done, updated_at=excluded.updated_at,
                        done_at = CASE WHEN excluded.done THEN COALESCE(progress.done_at, excluded.done_at) END
                      WHERE progress.updated_at <= excluded.updated_at"""),
              {"u": uid, "l": lang, "le": lesson, "d": bool(value), "at": at})
    if value:
        touch_day(c, uid, at)


def set_draft(c, uid, lang, lesson, code, at=None):
    at = at or now_ms()
    c.execute(text("""INSERT INTO drafts(user_id, lang, lesson, code, at) VALUES (:u,:l,:le,:c,:at)
                      ON CONFLICT (user_id, lang, lesson) DO UPDATE SET code=excluded.code, at=excluded.at
                      WHERE drafts.at <= excluded.at"""),
              {"u": uid, "l": lang, "le": lesson, "c": code, "at": at})


def add_submission(c, uid, lang, lesson, code, report):
    """Guarda el intento (últimos 20 por lección) y actualiza el progreso. Devuelve (primera_vez_aprobado, intentos)."""
    p = {"u": uid, "l": lang, "le": lesson}
    c.execute(text("""INSERT INTO submissions(user_id, lang, lesson, code, score, passed, report, at)
                      VALUES (:u,:l,:le,:c,:s,:p,CAST(:r AS jsonb),:at)"""),
              dict(p, c=code, s=int(report["score"]), p=bool(report["pass"]), r=json.dumps(report, ensure_ascii=False), at=now_ms()))
    c.execute(text("""DELETE FROM submissions WHERE user_id=:u AND lang=:l AND lesson=:le AND id NOT IN
                      (SELECT id FROM submissions WHERE user_id=:u AND lang=:l AND lesson=:le ORDER BY id DESC LIMIT :k)"""),
              dict(p, k=KEEP_SUBMISSIONS))
    prev = c.execute(text("SELECT passed FROM progress WHERE user_id=:u AND lang=:l AND lesson=:le FOR UPDATE"), p).first()
    first = bool(report["pass"]) and not (prev and prev.passed)
    row = c.execute(text("""INSERT INTO progress(user_id, lang, lesson, passed, best_score, attempts, updated_at, passed_at)
                            VALUES (:u,:l,:le,:p,:s,1,:at, CASE WHEN :p THEN :at END)
                            ON CONFLICT (user_id, lang, lesson) DO UPDATE SET
                              passed_at = CASE WHEN progress.passed THEN progress.passed_at
                                               WHEN excluded.passed THEN excluded.passed_at END,
                              passed = progress.passed OR excluded.passed,
                              best_score = GREATEST(progress.best_score, excluded.best_score),
                              attempts = progress.attempts + 1,
                              updated_at = GREATEST(progress.updated_at, excluded.updated_at)
                            RETURNING attempts"""),
                    dict(p, p=bool(report["pass"]), s=int(report["score"]), at=now_ms())).first()
    touch_day(c, uid)
    return first, row.attempts


def reset(c, uid, lang):
    for t in ("progress", "answers", "drafts", "submissions"):
        c.execute(text(f"DELETE FROM {t} WHERE user_id=:u AND lang=:l"), {"u": uid, "l": lang})


def get_prefs(c, uid):
    r = c.execute(text("SELECT data FROM prefs WHERE user_id=:u"), {"u": uid}).first()
    return r.data if r else {}


def set_prefs(c, uid, data, at=None):
    """Último gana. Con `at` (sync) solo se aplica si es más reciente que lo guardado. Devuelve True si se aplicó."""
    at = at or now_ms()
    r = c.execute(text("""INSERT INTO prefs(user_id, data, at) VALUES (:u, CAST(:d AS jsonb), :at)
                          ON CONFLICT (user_id) DO UPDATE SET data=excluded.data, at=excluded.at WHERE prefs.at <= excluded.at
                          RETURNING user_id"""), {"u": uid, "d": json.dumps(data), "at": at})
    return r.first() is not None
