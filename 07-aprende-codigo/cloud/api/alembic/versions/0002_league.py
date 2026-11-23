"""liga semanal: alias, grupos, historial; marcas done_at / passed_at en progress

Revision ID: 0002
Revises: 0001
"""
from alembic import op

revision = "0002"
down_revision = "0001"
branch_labels = None
depends_on = None


def upgrade():
    op.execute("ALTER TABLE progress ADD COLUMN done_at bigint, ADD COLUMN passed_at bigint")
    op.execute("UPDATE progress SET done_at = updated_at WHERE done")
    op.execute("UPDATE progress SET passed_at = updated_at WHERE passed")
    op.execute("""CREATE TABLE league_members (
        user_id uuid PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
        alias text NOT NULL, hidden boolean NOT NULL DEFAULT false,
        tier text NOT NULL DEFAULT 'bronce' CHECK (tier IN ('bronce','plata','oro','diamante')),
        created_at timestamptz NOT NULL DEFAULT now())""")
    op.execute("CREATE UNIQUE INDEX uq_league_alias ON league_members (lower(alias))")
    op.execute("""CREATE TABLE league_entries (
        week text NOT NULL, user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
        tier text NOT NULL, grp integer NOT NULL, PRIMARY KEY (week, user_id))""")
    op.execute("CREATE INDEX idx_league_entries_group ON league_entries (week, tier, grp)")
    op.execute("""CREATE TABLE league_history (
        week text NOT NULL, user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
        tier text NOT NULL, grp integer NOT NULL, xp integer NOT NULL, rank integer NOT NULL,
        result text NOT NULL CHECK (result IN ('up','down','stay')), new_tier text NOT NULL,
        PRIMARY KEY (week, user_id))""")
    op.execute("CREATE TABLE league_rollovers (week text PRIMARY KEY, done_at timestamptz NOT NULL DEFAULT now())")


def downgrade():
    for t in ("league_rollovers", "league_history", "league_entries", "league_members"):
        op.execute(f"DROP TABLE IF EXISTS {t} CASCADE")
    op.execute("ALTER TABLE progress DROP COLUMN passed_at, DROP COLUMN done_at")
