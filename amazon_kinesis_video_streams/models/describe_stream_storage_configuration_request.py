from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeStreamStorageConfigurationRequest(SdkBaseModel):
    stream_name: Optional[str] = Field(default=UNSET, alias="StreamName")
    """The name of the stream for which you want to retrieve the storage configuration."""

    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamARN")
    """The Amazon Resource Name (ARN) of the stream for which you want to retrieve the storage configuration."""


class DescribeStreamStorageConfigurationRequestDict(TypedDict):
    stream_name: NotRequired[str]
    stream_arn: NotRequired[str]
