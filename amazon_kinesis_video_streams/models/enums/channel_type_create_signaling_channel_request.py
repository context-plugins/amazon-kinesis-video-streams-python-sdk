from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelTypeCreateSignalingChannelRequest(str, Enum):
    """A type of the signaling channel that you are creating. Currently, SINGLE_MASTER is the only supported channel
    type."""

    SINGLE_MASTER = "SINGLE_MASTER"
    FULL_MESH = "FULL_MESH"

    __str__ = str.__str__


ChannelTypeCreateSignalingChannelRequestOrStr: TypeAlias = Annotated[
    ChannelTypeCreateSignalingChannelRequest | str, open_enum_validator(ChannelTypeCreateSignalingChannelRequest)
]
