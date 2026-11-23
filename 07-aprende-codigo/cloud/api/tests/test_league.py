import uuid
from datetime import datetime

import courses
import pytest
from sqlalchemy import text

from app import db, league, store

LANG = "java"
MOD = courses.get(LANG)
L1, L2 = MOD.LESSONS[0], MOD.LESSONS[1]
WEEK1 = [l for l in MOD.LESSONS if l["week"] == 1]
PAST = datetime(2026, 11, 18, 12, 0, tzinfo=league.TZ)   # miércoles de 2026-W47
NEXT = datetime(2026, 11, 25, 12, 0, tzinfo=league.TZ)   # miércoles de 2026-W48
W47 = league.week_label(PAST)


def ms(dt):
    return int(dt.timestamp() * 1000)


def mkuser(name, tier="bronce"):
    uid = uuid.uuid4()
    with db.engine().begin() as c:
        c.execute(text("INSERT INTO users(id, email, pass_hash) VALUES (:i,:e,'x')"), {"i": uid, "e": "%s@x.com" % uid})
        league.ensure_member(c, uid)
        c.execute(text("UPDATE league_members SET alias=:a, tier=:t WHERE user_id=:u"), {"a": name, "t": tier, "u": uid})
    return uid


def xp(uid, label=W47):
    s, e = league.week_bounds_ms(label)
    with db.engine().begin() as c:
        return league.weekly_xp(c, [uid], s, e)[uid]


def test_week_bounds_ecuador():
    assert W47 == "2026-W47"
    s, e = league.week_bounds_ms("2026-W47")
    assert datetime.utcfromtimestamp(s / 1000) == datetime(2026, 11, 16, 5, 0)   # lunes 00:00 UTC-5
    assert e - s == 7 * 86400 * 1000
    assert league.ends_at("2026-W47") == "2026-11-23T05:00:00Z"
    # domingo 23:59 Ecuador sigue en W47; lunes 00:00 ya es W48
    assert league.week_label(datetime(2026, 11, 22, 23, 59, tzinfo=league.TZ)) == "2026-W47"
    assert league.week_label(datetime(2026, 11, 23, 0, 0, tzinfo=league.TZ)) == "2026-W48"


def test_weekly_xp_rules():
    u = mkuser("Xpero")
    s, e = league.week_bounds_ms(W47)
    t = s + 1000
    q = L1["quiz"][0]
    wrong = (q[2] + 1) % len(q[1])
    pred = courses.base.extras(MOD)[L1["id"]]["predict"]["correct"]
    with db.engine().begin() as c:
        store.set_answer(c, u, LANG, L1["id"], 0, q[2], at=t)                 # +10
        store.set_answer(c, u, LANG, L1["id"], 1, (L1["quiz"][1][2] + 1) % len(L1["quiz"][1][1]), at=t)   # incorrecta: 0
        store.set_answer(c, u, LANG, L1["id"], 100, pred, at=t)               # predicción +10
        store.set_answer(c, u, LANG, L2["id"], 0, L2["quiz"][0][2], at=s - 5)  # semana anterior: 0
        store.set_answer(c, u, LANG, MOD.LESSONS[2]["id"], 0, MOD.LESSONS[2]["quiz"][0][2], at=e)      # semana siguiente: 0
    assert xp(u) == 20
    with db.engine().begin() as c:
        store.set_done(c, u, LANG, L2["id"], True, at=t)                       # +20
        c.execute(text("UPDATE progress SET passed=true, passed_at=:t WHERE user_id=:u AND lang=:l AND lesson=:le"),
                  {"u": u, "l": LANG, "le": L2["id"], "t": t})                 # +30
    assert xp(u) == 20 + 20 + 30
    assert xp(u, "2026-W46") == 10 and xp(u, "2026-W48") == 10


def test_done_not_recounted_and_week_bonus():
    u = mkuser("Semana")
    s, e = league.week_bounds_ms(W47)
    with db.engine().begin() as c:
        for i, l in enumerate(WEEK1):
            store.set_done(c, u, LANG, l["id"], True, at=s + 1000 + i)
    assert xp(u) == 20 * len(WEEK1) + 50
    # volver a marcar o enviar más tarde no mueve done_at
    with db.engine().begin() as c:
        store.set_done(c, u, LANG, WEEK1[0]["id"], True, at=e + 5000)
    assert xp(u, "2026-W48") == 0
    # semana a medias repartida en dos semanas: el bono cae en la semana de la última lección
    v = mkuser("Repartida")
    with db.engine().begin() as c:
        for i, l in enumerate(WEEK1):
            store.set_done(c, v, LANG, l["id"], True, at=(s - 1000 if i == 0 else s + 1000))
    assert xp(v) == 20 * (len(WEEK1) - 1) + 50
    assert xp(v, "2026-W46") == 20


def test_first_pass_marks_passed_at():
    u = mkuser("Aprobado")
    with db.engine().begin() as c:
        first, _ = store.add_submission(c, u, LANG, L1["id"], "x", {"score": 3, "pass": False})
        assert not first
        first, _ = store.add_submission(c, u, LANG, L1["id"], "x", {"score": 9, "pass": True})
        assert first
        t1 = c.execute(text("SELECT passed_at FROM progress WHERE user_id=:u"), {"u": u}).scalar()
        first, _ = store.add_submission(c, u, LANG, L1["id"], "x", {"score": 9, "pass": True})
        assert not first
        assert c.execute(text("SELECT passed_at FROM progress WHERE user_id=:u"), {"u": u}).scalar() == t1
    assert t1 is not None


def test_alias_rules(client, user):
    assert client.put("/api/league/alias", json={"alias": "ab"}, headers=user).status_code == 400
    assert client.put("/api/league/alias", json={"alias": "x" * 21}, headers=user).status_code == 400
    assert client.put("/api/league/alias", json={"alias": "hola!"}, headers=user).status_code == 400
    assert client.put("/api/league/alias", json={"alias": "Eres PUTA"}, headers=user).status_code == 400
    assert client.put("/api/league/alias", json={"alias": "m13rd4"}, headers=user).status_code == 400
    assert client.put("/api/league/alias", json={}, headers=user).status_code == 400
    assert client.put("/api/league/alias", json={"alias": "Ana_99 ok"}).status_code == 401
    r = client.put("/api/league/alias", json={"alias": "  Ana  Pro "}, headers=user)
    assert r.status_code == 200 and r.json()["alias"] == "Ana Pro"
    r2 = client.post("/api/auth/register", json={"email": "b@example.com", "password": "secreto123"})
    h2 = {"Authorization": "Bearer " + r2.json()["token"]}
    assert client.put("/api/league/alias", json={"alias": "ana pro"}, headers=h2).status_code == 409
    assert client.put("/api/league/alias", json={"alias": "Ana Pro"}, headers=user).status_code == 200   # el suyo
    assert client.put("/api/league/alias", json={"alias": "Ñandú_1"}, headers=h2).status_code == 200


def test_get_league_default_alias_and_hidden(client, user):
    r = client.get("/api/league?lang=java", headers=user)
    j = r.json()
    assert r.status_code == 200 and j["tier"] == "bronce" and j["my_rank"] == 1 and j["promote_n"] == 3
    assert j["week"].startswith("20") and "-W" in j["week"] and j["ends_at"].endswith("Z")
    assert len(j["group"]) == 1 and j["group"][0]["me"] and j["group"][0]["alias"].startswith("Alumno ") and j["group"][0]["xp"] == 0
    assert client.get("/api/league?lang=nope", headers=user).status_code == 400
    assert client.get("/api/league").status_code == 401
    r = client.put("/api/league/alias", json={"hidden": True}, headers=user)
    assert r.status_code == 200 and r.json()["hidden"] is True
    j = client.get("/api/league", headers=user).json()
    assert j["group"] == [] and j["my_rank"] is None and j["hidden"] is True
    client.put("/api/league/alias", json={"hidden": False}, headers=user)
    assert client.get("/api/league", headers=user).json()["my_rank"] == 1


def test_groups_of_30_and_ranking():
    ids = [mkuser("Al%02d" % i) for i in range(31)]
    s, _ = league.week_bounds_ms(W47)
    with db.engine().begin() as c:
        store.set_done(c, ids[5], LANG, L1["id"], True, at=s + 10)
        store.set_done(c, ids[7], LANG, L1["id"], True, at=s + 10)
        store.set_done(c, ids[7], LANG, L2["id"], True, at=s + 10)
        for u in ids:
            league.view(c, u, PAST)
        views = [league.view(c, u, PAST) for u in ids]
    assert all(len(v["group"]) <= 30 for v in views)
    assert sorted({len(v["group"]) for v in views}) == [1, 30]
    v7 = views[7]
    assert v7["my_rank"] == 1 and v7["group"][0]["xp"] == 40
    assert [g["me"] for g in v7["group"]].count(True) == 1


def seed_group(tier, n, xps):
    """n alumnos en un grupo de 2026-W47 con el XP indicado (lecciones hechas); devuelve ids en orden de xp descendente."""
    s, _ = league.week_bounds_ms(W47)
    ids = [mkuser("%s%02d" % (tier[:2], i), tier) for i in range(n)]
    with db.engine().begin() as c:
        for u, x in zip(ids, xps):
            league.join_week(c, u, W47)
            for k in range(x // 20):
                store.set_done(c, u, LANG, MOD.LESSONS[k]["id"], True, at=s + 100 + k)
    return ids


def tier_of(u):
    with db.engine().begin() as c:
        return c.execute(text("SELECT tier FROM league_members WHERE user_id=:u"), {"u": u}).scalar()


def test_rollover_promote_demote_idempotent():
    xps = [20 * (10 - i) for i in range(10)]    # 200, 180, ... 20
    plata = seed_group("plata", 10, xps)
    bronce = seed_group("bronce", 10, xps)
    diamante = seed_group("diamante", 10, xps)
    with db.engine().begin() as c:
        assert league.rollover(c, PAST) == []   # misma semana: nada que cerrar
    with db.engine().begin() as c:
        assert league.rollover(c, NEXT) == [W47]
    for ids, tier in ((plata, "plata"), (bronce, "bronce"), (diamante, "diamante")):
        up = {"bronce": "plata", "plata": "oro", "diamante": "diamante"}[tier]
        down = {"bronce": "bronce", "plata": "bronce", "diamante": "oro"}[tier]
        assert [tier_of(u) for u in ids[:3]] == [up] * 3
        assert [tier_of(u) for u in ids[3:7]] == [tier] * 4
        assert [tier_of(u) for u in ids[7:]] == [down] * 3
    with db.engine().begin() as c:
        assert league.rollover(c, NEXT) == []   # idempotente
        n = c.execute(text("SELECT count(*) FROM league_history WHERE week=:w"), {"w": W47}).scalar()
        h = c.execute(text("SELECT rank, xp, result, new_tier FROM league_history WHERE week=:w AND user_id=:u"),
                      {"w": W47, "u": plata[0]}).first()
        assert c.execute(text("SELECT count(*) FROM league_rollovers")).scalar() == 1
    assert n == 30 and (h.rank, h.xp, h.result, h.new_tier) == (1, xp(plata[0]), "up", "oro") and h.xp >= 200


def test_rollover_small_group_and_zero_xp():
    ids = seed_group("plata", 4, [40, 20, 0, 0])      # grupo < 6: nadie baja; sin XP no se sube
    with db.engine().begin() as c:
        league.rollover(c, NEXT)
    assert [tier_of(u) for u in ids] == ["oro", "oro", "plata", "plata"]


def test_rollover_on_first_access_and_new_tier_group(client, user):
    j = client.get("/api/league", headers=user).json()
    with db.engine().begin() as c:
        uid = c.execute(text("SELECT user_id FROM league_members")).scalar()
        # trasladar su participación a la semana pasada (como si el cierre aún no se hubiera hecho)
        c.execute(text("UPDATE league_entries SET week=:w"), {"w": W47})
        s, _ = league.week_bounds_ms(W47)
        store.set_done(c, uid, LANG, L1["id"], True, at=s + 50)
    with db.engine().begin() as c:
        v = league.view(c, uid, NEXT)               # primer acceso tras el cierre: rollover automático
        assert c.execute(text("SELECT result FROM league_history WHERE user_id=:u"), {"u": uid}).scalar() == "up"
    assert v["week"] == "2026-W48" and v["tier"] == "plata" and v["my_rank"] == 1 and v["demote_n"] == 3
    assert j["tier"] == "bronce"


def test_admin_cli(capsys):
    from app import admin
    ids = seed_group("plata", 3, [20, 0, 0])
    with db.engine().begin() as c:
        c.execute(text("UPDATE league_entries SET week='2020-W10'"))
    admin.main(["league-rollover"])
    assert "2020-W10" in capsys.readouterr().out
    admin.main(["league-rollover"])
    assert "Nada que cerrar" in capsys.readouterr().out


def test_active_users_enrolled_without_opening(client):
    """Ana (3 lecciones, alias) nunca abre la liga; Luis (1 lección) sí: ambos deben verse."""
    ana, luis = uuid.uuid4(), uuid.uuid4()
    s, _ = league.week_bounds_ms(W47)
    with db.engine().begin() as c:
        for u, n in ((ana, "ana"), (luis, "luis")):
            c.execute(text("INSERT INTO users(id, email, pass_hash) VALUES (:i,:e,'x')"), {"i": u, "e": n + "@x.com"})
        for k in range(3):
            store.set_done(c, ana, LANG, MOD.LESSONS[k]["id"], True, at=s + 100 + k)
        store.set_done(c, luis, LANG, L1["id"], True, at=s + 100)
        league.set_alias(c, ana, "Ana Estrella")
    with db.engine().begin() as c:
        v = league.view(c, luis, PAST)
        again = league.view(c, luis, PAST)
        assert c.execute(text("SELECT count(*) FROM league_entries WHERE week=:w"), {"w": W47}).scalar() == 2
    assert v == again and v["my_rank"] == 2
    assert [(g["alias"], g["xp"]) for g in v["group"]][0] == ("Ana Estrella", 110)
    assert v["group"][1]["me"] and v["group"][1]["xp"] == 20
