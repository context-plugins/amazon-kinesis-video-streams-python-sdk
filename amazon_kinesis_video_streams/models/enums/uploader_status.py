from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UploaderStatus(str, Enum):
    """The status of the latest uploader job."""

    SUCCESS = "SUCCESS"
    USER_ERROR = "USER_ERROR"
    SYSTEM_ERROR = "SYSTEM_ERROR"

    __str__ = str.__str__


UploaderStatusOrStr: TypeAlias = Annotated[UploaderStatus | str, open_enum_validator(UploaderStatus)]
