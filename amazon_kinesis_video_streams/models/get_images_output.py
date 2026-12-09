from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image import Image, ImageDict


class GetImagesOutput(SdkBaseModel):
    images: Optional[list[Image]] = Field(default=UNSET, alias="Images")
    """The list of images generated from the video stream. If there is no media available for the given timestamp, the
    NO_MEDIA error will be listed in the output. If an error occurs while the image is being generated, the MEDIA_ERROR
    will be listed in the output as the cause of the missing image."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The encrypted token that was used in the request to get more images."""


class GetImagesOutputDict(TypedDict):
    images: NotRequired[list[ImageDict]]
    next_token: NotRequired[str]
