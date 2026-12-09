from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stream_info import StreamInfo, StreamInfoDict


class DescribeStreamOutput(SdkBaseModel):
    stream_info: Optional[StreamInfo] = Field(default=UNSET, alias="StreamInfo")


class DescribeStreamOutputDict(TypedDict):
    stream_info: NotRequired[StreamInfoDict]
