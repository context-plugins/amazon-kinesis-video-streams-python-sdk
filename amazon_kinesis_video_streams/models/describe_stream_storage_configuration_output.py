from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stream_storage_configuration import StreamStorageConfiguration, StreamStorageConfigurationDict


class DescribeStreamStorageConfigurationOutput(SdkBaseModel):
    stream_name: Optional[str] = Field(default=UNSET, alias="StreamName")
    """The name of the stream."""

    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamARN")
    """The Amazon Resource Name (ARN) of the stream."""

    stream_storage_configuration: Optional[StreamStorageConfiguration] = Field(
        default=UNSET, alias="StreamStorageConfiguration"
    )


class DescribeStreamStorageConfigurationOutputDict(TypedDict):
    stream_name: NotRequired[str]
    stream_arn: NotRequired[str]
    stream_storage_configuration: NotRequired[StreamStorageConfigurationDict]
