from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_generation_configuration import ImageGenerationConfiguration, ImageGenerationConfigurationDict


class DescribeImageGenerationConfigurationOutput(SdkBaseModel):
    image_generation_configuration: Optional[ImageGenerationConfiguration] = Field(
        default=UNSET, alias="ImageGenerationConfiguration"
    )


class DescribeImageGenerationConfigurationOutputDict(TypedDict):
    image_generation_configuration: NotRequired[ImageGenerationConfigurationDict]
