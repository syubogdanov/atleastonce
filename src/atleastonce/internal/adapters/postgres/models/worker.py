from datetime import datetime

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.schema import Index
from sqlalchemy.types import Boolean, DateTime, Integer, String

from atleastonce.internal.adapters.postgres.models.base import BaseModel


class WorkerModel(BaseModel):
    """The worker model."""

    __tablename__ = "workers"

    hostname: Mapped[str] = mapped_column(String(), primary_key=True)
    pid: Mapped[int] = mapped_column(Integer(), primary_key=True)
    leader: Mapped[bool] = mapped_column(Boolean())
    heartbeat: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    concurrency: Mapped[int] = mapped_column(Integer())

    __table_args__ = (
        Index(
            "ix_atleastonce_workers_leader", leader, unique=True, postgresql_where=leader.is_(True)
        ),
    )
