from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Protocol(str, Enum):
    """The protocol of the signaling channel returned by the GetSignalingChannelEndpoint API."""

    WSS = "WSS"
    HTTPS = "HTTPS"
    WEBRTC = "WEBRTC"

    __str__ = str.__str__


ProtocolOrStr: TypeAlias = Annotated[Protocol | str, open_enum_validator(Protocol)]
