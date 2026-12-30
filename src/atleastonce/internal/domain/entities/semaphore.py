from pydantic import BaseModel, ConfigDict, PositiveInt


class SemaphoreEntity(BaseModel):
    """The semaphore."""

    name: str
    concurrency: PositiveInt

    model_config = ConfigDict(
        from_attributes=True,
        frozen=True,
        validate_assignment=True,
        validate_default=True,
    )
