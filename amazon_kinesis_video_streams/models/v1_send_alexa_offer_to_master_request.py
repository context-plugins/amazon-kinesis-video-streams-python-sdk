from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class V1SendAlexaOfferToMasterRequest(SdkBaseModel):
    channel_arn: str = Field(alias="ChannelARN")
    """The ARN of the signaling channel by which Alexa and the master peer communicate."""

    sender_client_id: str = Field(alias="SenderClientId")
    """The unique identifier for the sender client."""

    message_payload: str = Field(alias="MessagePayload")
    """The base64-encoded SDP offer content."""


class V1SendAlexaOfferToMasterRequestDict(TypedDict):
    channel_arn: str
    sender_client_id: str
    message_payload: str
