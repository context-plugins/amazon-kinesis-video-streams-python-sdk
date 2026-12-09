from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeSignalingChannelRequest(SdkBaseModel):
    channel_name: Optional[str] = Field(default=UNSET, alias="ChannelName")
    """The name of the signaling channel that you want to describe."""

    channel_arn: Optional[str] = Field(default=UNSET, alias="ChannelARN")
    """The ARN of the signaling channel that you want to describe."""


class DescribeSignalingChannelRequestDict(TypedDict):
    channel_name: NotRequired[str]
    channel_arn: NotRequired[str]
