from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_generation_configuration import ImageGenerationConfiguration, ImageGenerationConfigurationDict


class UpdateImageGenerationConfigurationRequest(SdkBaseModel):
    stream_name: Optional[str] = Field(default=UNSET, alias="StreamName")
    """The name of the stream from which to update the image generation configuration. You must specify either the
    StreamName or the StreamARN."""

    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamARN")
    """The Amazon Resource Name (ARN) of the Kinesis video stream from where you want to update the image generation
    configuration. You must specify either the StreamName or the StreamARN."""

    image_generation_configuration: Optional[ImageGenerationConfiguration] = Field(
        default=UNSET, alias="ImageGenerationConfiguration"
    )


class UpdateImageGenerationConfigurationRequestDict(TypedDict):
    stream_name: NotRequired[str]
    stream_arn: NotRequired[str]
    image_generation_configuration: NotRequired[ImageGenerationConfigurationDict]
