from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import Boolean, Integer, String

from atleastonce.internal.adapters.postgres.models.base import Base


class RouteModel(Base):
    """The route persisted in PostgreSQL."""

    __tablename__ = "routes"

    name: Mapped[str] = mapped_column(String(), primary_key=True)
    cron: Mapped[str | None] = mapped_column(String(511), nullable=True)
    fingerprint: Mapped[str | None] = mapped_column(String(), nullable=True)
    mutex: Mapped[str | None] = mapped_column(String(), nullable=True)
    on_all: Mapped[bool] = mapped_column(Boolean())
    on_leader: Mapped[bool] = mapped_column(Boolean())
    priority: Mapped[int] = mapped_column(Integer())
    semaphore: Mapped[str | None] = mapped_column(String(), nullable=True)
