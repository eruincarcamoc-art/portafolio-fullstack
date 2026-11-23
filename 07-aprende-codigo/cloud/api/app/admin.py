# -*- coding: utf-8 -*-
"""CLI de administración:  python -m app.admin <comando>
  create EMAIL [--name N] [--password P] [--admin]   crea un usuario (pide la contraseña si no se da)
  reset  EMAIL [--password P]                        cambia la contraseña (cierra las sesiones abiertas)
  list                                               usuarios con su progreso
  progress EMAIL                                     lecciones por lenguaje de un usuario
  delete EMAIL                                       borra usuario y todos sus datos
  league-rollover                                    cierra las semanas de la liga ya terminadas (idempotente)"""
import argparse
import getpass
import sys

from sqlalchemy import text

from . import security
from .db import engine


def _pw(a):
    if a.password:
        return a.password
    p = getpass.getpass("Contraseña: ")
    if len(p) < 8:
        sys.exit("Mínimo 8 caracteres")
    return p


def main(argv=None):
    ap = argparse.ArgumentParser(prog="python -m app.admin")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("create"); s.add_argument("email"); s.add_argument("--name", default=""); s.add_argument("--password"); s.add_argument("--admin", action="store_true")
    s = sub.add_parser("reset"); s.add_argument("email"); s.add_argument("--password")
    sub.add_parser("list")
    s = sub.add_parser("progress"); s.add_argument("email")
    s = sub.add_parser("delete"); s.add_argument("email")
    sub.add_parser("league-rollover")
    a = ap.parse_args(argv)
    email = getattr(a, "email", "").strip().lower()
    with engine().begin() as c:
        if a.cmd == "create":
            if len(a.password or "xxxxxxxx") < 8:
                sys.exit("Mínimo 8 caracteres")
            c.execute(text("INSERT INTO users(email, name, pass_hash, is_admin) VALUES (:e,:n,:h,:a)"),
                      {"e": email, "n": a.name, "h": security.hash_password(_pw(a)), "a": a.admin})
            print("Usuario creado:", email)
        elif a.cmd == "reset":
            if len(a.password or "xxxxxxxx") < 8:
                sys.exit("Mínimo 8 caracteres")
            n = c.execute(text("UPDATE users SET pass_hash=:h WHERE email=:e"),
                          {"h": security.hash_password(_pw(a)), "e": email}).rowcount
            print("Contraseña cambiada" if n else "No existe ese usuario")
            if not n:
                sys.exit(1)
        elif a.cmd == "list":
            rows = c.execute(text("""SELECT u.email, u.name, u.is_admin, u.created_at,
                    (SELECT count(*) FROM progress p WHERE p.user_id=u.id AND p.done) AS done,
                    (SELECT count(*) FROM progress p WHERE p.user_id=u.id AND p.passed) AS passed,
                    (SELECT max(day) FROM activity a WHERE a.user_id=u.id) AS last_day
                    FROM users u ORDER BY u.created_at""")).all()
            print("%-34s %-5s %6s %7s  %s" % ("correo", "admin", "hechas", "pasadas", "última actividad"))
            for r in rows:
                print("%-34s %-5s %6d %7d  %s" % (r.email, "sí" if r.is_admin else "", r.done, r.passed, r.last_day or "-"))
            print(len(rows), "usuarios")
        elif a.cmd == "progress":
            rows = c.execute(text("""SELECT p.lang, count(*) FILTER (WHERE p.done) AS done, count(*) FILTER (WHERE p.passed) AS passed,
                    coalesce(sum(p.attempts),0) AS attempts FROM progress p JOIN users u ON u.id=p.user_id
                    WHERE u.email=:e GROUP BY p.lang ORDER BY p.lang"""), {"e": email}).all()
            for r in rows:
                print("%-12s hechas %3d  pasadas %3d  intentos %4d" % (r.lang, r.done, r.passed, r.attempts))
            if not rows:
                print("Sin progreso")
        elif a.cmd == "league-rollover":
            from . import league
            closed = league.rollover(c)
            print("Semanas cerradas: " + ", ".join(closed) if closed else "Nada que cerrar")
        elif a.cmd == "delete":
            n = c.execute(text("DELETE FROM users WHERE email=:e"), {"e": email}).rowcount
            print("Borrado" if n else "No existe ese usuario")


if __name__ == "__main__":
    main()
