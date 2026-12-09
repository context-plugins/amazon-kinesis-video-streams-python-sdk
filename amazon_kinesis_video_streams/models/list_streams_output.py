from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stream_info import StreamInfo, StreamInfoDict


class ListStreamsOutput(SdkBaseModel):
    stream_info_list: Optional[list[StreamInfo]] = Field(default=UNSET, alias="StreamInfoList")
    """An array of StreamInfo objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the response is truncated, the call returns this element with a token. To get the next batch of streams, use
    this token in your next request."""


class ListStreamsOutputDict(TypedDict):
    stream_info_list: NotRequired[list[StreamInfoDict]]
    next_token: NotRequired[str]
