from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateStreamRequest(SdkBaseModel):
    stream_name: Optional[str] = Field(default=UNSET, alias="StreamName")
    """The name of the stream whose metadata you want to update. The stream name is an identifier for the stream, and
    must be unique for each account and region."""

    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamARN")
    """The ARN of the stream whose metadata you want to update."""

    current_version: str = Field(alias="CurrentVersion")
    """The version of the stream whose metadata you want to update."""

    device_name: Optional[str] = Field(default=UNSET, alias="DeviceName")
    """The name of the device that is writing to the stream. In the current implementation, Kinesis Video Streams does
    not use this name."""

    media_type: Optional[str] = Field(default=UNSET, alias="MediaType")
    """The stream's media type. Use MediaType to specify the type of content that the stream contains to the consumers
    of the stream. For more information about media types, see Media Types. If you choose to specify the MediaType, see
    Naming Requirements. To play video on the console, you must specify the correct video type. For example, if the
    video in the stream is H.264, specify video/h264 as the MediaType."""


class UpdateStreamRequestDict(TypedDict):
    stream_name: NotRequired[str]
    stream_arn: NotRequired[str]
    current_version: str
    device_name: NotRequired[str]
    media_type: NotRequired[str]
