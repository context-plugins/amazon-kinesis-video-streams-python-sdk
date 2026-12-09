from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ImageGenerationDestinationConfig(SdkBaseModel):
    uri: str = Field(alias="Uri")
    """The Uniform Resource Identifier (URI) that identifies where the images will be delivered."""

    destination_region: str = Field(alias="DestinationRegion")
    """The Amazon Web Services Region of the S3 bucket where images will be delivered. This DestinationRegion must match
    the Region where the stream is located."""


class ImageGenerationDestinationConfigDict(TypedDict):
    uri: str
    destination_region: str
