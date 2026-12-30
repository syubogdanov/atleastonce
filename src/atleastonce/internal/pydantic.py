from pydantic import ConfigDict, validate_call


validate_method = validate_call(config=ConfigDict(arbitrary_types_allowed=True))
