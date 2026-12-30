from collections.abc import Awaitable, Callable

from croniter import croniter
from pydantic_extra_types.cron import CronStr

from atleastonce.internal.domain.entities.route import RouteEntity
from atleastonce.internal.utils.pydantic import validate_method


class Router:
    """The router."""

    __slots__ = ("_name", "_routes")

    @validate_method
    def __init__(self, *, name: str) -> None:
        """Initialize the object."""
        self._name = name
        self._routes: dict[str, RouteEntity] = {}

    @property
    def name(self) -> str:
        """Return the name."""
        return self._name

    @property
    def routes(self) -> list[RouteEntity]:
        """Return the routes."""
        return list(self._routes.values())

    @validate_method
    def route[**P, R](  # noqa: PLR0913
        self,
        *,
        name: str,
        cron: str | None = None,
        fingerprint: str | None = None,
        mutex: str | None = None,
        on_all: bool | None = None,
        on_leader: bool | None = None,
        priority: int | None = None,
        semaphore: str | None = None,
    ) -> Callable[[Callable[P, Awaitable[R]]], Callable[P, Awaitable[R]]]:
        """Register the task."""
        if (cron is not None) and not croniter.is_valid(cron, strict=True):
            detail = f"cron='{cron}' is malformed"
            raise ValueError(detail)

        if on_all and on_leader:
            detail = "'on_all' and 'on_leader' are mutually exclusive"
            raise ValueError(detail)

        if (cron is None) and (
            (fingerprint is not None)
            or (mutex is not None)
            or (on_all is not None)
            or (on_leader is not None)
            or (priority is not None)
            or (semaphore is not None)
        ):
            detail = (
                "'fingerprint', 'mutex', 'on_all', 'on_leader', 'priority' and/or 'semaphore' are "
                "meant to be used with 'cron'"
            )
            raise ValueError(detail)

        cron = CronStr(cron) if cron else None
        on_all = bool(on_all)
        on_leader = bool(on_leader)
        priority = priority or 0

        @validate_method
        def decorator(task: Callable[P, Awaitable[R]], /) -> Callable[P, Awaitable[R]]:
            """Register the route."""
            if name in self._routes:
                detail = (
                    f"The router name='{self._name}' already has a route with the name='{name}'"
                )
                raise ValueError(detail)

            route = RouteEntity(
                name=name,
                task=task,
                fingerprint=fingerprint,
                on_all=on_all,
                on_leader=on_leader,
                cron=cron,
                mutex=mutex,
                priority=priority,
                semaphore=semaphore,
            )
            self._routes[name] = route
            return task

        return decorator
