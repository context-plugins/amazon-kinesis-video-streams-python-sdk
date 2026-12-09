from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.protocol_single_master_channel_endpoint_configuration import (
    ProtocolSingleMasterChannelEndpointConfigurationOrStr,
)
from .enums.role import RoleOrStr


class SingleMasterChannelEndpointConfiguration(SdkBaseModel):
    protocols: Optional[list[ProtocolSingleMasterChannelEndpointConfigurationOrStr]] = Field(
        default=UNSET, alias="Protocols"
    )
    """This property is used to determine the nature of communication over this SINGLE_MASTER signaling channel. If WSS
    is specified, this API returns a websocket endpoint. If HTTPS is specified, this API returns an HTTPS endpoint."""

    role: Optional[RoleOrStr] = Field(default=UNSET, alias="Role")
    """This property is used to determine messaging permissions in this SINGLE_MASTER signaling channel. If MASTER is
    specified, this API returns an endpoint that a client can use to receive offers from and send answers to any of the
    viewers on this signaling channel. If VIEWER is specified, this API returns an endpoint that a client can use only
    to send offers to another MASTER client on this signaling channel."""


class SingleMasterChannelEndpointConfigurationDict(TypedDict):
    protocols: NotRequired[list[ProtocolSingleMasterChannelEndpointConfigurationOrStr]]
    role: NotRequired[RoleOrStr]
