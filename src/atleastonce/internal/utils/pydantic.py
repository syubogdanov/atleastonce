from datetime import timedelta
from typing import Annotated

from pydantic import ConfigDict, Field, validate_call


validate_method = validate_call(config=ConfigDict(arbitrary_types_allowed=True))

NonNegativeTimedelta = Annotated[timedelta, Field(ge=timedelta())]
PositiveTimedelta = Annotated[timedelta, Field(gt=timedelta())]
