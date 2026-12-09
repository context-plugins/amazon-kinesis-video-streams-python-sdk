from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusNotificationConfiguration(str, Enum):
    """Indicates if a notification configuration is enabled or disabled."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusNotificationConfigurationOrStr: TypeAlias = Annotated[
    StatusNotificationConfiguration | str, open_enum_validator(StatusNotificationConfiguration)
]
