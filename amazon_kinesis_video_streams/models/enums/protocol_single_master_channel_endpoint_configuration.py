from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolSingleMasterChannelEndpointConfiguration(str, Enum):
    WSS = "WSS"
    HTTPS = "HTTPS"
    WEBRTC = "WEBRTC"

    __str__ = str.__str__


ProtocolSingleMasterChannelEndpointConfigurationOrStr: TypeAlias = Annotated[
    ProtocolSingleMasterChannelEndpointConfiguration | str,
    open_enum_validator(ProtocolSingleMasterChannelEndpointConfiguration),
]
