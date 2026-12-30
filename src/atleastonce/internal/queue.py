from collections.abc import Iterable
from itertools import combinations, product

from atleastonce.internal.client import Client
from atleastonce.internal.router import Router
from atleastonce.internal.utils.pydantic import validate_method


class Queue:
    """The queue."""

    __slots__ = ("_backend", "_routes")

    @validate_method
    def __init__(self, client: Client, routers: Iterable[Router]) -> None:
        """Initialize the object."""
        routers = self._validate_routers(routers)

        self._backend = client.backend(unsafe=True)
        self._routes = {route.name: route for router in routers for route in router.routes}

    @classmethod
    def _validate_routers(cls, routers: Iterable[Router], /) -> list[Router]:
        """Validate the routers."""
        routers = list(routers)

        for first_router, second_router in combinations(routers, r=2):
            if first_router.name == second_router.name:
                detail = f"There are routers with the same name='{first_router.name}'"
                raise ValueError(detail)

            for first_route, second_route in product(first_router.routes, second_router.routes):
                if first_route.name == second_route.name:
                    detail = (
                        f"The routers name='{first_router.name}' and name='{second_router.name}'"
                        f" have routes with the same name='{first_route.name}'"
                    )
                    raise ValueError(detail)

        return routers
