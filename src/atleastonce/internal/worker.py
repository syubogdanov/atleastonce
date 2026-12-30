from pydantic import AwareDatetime, BaseModel, ConfigDict, PositiveInt


class Worker(BaseModel):
    """The worker."""

    hostname: str
    pid: int
    leader: bool
    heartbeat: AwareDatetime
    concurrency: PositiveInt

    model_config = ConfigDict(
        from_attributes=True,
        frozen=True,
        validate_assignment=True,
        validate_default=True,
    )
