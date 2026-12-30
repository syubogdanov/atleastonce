from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import Integer, String

from atleastonce.internal.adapters.postgres.models.base import BaseModel


class SemaphoreModel(BaseModel):
    """The semaphore model."""

    __tablename__ = "semaphores"

    name: Mapped[str] = mapped_column(String(), primary_key=True)
    concurrency: Mapped[int] = mapped_column(Integer())
