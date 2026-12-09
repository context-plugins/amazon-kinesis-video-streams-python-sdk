from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetClipOutput(SdkBaseModel):
    content_type: Optional[str] = Field(default=UNSET, alias="ContentType")
    """The content type of the media in the requested clip."""

    payload: Optional[str] = Field(default=UNSET, alias="Payload")
    """Traditional MP4 file that contains the media clip from the specified video stream. The output will contain the
    first 100 MB or the first 200 fragments from the specified start timestamp. For more information, see Kinesis Video
    Streams Limits."""


class GetClipOutputDict(TypedDict):
    content_type: NotRequired[str]
    payload: NotRequired[str]
