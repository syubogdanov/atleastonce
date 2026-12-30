from collections.abc import Awaitable, Callable
from typing import Any, Self

from pydantic import BaseModel, ConfigDict, computed_field, model_validator
from pydantic_extra_types.cron import CronStr


class Route(BaseModel):
    """The route."""

    name: str
    router: str
    func: Callable[..., Awaitable[Any]]

    broadcast: bool = False
    unicast: bool = False

    cron: CronStr | None = None
    mutex: str | None = None
    priority: int | None = None
    semaphore: str | None = None

    model_config = ConfigDict(
        from_attributes=True,
        frozen=True,
        validate_assignment=True,
        validate_default=True,
    )

    @computed_field  # type: ignore[prop-decorator]
    @property
    def anycast(self) -> bool:
        """Return whether the route is anycast."""
        return not self.broadcast and not self.unicast

    @model_validator(mode="after")
    def _validate(self) -> Self:
        """Validate the route."""
        if self.broadcast and self.unicast:
            detail = "'broadcast' and 'unicast' are mutually exclusive"
            raise ValueError(detail)

        return self
