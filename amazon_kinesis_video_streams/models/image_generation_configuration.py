from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.format import FormatOrStr
from .enums.image_selector_type import ImageSelectorTypeOrStr
from .enums.status import StatusOrStr
from .image_generation_destination_config import ImageGenerationDestinationConfig, ImageGenerationDestinationConfigDict


class ImageGenerationConfiguration(SdkBaseModel):
    status: StatusOrStr = Field(alias="Status")
    """Indicates whether the ContinuousImageGenerationConfigurations API is enabled or disabled."""

    image_selector_type: ImageSelectorTypeOrStr = Field(alias="ImageSelectorType")
    """The origin of the Server or Producer timestamps to use to generate the images."""

    destination_config: ImageGenerationDestinationConfig = Field(alias="DestinationConfig")
    sampling_interval: int = Field(alias="SamplingInterval")
    """The time interval in milliseconds (ms) at which the images need to be generated from the stream. The minimum
    value that can be provided is 200 ms. If the timestamp range is less than the sampling interval, the Image from the
    StartTimestamp will be returned if available."""

    format: FormatOrStr = Field(alias="Format")
    """The accepted image format."""

    format_config: Optional[dict[str, str]] = Field(default=UNSET, alias="FormatConfig")
    """The list of a key-value pair structure that contains extra parameters that can be applied when the image is
    generated. The FormatConfig key is the JPEGQuality, which indicates the JPEG quality key to be used to generate the
    image. The FormatConfig value accepts ints from 1 to 100. If the value is 1, the image will be generated with less
    quality and the best compression. If the value is 100, the image will be generated with the best quality and less
    compression. If no value is provided, the default value of the JPEGQuality key will be set to 80."""

    width_pixels: Optional[int] = Field(default=UNSET, alias="WidthPixels")
    """The width of the output image that is used in conjunction with the HeightPixels parameter. When both WidthPixels
    and HeightPixels parameters are provided, the image will be stretched to fit the specified aspect ratio. If only the
    WidthPixels parameter is provided, its original aspect ratio will be used to calculate the HeightPixels ratio. If
    neither parameter is provided, the original image size will be returned."""

    height_pixels: Optional[int] = Field(default=UNSET, alias="HeightPixels")
    """The height of the output image that is used in conjunction with the WidthPixels parameter. When both HeightPixels
    and WidthPixels parameters are provided, the image will be stretched to fit the specified aspect ratio. If only the
    HeightPixels parameter is provided, its original aspect ratio will be used to calculate the WidthPixels ratio. If
    neither parameter is provided, the original image size will be returned."""


class ImageGenerationConfigurationDict(TypedDict):
    status: StatusOrStr
    image_selector_type: ImageSelectorTypeOrStr
    destination_config: ImageGenerationDestinationConfigDict
    sampling_interval: int
    format: FormatOrStr
    format_config: NotRequired[dict[str, str]]
    width_pixels: NotRequired[int]
    height_pixels: NotRequired[int]
