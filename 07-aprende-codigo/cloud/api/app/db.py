# -*- coding: utf-8 -*-
from sqlalchemy import create_engine

from . import config

_engine = None


def engine():
    global _engine
    if _engine is None:
        _engine = create_engine(config.DATABASE_URL, pool_size=10, max_overflow=10, pool_pre_ping=True)
    return _engine


def reset_engine():
    global _engine
    if _engine is not None:
        _engine.dispose()
    _engine = None
