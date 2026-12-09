from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.error import ErrorOrStr


class Image(SdkBaseModel):
    time_stamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="TimeStamp")
    """An attribute of the Image object that is used to extract an image from the video stream. This field is used to
    manage gaps on images or to better understand the pagination window."""

    error: Optional[ErrorOrStr] = Field(default=UNSET, alias="Error")
    """The error message shown when the image for the provided timestamp was not extracted due to a non-tryable error.
    An error will be returned if: There is no media that exists for the specified Timestamp. The media for the specified
    time does not allow an image to be extracted. In this case the media is audio only, or the incorrect media has been
    ingested."""

    image_content: Optional[str] = Field(default=UNSET, alias="ImageContent")
    """An attribute of the Image object that is Base64 encoded."""


class ImageDict(TypedDict):
    time_stamp: NotRequired[RFC3339DateTime]
    error: NotRequired[ErrorOrStr]
    image_content: NotRequired[str]
