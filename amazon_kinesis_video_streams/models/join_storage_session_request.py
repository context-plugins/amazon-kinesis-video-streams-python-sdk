from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class JoinStorageSessionRequest(SdkBaseModel):
    channel_arn: str = Field(alias="channelArn")
    """The Amazon Resource Name (ARN) of the signaling channel."""


class JoinStorageSessionRequestDict(TypedDict):
    channel_arn: str
