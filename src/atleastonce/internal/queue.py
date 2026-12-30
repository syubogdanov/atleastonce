from collections.abc import Iterable

from atleastonce.internal.router import Router


class Queue:
    """The queue."""

    __slots__ = ()

    def __init__(self, routers: Iterable[Router], /) -> None:
        """Initialize the object."""
        raise NotImplementedError
