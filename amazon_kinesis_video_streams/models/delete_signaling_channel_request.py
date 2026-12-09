from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteSignalingChannelRequest(SdkBaseModel):
    channel_arn: str = Field(alias="ChannelARN")
    """The Amazon Resource Name (ARN) of the signaling channel that you want to delete."""

    current_version: Optional[str] = Field(default=UNSET, alias="CurrentVersion")
    """The current version of the signaling channel that you want to delete. You can obtain the current version by
    invoking the DescribeSignalingChannel or ListSignalingChannels API operations."""


class DeleteSignalingChannelRequestDict(TypedDict):
    channel_arn: str
    current_version: NotRequired[str]
