from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelType(str, Enum):
    """The type of the signaling channel."""

    SINGLE_MASTER = "SINGLE_MASTER"
    FULL_MESH = "FULL_MESH"

    __str__ = str.__str__


ChannelTypeOrStr: TypeAlias = Annotated[ChannelType | str, open_enum_validator(ChannelType)]
