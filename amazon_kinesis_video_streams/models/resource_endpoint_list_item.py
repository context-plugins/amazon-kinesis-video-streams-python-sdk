from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.protocol import ProtocolOrStr


class ResourceEndpointListItem(SdkBaseModel):
    protocol: Optional[ProtocolOrStr] = Field(default=UNSET, alias="Protocol")
    """The protocol of the signaling channel returned by the GetSignalingChannelEndpoint API."""

    resource_endpoint: Optional[str] = Field(default=UNSET, alias="ResourceEndpoint")
    """The endpoint of the signaling channel returned by the GetSignalingChannelEndpoint API."""


class ResourceEndpointListItemDict(TypedDict):
    protocol: NotRequired[ProtocolOrStr]
    resource_endpoint: NotRequired[str]
