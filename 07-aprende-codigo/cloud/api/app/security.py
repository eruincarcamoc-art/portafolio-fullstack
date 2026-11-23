# -*- coding: utf-8 -*-
import base64
import hashlib
import hmac
import json
import time

from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerificationError

from . import config

_ph = PasswordHasher()


def hash_password(pw):
    return _ph.hash(pw)


def verify_password(pw, h):
    try:
        return _ph.verify(h, pw)
    except (VerificationError, InvalidHashError):
        return False


def _b64(b):
    return base64.urlsafe_b64encode(b).rstrip(b"=").decode()


def _unb64(s):
    return base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))


def _key():
    if not config.SECRET_KEY:
        raise RuntimeError("Falta SECRET_KEY")
    return config.SECRET_KEY.encode()


def pass_tag(pass_hash):
    """Huella corta de la contraseña: al cambiarla, los tokens viejos dejan de valer."""
    return hashlib.sha256(pass_hash.encode()).hexdigest()[:10]


def make_token(user_id, pass_hash, days=None):
    now = int(time.time())
    body = _b64(json.dumps({"sub": str(user_id), "iat": now, "exp": now + 86400 * (days or config.TOKEN_DAYS),
                            "pv": pass_tag(pass_hash)}, separators=(",", ":")).encode())
    sig = _b64(hmac.new(_key(), body.encode(), hashlib.sha256).digest())
    return body + "." + sig


def read_token(token):
    """Devuelve el payload si la firma y la fecha son válidas; si no, None."""
    try:
        body, sig = token.split(".")
        good = _b64(hmac.new(_key(), body.encode(), hashlib.sha256).digest())
        if not hmac.compare_digest(sig, good):
            return None
        p = json.loads(_unb64(body))
        return p if p["exp"] > time.time() else None
    except Exception:
        return None
