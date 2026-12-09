from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelStatus(str, Enum):
    """Current status of the signaling channel."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    UPDATING = "UPDATING"
    DELETING = "DELETING"

    __str__ = str.__str__


ChannelStatusOrStr: TypeAlias = Annotated[ChannelStatus | str, open_enum_validator(ChannelStatus)]
