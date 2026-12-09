from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class JoinStorageSessionAsViewerRequest(SdkBaseModel):
    channel_arn: str = Field(alias="channelArn")
    """The Amazon Resource Name (ARN) of the signaling channel."""

    client_id: str = Field(alias="clientId")
    """The unique identifier for the sender client."""


class JoinStorageSessionAsViewerRequestDict(TypedDict):
    channel_arn: str
    client_id: str
