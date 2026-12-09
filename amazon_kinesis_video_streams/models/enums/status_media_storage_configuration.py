from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusMediaStorageConfiguration(str, Enum):
    """The status of the media storage configuration."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusMediaStorageConfigurationOrStr: TypeAlias = Annotated[
    StatusMediaStorageConfiguration | str, open_enum_validator(StatusMediaStorageConfiguration)
]
