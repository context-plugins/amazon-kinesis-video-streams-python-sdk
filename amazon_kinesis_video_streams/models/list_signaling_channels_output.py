from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .channel_info import ChannelInfo, ChannelInfoDict


class ListSignalingChannelsOutput(SdkBaseModel):
    channel_info_list: Optional[list[ChannelInfo]] = Field(default=UNSET, alias="ChannelInfoList")
    """An array of ChannelInfo objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the response is truncated, the call returns this element with a token. To get the next batch of streams, use
    this token in your next request."""


class ListSignalingChannelsOutputDict(TypedDict):
    channel_info_list: NotRequired[list[ChannelInfoDict]]
    next_token: NotRequired[str]
