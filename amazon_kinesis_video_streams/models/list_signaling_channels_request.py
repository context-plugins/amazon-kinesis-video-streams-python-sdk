from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .channel_name_condition import ChannelNameCondition, ChannelNameConditionDict


class ListSignalingChannelsRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of channels to return in the response. The default is 500."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If you specify this parameter, when the result of a ListSignalingChannels operation is truncated, the call
    returns the NextToken in the response. To get another batch of channels, provide this token in your next request."""

    channel_name_condition: Optional[ChannelNameCondition] = Field(default=UNSET, alias="ChannelNameCondition")


class ListSignalingChannelsRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    channel_name_condition: NotRequired[ChannelNameConditionDict]
