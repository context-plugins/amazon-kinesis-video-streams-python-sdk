from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .channel_info import ChannelInfo, ChannelInfoDict


class DescribeSignalingChannelOutput(SdkBaseModel):
    channel_info: Optional[ChannelInfo] = Field(default=UNSET, alias="ChannelInfo")


class DescribeSignalingChannelOutputDict(TypedDict):
    channel_info: NotRequired[ChannelInfoDict]
