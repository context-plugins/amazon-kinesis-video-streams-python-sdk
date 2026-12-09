from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetMediaOutput(SdkBaseModel):
    content_type: Optional[str] = Field(default=UNSET, alias="ContentType")
    """The content type of the requested media."""

    payload: Optional[str] = Field(default=UNSET, alias="Payload")
    """The payload Kinesis Video Streams returns is a sequence of chunks from the specified stream. For information
    about the chunks, see . The chunks that Kinesis Video Streams returns in the GetMedia call also include the
    following additional Matroska (MKV) tags: AWS_KINESISVIDEO_CONTINUATION_TOKEN (UTF-8 string) - In the event your
    GetMedia call terminates, you can use this continuation token in your next request to get the next chunk where the
    last request terminated. AWS_KINESISVIDEO_MILLIS_BEHIND_NOW (UTF-8 string) - Client applications can use this tag
    value to determine how far behind the chu"""


class GetMediaOutputDict(TypedDict):
    content_type: NotRequired[str]
    payload: NotRequired[str]
