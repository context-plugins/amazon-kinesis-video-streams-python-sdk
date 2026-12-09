from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeMediaStorageConfigurationRequest(SdkBaseModel):
    channel_name: Optional[str] = Field(default=UNSET, alias="ChannelName")
    """The name of the channel."""

    channel_arn: Optional[str] = Field(default=UNSET, alias="ChannelARN")
    """The Amazon Resource Name (ARN) of the channel."""


class DescribeMediaStorageConfigurationRequestDict(TypedDict):
    channel_name: NotRequired[str]
    channel_arn: NotRequired[str]
