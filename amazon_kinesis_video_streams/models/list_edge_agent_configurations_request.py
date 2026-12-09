from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListEdgeAgentConfigurationsRequest(SdkBaseModel):
    hub_device_arn: str = Field(alias="HubDeviceArn")
    """The "Internet of Things (IoT) Thing" Arn of the edge agent."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of edge configurations to return in the response. The default is 5."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If you specify this parameter, when the result of a ListEdgeAgentConfigurations operation is truncated, the call
    returns the NextToken in the response. To get another batch of edge configurations, provide this token in your next
    request."""


class ListEdgeAgentConfigurationsRequestDict(TypedDict):
    hub_device_arn: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
