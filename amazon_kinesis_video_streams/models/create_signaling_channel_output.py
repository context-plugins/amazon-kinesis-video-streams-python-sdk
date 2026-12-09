from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateSignalingChannelOutput(SdkBaseModel):
    channel_arn: Optional[str] = Field(default=UNSET, alias="ChannelARN")
    """The Amazon Resource Name (ARN) of the created channel."""


class CreateSignalingChannelOutputDict(TypedDict):
    channel_arn: NotRequired[str]
