from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stream_storage_configuration import StreamStorageConfiguration, StreamStorageConfigurationDict


class UpdateStreamStorageConfigurationRequest(SdkBaseModel):
    stream_name: Optional[str] = Field(default=UNSET, alias="StreamName")
    """The name of the stream for which you want to update the storage configuration."""

    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamARN")
    """The Amazon Resource Name (ARN) of the stream for which you want to update the storage configuration."""

    current_version: str = Field(alias="CurrentVersion")
    """The version of the stream whose storage configuration you want to change. To get the version, call either the
    DescribeStream or the ListStreams API."""

    stream_storage_configuration: StreamStorageConfiguration = Field(alias="StreamStorageConfiguration")


class UpdateStreamStorageConfigurationRequestDict(TypedDict):
    stream_name: NotRequired[str]
    stream_arn: NotRequired[str]
    current_version: str
    stream_storage_configuration: StreamStorageConfigurationDict
