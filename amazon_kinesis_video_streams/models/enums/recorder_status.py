from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RecorderStatus(str, Enum):
    """The status of the latest recorder job."""

    SUCCESS = "SUCCESS"
    USER_ERROR = "USER_ERROR"
    SYSTEM_ERROR = "SYSTEM_ERROR"

    __str__ = str.__str__


RecorderStatusOrStr: TypeAlias = Annotated[RecorderStatus | str, open_enum_validator(RecorderStatus)]
