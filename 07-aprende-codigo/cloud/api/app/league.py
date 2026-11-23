# -*- coding: utf-8 -*-
"""Liga semanal. XP de la semana calculado en el servidor con las reglas del cliente (public/app.js xpOf):
+10 respuesta correcta (quiz y predicción, pregunta 100), +20 lección hecha, +30 misión aprobada por primera vez,
+50 semana del curso completa. Semana = lunes 00:00 a domingo 24:00 hora de Ecuador (UTC-5, sin horario de verano).
Suma todos los lenguajes. Marcas de tiempo: answers.at, progress.done_at / passed_at (ms Unix)."""
import functools
import random
import re
import unicodedata
from datetime import datetime, timedelta, timezone

from sqlalchemy import text

import courses
from courses import base

TZ = timezone(timedelta(hours=-5))
TIERS = ["bronce", "plata", "oro", "diamante"]
GROUP_MAX = 30
PROMOTE_N = DEMOTE_N = 3
MIN_GROUP_FOR_DEMOTION = 6
PREDICT_Q = 100
LOCK = 727001

ALIAS_RE = re.compile(r"[\w ]{3,20}")
_BAD = ["puta", "puto", "mierda", "mrd", "pendej", "cabron", "verga", "coño", "concha", "chucha", "gilipollas", "marica",
        "maricon", "joder", "culo", "pene", "pija", "zorra", "idiota", "estupid", "imbecil", "fuck", "shit", "bitch",
        "asshole", "dick", "cunt", "nazi", "hitler", "nigg", "fag", "porn", "sexo", "sex"]
_LEET = str.maketrans("013457@$", "oieastas")


def now():
    return datetime.now(TZ)


# ---------------------------------------------------------------- semanas
def week_label(dt):
    y, w, _ = dt.astimezone(TZ).isocalendar()
    return "%d-W%02d" % (y, w)


def week_start(label):
    y, w = label.split("-W")
    return datetime.fromisocalendar(int(y), int(w), 1).replace(tzinfo=TZ)


def week_bounds_ms(label):
    s = week_start(label)
    return int(s.timestamp() * 1000), int((s + timedelta(days=7)).timestamp() * 1000)


def ends_at(label):
    return (week_start(label) + timedelta(days=7)).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# ---------------------------------------------------------------- alias
def _norm(s):
    s = unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z]", "", s.translate(_LEET))


def check_alias(raw):
    """Devuelve el alias limpio o lanza ValueError con el motivo."""
    a = re.sub(r" +", " ", str(raw or "").strip())
    if not ALIAS_RE.fullmatch(a):
        raise ValueError("El alias debe tener de 3 a 20 caracteres: letras, números, _ y espacios")
    n = _norm(a)
    if any(unicodedata.normalize("NFKD", b).encode("ascii", "ignore").decode() in n for b in _BAD):
        raise ValueError("Ese alias no está permitido")
    return a


def _lock(c):
    c.execute(text("SELECT pg_advisory_xact_lock(:k)"), {"k": LOCK})


def ensure_member(c, uid):
    q = "SELECT alias, hidden, tier FROM league_members WHERE user_id=:u"
    r = c.execute(text(q), {"u": uid}).first()
    if r:
        return r
    for _ in range(50):
        alias = "Alumno %04d" % random.randint(0, 9999)
        r = c.execute(text("INSERT INTO league_members(user_id, alias) VALUES (:u,:a) ON CONFLICT DO NOTHING "
                           "RETURNING alias, hidden, tier"), {"u": uid, "a": alias}).first()
        if r:
            return r
        r = c.execute(text(q), {"u": uid}).first()
        if r:
            return r
    alias = "Alumno %s" % str(uid)[:8]
    return c.execute(text("INSERT INTO league_members(user_id, alias) VALUES (:u,:a) RETURNING alias, hidden, tier"),
                     {"u": uid, "a": alias}).first()


def set_alias(c, uid, alias=None, hidden=None):
    """Lanza ValueError (alias no válido) o KeyError('taken')."""
    ensure_member(c, uid)
    if alias is not None:
        a = check_alias(alias)
        if c.execute(text("SELECT 1 FROM league_members WHERE lower(alias)=lower(:a) AND user_id<>:u"), {"a": a, "u": uid}).first():
            raise KeyError("taken")
        c.execute(text("UPDATE league_members SET alias=:a WHERE user_id=:u"), {"a": a, "u": uid})
    if hidden is not None:
        c.execute(text("UPDATE league_members SET hidden=:h WHERE user_id=:u"), {"h": bool(hidden), "u": uid})
        if hidden:   # sale del grupo de esta semana
            c.execute(text("DELETE FROM league_entries WHERE user_id=:u AND week=:w"), {"u": uid, "w": week_label(now())})
    return c.execute(text("SELECT alias, hidden, tier FROM league_members WHERE user_id=:u"), {"u": uid}).first()


# ---------------------------------------------------------------- XP semanal
@functools.lru_cache(maxsize=None)
def _index(lang):
    """lesson -> (semana, {q: correcta}). Incluye la predicción como pregunta 100."""
    mod = courses.get(lang)
    if not mod:
        return {}
    ex, out = base.extras(mod), {}
    for l in mod.LESSONS:
        ans = {i: q[2] for i, q in enumerate(l["quiz"])}
        p = (ex.get(l["id"]) or {}).get("predict")
        if p and p.get("correct") is not None:
            ans[PREDICT_Q] = p["correct"]
        out[l["id"]] = (l["week"], ans)
    return out


def weekly_xp(c, uids, start_ms, end_ms):
    """{uid: xp} para la semana [start_ms, end_ms)."""
    uids = list(uids)
    xp = {u: 0 for u in uids}
    if not uids:
        return xp
    p = {"ids": uids, "s": start_ms, "e": end_ms}
    for r in c.execute(text("SELECT user_id, lang, lesson, q, choice FROM answers "
                            "WHERE user_id = ANY(:ids) AND at >= :s AND at < :e"), p):
        ix = _index(r.lang).get(r.lesson)
        if ix and ix[1].get(r.q) == r.choice:
            xp[r.user_id] += 10
    done = {}   # (uid, lang) -> {lección: done_at}
    for r in c.execute(text("SELECT user_id, lang, lesson, done_at, passed_at FROM progress "
                            "WHERE user_id = ANY(:ids) AND (done_at < :e OR (passed_at >= :s AND passed_at < :e))"), p):
        ix = _index(r.lang).get(r.lesson)
        if not ix:
            continue
        if r.passed_at is not None and start_ms <= r.passed_at < end_ms:
            xp[r.user_id] += 30
        if r.done_at is not None and r.done_at < end_ms:
            done.setdefault((r.user_id, r.lang), {})[r.lesson] = r.done_at
            if r.done_at >= start_ms:
                xp[r.user_id] += 20
    for (u, lang), d in done.items():
        weeks = {}
        for lesson, (w, _) in _index(lang).items():
            weeks.setdefault(w, []).append(lesson)
        for w, ls in weeks.items():
            if all(l in d for l in ls) and start_ms <= max(d[l] for l in ls) < end_ms:
                xp[u] += 50
    return xp


def ranked(c, uids, label):
    s, e = week_bounds_ms(label)
    xp = weekly_xp(c, uids, s, e)
    alias = {r.user_id: r.alias for r in c.execute(text("SELECT user_id, alias FROM league_members WHERE user_id = ANY(:i)"),
                                                   {"i": list(uids)})}
    return sorted(uids, key=lambda u: (-xp[u], alias.get(u, "").lower(), str(u))), xp, alias


# ---------------------------------------------------------------- grupos
def join_week(c, uid, label):
    """Devuelve (tier, grp) del usuario esta semana; lo coloca en un grupo con sitio de su tier si aún no está."""
    q = "SELECT tier, grp FROM league_entries WHERE week=:w AND user_id=:u"
    r = c.execute(text(q), {"w": label, "u": uid}).first()
    if r:
        return r.tier, r.grp
    _lock(c)
    r = c.execute(text(q), {"w": label, "u": uid}).first()
    if r:
        return r.tier, r.grp
    tier = c.execute(text("SELECT tier FROM league_members WHERE user_id=:u"), {"u": uid}).scalar()
    g = c.execute(text("SELECT grp FROM league_entries WHERE week=:w AND tier=:t GROUP BY grp "
                       "HAVING count(*) < :m ORDER BY grp LIMIT 1"), {"w": label, "t": tier, "m": GROUP_MAX}).scalar()
    if g is None:
        g = (c.execute(text("SELECT max(grp) FROM league_entries WHERE week=:w AND tier=:t"), {"w": label, "t": tier}).scalar() or 0) + 1
    c.execute(text("INSERT INTO league_entries(week, user_id, tier, grp) VALUES (:w,:u,:t,:g)"), {"w": label, "u": uid, "t": tier, "g": g})
    return tier, g


def enroll_active(c, label):
    """Inscribe en la semana a todo usuario no oculto que ya sea miembro o tenga XP > 0 (actividad en la semana).
    Orden por id: determinista e idempotente, no depende de quién abra primero la liga."""
    s, e = week_bounds_ms(label)
    p = {"w": label, "s": s, "e": e}
    ids = c.execute(text("""SELECT DISTINCT x.user_id FROM (
            SELECT user_id FROM answers WHERE at >= :s AND at < :e
            UNION SELECT user_id FROM progress WHERE done_at >= :s AND done_at < :e
            UNION SELECT user_id FROM progress WHERE passed_at >= :s AND passed_at < :e) x
            WHERE x.user_id NOT IN (SELECT user_id FROM league_entries WHERE week=:w)
              AND x.user_id NOT IN (SELECT user_id FROM league_members WHERE hidden)""" ), p).scalars().all()
    for u in ids:
        ensure_member(c, u)
    pend = c.execute(text("""SELECT m.user_id FROM league_members m WHERE NOT m.hidden
            AND NOT EXISTS (SELECT 1 FROM league_entries e WHERE e.week=:w AND e.user_id=m.user_id)
            ORDER BY m.user_id"""), p).scalars().all()
    for u in pend:
        join_week(c, u, label)


def view(c, uid, when=None):
    when = when or now()
    rollover(c, when)
    label = week_label(when)
    m = ensure_member(c, uid)
    out = {"week": label, "ends_at": ends_at(label), "tier": m.tier, "group": [], "my_rank": None,
           "promote_n": PROMOTE_N, "demote_n": DEMOTE_N, "hidden": bool(m.hidden), "alias": m.alias}
    if m.hidden:
        return out
    enroll_active(c, label)
    tier, grp = join_week(c, uid, label)
    out["tier"] = tier
    ids = [r.user_id for r in c.execute(text("SELECT user_id FROM league_entries WHERE week=:w AND tier=:t AND grp=:g"),
                                        {"w": label, "t": tier, "g": grp})]
    order, xp, alias = ranked(c, ids, label)
    out["group"] = [{"alias": alias[u], "xp": xp[u], "me": u == uid} for u in order]
    out["my_rank"] = order.index(uid) + 1
    if tier == TIERS[-1]:
        out["promote_n"] = 0
    if tier == TIERS[0]:
        out["demote_n"] = 0
    return out


# ---------------------------------------------------------------- cierre de semana
def rollover(c, when=None):
    """Cierra todas las semanas ya terminadas con grupos sin procesar. Idempotente. Devuelve las semanas cerradas."""
    label = week_label(when or now())
    pending = c.execute(text("SELECT DISTINCT week FROM league_entries WHERE week < :w "
                             "AND week NOT IN (SELECT week FROM league_rollovers) ORDER BY week"), {"w": label}).scalars().all()
    if not pending:
        return []
    _lock(c)
    closed = []
    for w in pending:
        if c.execute(text("SELECT 1 FROM league_rollovers WHERE week=:w"), {"w": w}).first():
            continue
        groups = {}
        for r in c.execute(text("SELECT user_id, tier, grp FROM league_entries WHERE week=:w"), {"w": w}):
            groups.setdefault((r.tier, r.grp), []).append(r.user_id)
        for (tier, grp), ids in sorted(groups.items()):
            order, xp, _ = ranked(c, ids, w)
            ti = TIERS.index(tier)
            up = set(u for u in order[:PROMOTE_N] if xp[u] > 0) if ti < len(TIERS) - 1 else set()
            down = set()
            if ti > 0 and len(order) >= MIN_GROUP_FOR_DEMOTION:
                down = set(u for u in order[-DEMOTE_N:] if u not in up)
            for i, u in enumerate(order):
                res = "up" if u in up else "down" if u in down else "stay"
                new = TIERS[ti + 1] if res == "up" else TIERS[ti - 1] if res == "down" else tier
                c.execute(text("INSERT INTO league_history(week, user_id, tier, grp, xp, rank, result, new_tier) "
                               "VALUES (:w,:u,:t,:g,:x,:r,:res,:n) ON CONFLICT DO NOTHING"),
                          {"w": w, "u": u, "t": tier, "g": grp, "x": xp[u], "r": i + 1, "res": res, "n": new})
                if new != tier:
                    c.execute(text("UPDATE league_members SET tier=:n WHERE user_id=:u"), {"n": new, "u": u})
        c.execute(text("INSERT INTO league_rollovers(week) VALUES (:w) ON CONFLICT DO NOTHING"), {"w": w})
        closed.append(w)
    return closed
