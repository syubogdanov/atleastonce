from collections.abc import Awaitable, Callable

from croniter import croniter
from pydantic_extra_types.cron import CronStr

from atleastonce.internal.pydantic import validate_method
from atleastonce.internal.route import Route


class Router:
    """The router."""

    __slots__ = ("_name", "_routes")

    @validate_method
    def __init__(self, *, name: str) -> None:
        """Initialize the object."""
        self._name = name
        self._routes: dict[str, Route] = {}

    @property
    def name(self) -> str:
        """Return the name."""
        return self._name

    @property
    def routes(self) -> list[Route]:
        """Return the routes."""
        return list(self._routes.values())

    @validate_method
    def anycast[**P, R](
        self,
        *,
        name: str,
        cron: str | None = None,
        mutex: str | None = None,
        priority: int | None = None,
        semaphore: str | None = None,
    ) -> Callable[[Callable[P, Awaitable[R]]], Callable[P, Awaitable[R]]]:
        """Register an anycast task."""
        self._validate(name=name, cron=cron, mutex=mutex, priority=priority, semaphore=semaphore)

        cron = CronStr(cron) if cron else None

        @validate_method
        def decorator(func: Callable[P, Awaitable[R]], /) -> Callable[P, Awaitable[R]]:
            """Register the route."""
            route = Route(
                name=name,
                router=self._name,
                func=func,
                cron=cron,
                mutex=mutex,
                priority=priority,
                semaphore=semaphore,
            )
            self._routes[name] = route
            return func

        return decorator

    @validate_method
    def broadcast[**P, R](
        self,
        *,
        name: str,
        cron: str | None = None,
        mutex: str | None = None,
        priority: int | None = None,
        semaphore: str | None = None,
    ) -> Callable[[Callable[P, Awaitable[R]]], Callable[P, Awaitable[R]]]:
        """Register a broadcast task."""
        self._validate(name=name, cron=cron, mutex=mutex, priority=priority, semaphore=semaphore)

        cron = CronStr(cron) if cron else None

        @validate_method
        def decorator(func: Callable[P, Awaitable[R]], /) -> Callable[P, Awaitable[R]]:
            """Register the route."""
            route = Route(
                name=name,
                router=self._name,
                func=func,
                broadcast=True,
                cron=cron,
                mutex=mutex,
                priority=priority,
                semaphore=semaphore,
            )
            self._routes[name] = route
            return func

        return decorator

    @validate_method
    def unicast[**P, R](
        self,
        *,
        name: str,
        cron: str | None = None,
        mutex: str | None = None,
        priority: int | None = None,
        semaphore: str | None = None,
    ) -> Callable[[Callable[P, Awaitable[R]]], Callable[P, Awaitable[R]]]:
        """Register a unicast task."""
        self._validate(name=name, cron=cron, mutex=mutex, priority=priority, semaphore=semaphore)

        cron = CronStr(cron) if cron else None

        @validate_method
        def decorator(func: Callable[P, Awaitable[R]], /) -> Callable[P, Awaitable[R]]:
            """Register the route."""
            route = Route(
                name=name,
                router=self._name,
                func=func,
                unicast=True,
                cron=cron,
                mutex=mutex,
                priority=priority,
                semaphore=semaphore,
            )
            self._routes[name] = route
            return func

        return decorator

    def _validate(
        self,
        *,
        name: str,
        cron: str | None = None,
        mutex: str | None = None,
        priority: int | None = None,
        semaphore: str | None = None,
    ) -> None:
        """Validate the route."""
        if (cron is not None) and (not croniter.is_valid(cron, strict=True)):
            detail = f"The cron='{cron}' is malformed"
            raise ValueError(detail)

        if (cron is None) and (
            (mutex is not None) or (priority is not None) or (semaphore is not None)
        ):
            detail = "'mutex', 'priority' and 'semaphore' are meant to be used with 'cron'"
            raise ValueError(detail)

        if name in self._routes:
            detail = f"The router name='{self._name}' already has a route with the name='{name}'"
            raise ValueError(detail)
