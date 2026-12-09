from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StrategyOnFullSize(str, Enum):
    """The strategy to perform when a stream’s MaxLocalMediaSizeInMB limit is reached."""

    DELETE_OLDEST_MEDIA = "DELETE_OLDEST_MEDIA"
    DENY_NEW_MEDIA = "DENY_NEW_MEDIA"

    __str__ = str.__str__


StrategyOnFullSizeOrStr: TypeAlias = Annotated[StrategyOnFullSize | str, open_enum_validator(StrategyOnFullSize)]
