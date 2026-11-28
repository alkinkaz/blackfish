# type: ignore
"""add service local_port column

Records the local port a caller asked a Slurm service's tunnel to listen on.
NULL for services created before this migration, and for services launched
without one, whose tunnel takes any free port.

Revision ID: b658f21e9663
Revises: 3245496daa70
Create Date: 2026-11-28 23:54:29.653141+00:00

"""

from __future__ import annotations

import warnings

import sqlalchemy as sa
from alembic import op
from advanced_alchemy.types import (
    EncryptedString,
    EncryptedText,
    GUID,
    ORA_JSONB,
    DateTimeUTC,
)
from sqlalchemy import Text  # noqa: F401

__all__ = [
    "downgrade",
    "upgrade",
    "schema_upgrades",
    "schema_downgrades",
    "data_upgrades",
    "data_downgrades",
]

sa.GUID = GUID
sa.DateTimeUTC = DateTimeUTC
sa.ORA_JSONB = ORA_JSONB
sa.EncryptedString = EncryptedString
sa.EncryptedText = EncryptedText

# revision identifiers, used by Alembic.
revision = "b658f21e9663"
down_revision = "3245496daa70"
branch_labels = None
depends_on = None


def upgrade() -> None:
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", category=UserWarning)
        with op.get_context().autocommit_block():
            schema_upgrades()
            data_upgrades()


def downgrade() -> None:
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", category=UserWarning)
        with op.get_context().autocommit_block():
            data_downgrades()
            schema_downgrades()


def schema_upgrades() -> None:
    """schema upgrade migrations go here."""

    with op.batch_alter_table("service", schema=None) as batch_op:
        batch_op.add_column(sa.Column("local_port", sa.Integer(), nullable=True))


def schema_downgrades() -> None:
    """schema downgrade migrations go here."""

    with op.batch_alter_table("service", schema=None) as batch_op:
        batch_op.drop_column("local_port")


def data_upgrades() -> None:
    """Add any optional data upgrade migrations here!"""


def data_downgrades() -> None:
    """Add any optional data downgrade migrations here!"""
