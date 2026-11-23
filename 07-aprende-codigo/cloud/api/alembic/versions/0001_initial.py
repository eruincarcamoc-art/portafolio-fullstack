"""esquema inicial

Revision ID: 0001
Revises:
"""
from alembic import op

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None

TABLES = ["runner_info", "jobs", "sync_events", "prefs", "activity", "submissions", "drafts", "answers", "progress", "users"]


def upgrade():
    op.execute("""CREATE TABLE users (
        id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
        email text NOT NULL UNIQUE,
        name text NOT NULL DEFAULT '',
        pass_hash text NOT NULL,
        created_at timestamptz NOT NULL DEFAULT now(),
        is_admin boolean NOT NULL DEFAULT false)""")
    op.execute("""CREATE TABLE progress (
        user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
        lang text NOT NULL, lesson text NOT NULL,
        done boolean NOT NULL DEFAULT false, passed boolean NOT NULL DEFAULT false,
        best_score integer NOT NULL DEFAULT 0, attempts integer NOT NULL DEFAULT 0,
        updated_at bigint NOT NULL DEFAULT 0,
        PRIMARY KEY (user_id, lang, lesson))""")
    op.execute("""CREATE TABLE answers (
        user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
        lang text NOT NULL, lesson text NOT NULL, q integer NOT NULL, choice integer NOT NULL,
        at bigint NOT NULL,
        PRIMARY KEY (user_id, lang, lesson, q))""")
    op.execute("""CREATE TABLE drafts (
        user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
        lang text NOT NULL, lesson text NOT NULL, code text NOT NULL, at bigint NOT NULL,
        PRIMARY KEY (user_id, lang, lesson))""")
    op.execute("""CREATE TABLE submissions (
        id bigserial PRIMARY KEY,
        user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
        lang text NOT NULL, lesson text NOT NULL, code text NOT NULL,
        score integer NOT NULL, passed boolean NOT NULL, report jsonb NOT NULL, at bigint NOT NULL)""")
    op.execute("CREATE INDEX idx_submissions ON submissions (user_id, lang, lesson, id)")
    op.execute("""CREATE TABLE activity (
        user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
        day date NOT NULL, PRIMARY KEY (user_id, day))""")
    op.execute("""CREATE TABLE prefs (
        user_id uuid PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
        data jsonb NOT NULL DEFAULT '{}', at bigint NOT NULL DEFAULT 0)""")
    op.execute("""CREATE TABLE sync_events (
        id uuid PRIMARY KEY,
        user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
        at bigint NOT NULL)""")
    op.execute("CREATE INDEX idx_sync_events_user ON sync_events (user_id)")
    op.execute("""CREATE TABLE jobs (
        id bigserial PRIMARY KEY,
        user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
        kind text NOT NULL CHECK (kind IN ('run','grade')),
        lang text NOT NULL, lesson text,
        payload jsonb NOT NULL DEFAULT '{}',
        status text NOT NULL DEFAULT 'queued' CHECK (status IN ('queued','running','done','error')),
        result jsonb,
        created_at timestamptz NOT NULL DEFAULT now(),
        started_at timestamptz, finished_at timestamptz)""")
    op.execute("CREATE INDEX idx_jobs_status_id ON jobs (status, id)")
    op.execute("CREATE INDEX idx_jobs_user_created ON jobs (user_id, created_at)")
    # Extra (no está en el esquema base): el runner publica aquí sus herramientas para /api/health.
    op.execute("""CREATE TABLE runner_info (
        key text PRIMARY KEY, data jsonb NOT NULL, at timestamptz NOT NULL DEFAULT now())""")


def downgrade():
    for t in TABLES:
        op.execute(f"DROP TABLE IF EXISTS {t} CASCADE")
