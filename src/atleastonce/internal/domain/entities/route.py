from collections.abc import Awaitable, Callable
from typing import Any, Self

from pydantic import BaseModel, ConfigDict, computed_field, model_validator
from pydantic_extra_types.cron import CronStr


class RouteEntity(BaseModel):
    """The route."""

    name: str
    task: Callable[..., Awaitable[Any]]

    cron: CronStr | None = None
    fingerprint: str | None = None
    mutex: str | None = None
    on_all: bool = False
    on_leader: bool = False
    priority: int = 0
    semaphore: str | None = None

    model_config = ConfigDict(
        from_attributes=True,
        frozen=True,
        validate_assignment=True,
        validate_default=True,
    )

    @computed_field  # type: ignore[prop-decorator]
    @property
    def on_any(self) -> bool:
        """Return whether the route may be executed on any node."""
        return not self.on_all and not self.on_leader

    @model_validator(mode="after")
    def _validate(self) -> Self:
        """Validate the route."""
        if self.on_all and self.on_leader:
            detail = "'on_all' and 'on_leader' are mutually exclusive"
            raise ValueError(detail)

        return self
