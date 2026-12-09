from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.service import ServiceOrStr


class V1GetIceServerConfigRequest(SdkBaseModel):
    channel_arn: str = Field(alias="ChannelARN")
    """The ARN of the signaling channel to be used for the peer-to-peer connection between configured peers."""

    client_id: Optional[str] = Field(default=UNSET, alias="ClientId")
    """Unique identifier for the viewer. Must be unique within the signaling channel."""

    service: Optional[ServiceOrStr] = Field(default=UNSET, alias="Service")
    """Specifies the desired service. Currently, TURN is the only valid value."""

    username: Optional[str] = Field(default=UNSET, alias="Username")
    """An optional user ID to be associated with the credentials."""


class V1GetIceServerConfigRequestDict(TypedDict):
    channel_arn: str
    client_id: NotRequired[str]
    service: NotRequired[ServiceOrStr]
    username: NotRequired[str]
