from typing import Any

from atleastonce.internal.backend import Backend
from atleastonce.internal.utils.pydantic import NonNegativeTimedelta, validate_method


class Client:
    """The client."""

    __slots__ = ("_backend",)

    @validate_method
    def __init__(self) -> None:
        """Initialize the object."""
        self._backend = Backend()

    @validate_method
    def backend(self, *, unsafe: bool = False) -> Backend:
        """Return the backend."""
        if not unsafe:
            detail = "The backend is available only with `unsafe=True`"
            raise ValueError(detail)

        return self._backend

    @validate_method
    def enqueue(  # noqa: PLR0913
        self,
        *,
        name: str,
        args: tuple[Any, ...] | None = None,
        kwargs: dict[str, Any] | None = None,
        delay: NonNegativeTimedelta | None = None,
        mutex: str | None = None,
        on_all: bool | None = None,
        on_leader: bool | None = None,
        priority: int | None = None,
        semaphore: str | None = None,
    ) -> None:
        """Enqueue the task."""
        raise NotImplementedError
