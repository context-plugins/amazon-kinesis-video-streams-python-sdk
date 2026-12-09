from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.format_get_images_request import FormatGetImagesRequestOrStr
from .enums.image_selector_type import ImageSelectorTypeOrStr


class GetImagesRequest(SdkBaseModel):
    stream_name: Optional[str] = Field(default=UNSET, alias="StreamName")
    """The name of the stream from which to retrieve the images. You must specify either the StreamName or the
    StreamARN."""

    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamARN")
    """The Amazon Resource Name (ARN) of the stream from which to retrieve the images. You must specify either the
    StreamName or the StreamARN."""

    image_selector_type: ImageSelectorTypeOrStr = Field(alias="ImageSelectorType")
    """The origin of the Server or Producer timestamps to use to generate the images."""

    start_timestamp: RFC3339DateTime = Field(alias="StartTimestamp")
    """The starting point from which the images should be generated. This StartTimestamp must be within an inclusive
    range of timestamps for an image to be returned."""

    end_timestamp: RFC3339DateTime = Field(alias="EndTimestamp")
    """The end timestamp for the range of images to be generated. If the time range between StartTimestamp and
    EndTimestamp is more than 300 seconds above StartTimestamp, you will receive an IllegalArgumentException."""

    sampling_interval: Optional[int] = Field(default=UNSET, alias="SamplingInterval")
    """The time interval in milliseconds (ms) at which the images need to be generated from the stream. The minimum
    value that can be provided is 200 ms (5 images per second). If the timestamp range is less than the sampling
    interval, the image from the startTimestamp will be returned if available."""

    format: FormatGetImagesRequestOrStr = Field(alias="Format")
    """The format that will be used to encode the image."""

    format_config: Optional[dict[str, str]] = Field(default=UNSET, alias="FormatConfig")
    """The list of a key-value pair structure that contains extra parameters that can be applied when the image is
    generated. The FormatConfig key is the JPEGQuality, which indicates the JPEG quality key to be used to generate the
    image. The FormatConfig value accepts ints from 1 to 100. If the value is 1, the image will be generated with less
    quality and the best compression. If the value is 100, the image will be generated with the best quality and less
    compression. If no value is provided, the default value of the JPEGQuality key will be set to 80."""

    width_pixels: Optional[int] = Field(default=UNSET, alias="WidthPixels")
    """The width of the output image that is used in conjunction with the HeightPixels parameter. When both WidthPixels
    and HeightPixels parameters are provided, the image will be stretched to fit the specified aspect ratio. If only the
    WidthPixels parameter is provided or if only the HeightPixels is provided, a ValidationException will be thrown. If
    neither parameter is provided, the original image size from the stream will be returned."""

    height_pixels: Optional[int] = Field(default=UNSET, alias="HeightPixels")
    """The height of the output image that is used in conjunction with the WidthPixels parameter. When both HeightPixels
    and WidthPixels parameters are provided, the image will be stretched to fit the specified aspect ratio. If only the
    HeightPixels parameter is provided, its original aspect ratio will be used to calculate the WidthPixels ratio. If
    neither parameter is provided, the original image size will be returned."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of images to be returned by the API. The default limit is 25 images per API response.
    Providing a MaxResults greater than this value will result in a page size of 25. Any additional results will be
    paginated."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that specifies where to start paginating the next set of Images. This is the GetImages:NextToken from a
    previously truncated response."""


class GetImagesRequestDict(TypedDict):
    stream_name: NotRequired[str]
    stream_arn: NotRequired[str]
    image_selector_type: ImageSelectorTypeOrStr
    start_timestamp: RFC3339DateTime
    end_timestamp: RFC3339DateTime
    sampling_interval: NotRequired[int]
    format: FormatGetImagesRequestOrStr
    format_config: NotRequired[dict[str, str]]
    width_pixels: NotRequired[int]
    height_pixels: NotRequired[int]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
