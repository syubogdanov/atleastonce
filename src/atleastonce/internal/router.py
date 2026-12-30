from collections.abc import Awaitable, Callable
from datetime import timedelta


class Router:
    """The router."""

    __slots__ = ()

    def __init__(self) -> None:
        """Initialize the object."""
        raise NotImplementedError

    def anycast[**P, R](
        self,
        *,
        name: str,
        cron: str | None = None,
        priority: int | None = None,
        timeout: timedelta | None = None,
    ) -> Callable[[Callable[P, Awaitable[R]]], Callable[P, Awaitable[R]]]:
        """Register the task."""
        raise NotImplementedError

    def broadcast[**P, R](
        self,
        *,
        name: str,
        cron: str | None = None,
        priority: int | None = None,
        timeout: timedelta | None = None,
    ) -> Callable[[Callable[P, Awaitable[R]]], Callable[P, Awaitable[R]]]:
        """Register the task."""
        raise NotImplementedError

    def unicast[**P, R](
        self,
        *,
        name: str,
        cron: str | None = None,
        priority: int | None = None,
        timeout: timedelta | None = None,
    ) -> Callable[[Callable[P, Awaitable[R]]], Callable[P, Awaitable[R]]]:
        """Register the task."""
        raise NotImplementedError
