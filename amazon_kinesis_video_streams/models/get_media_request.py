from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .start_selector import StartSelector, StartSelectorDict


class GetMediaRequest(SdkBaseModel):
    stream_name: Optional[str] = Field(default=UNSET, alias="StreamName")
    """The Kinesis video stream name from where you want to get the media content. If you don't specify the streamName,
    you must specify the streamARN."""

    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamARN")
    """The ARN of the stream from where you want to get the media content. If you don't specify the streamARN, you must
    specify the streamName."""

    start_selector: StartSelector = Field(alias="StartSelector")


class GetMediaRequestDict(TypedDict):
    stream_name: NotRequired[str]
    stream_arn: NotRequired[str]
    start_selector: StartSelectorDict
