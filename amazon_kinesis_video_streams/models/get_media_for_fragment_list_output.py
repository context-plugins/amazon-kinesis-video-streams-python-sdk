from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetMediaForFragmentListOutput(SdkBaseModel):
    content_type: Optional[str] = Field(default=UNSET, alias="ContentType")
    """The content type of the requested media."""

    payload: Optional[str] = Field(default=UNSET, alias="Payload")
    """The payload that Kinesis Video Streams returns is a sequence of chunks from the specified stream. For information
    about the chunks, see PutMedia. The chunks that Kinesis Video Streams returns in the GetMediaForFragmentList call
    also include the following additional Matroska (MKV) tags: AWS_KINESISVIDEO_FRAGMENT_NUMBER - Fragment number
    returned in the chunk. AWS_KINESISVIDEO_SERVER_SIDE_TIMESTAMP - Server-side timestamp of the fragment.
    AWS_KINESISVIDEO_PRODUCER_SIDE_TIMESTAMP - Producer-side timestamp of the fragment. The following tags will be
    included if an exception occurs: AWS_KINESISVIDE"""


class GetMediaForFragmentListOutputDict(TypedDict):
    content_type: NotRequired[str]
    payload: NotRequired[str]
