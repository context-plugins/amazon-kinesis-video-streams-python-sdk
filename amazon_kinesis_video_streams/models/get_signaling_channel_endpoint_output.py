from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_endpoint_list_item import ResourceEndpointListItem, ResourceEndpointListItemDict


class GetSignalingChannelEndpointOutput(SdkBaseModel):
    resource_endpoint_list: Optional[list[ResourceEndpointListItem]] = Field(
        default=UNSET, alias="ResourceEndpointList"
    )
    """A list of endpoints for the specified signaling channel."""


class GetSignalingChannelEndpointOutputDict(TypedDict):
    resource_endpoint_list: NotRequired[list[ResourceEndpointListItemDict]]
