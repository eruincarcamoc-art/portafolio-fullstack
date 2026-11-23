from alembic import context
from sqlalchemy import create_engine

from app import config

def run():
    eng = create_engine(config.DATABASE_URL)
    with eng.connect() as conn:
        context.configure(connection=conn, target_metadata=None)
        with context.begin_transaction():
            context.run_migrations()

run()
