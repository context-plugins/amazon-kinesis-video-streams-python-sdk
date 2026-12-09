from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .media_storage_configuration import MediaStorageConfiguration, MediaStorageConfigurationDict


class UpdateMediaStorageConfigurationRequest(SdkBaseModel):
    channel_arn: str = Field(alias="ChannelARN")
    """The Amazon Resource Name (ARN) of the channel."""

    media_storage_configuration: MediaStorageConfiguration = Field(alias="MediaStorageConfiguration")


class UpdateMediaStorageConfigurationRequestDict(TypedDict):
    channel_arn: str
    media_storage_configuration: MediaStorageConfigurationDict
