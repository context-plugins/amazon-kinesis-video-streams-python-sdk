from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .media_storage_configuration import MediaStorageConfiguration, MediaStorageConfigurationDict


class DescribeMediaStorageConfigurationOutput(SdkBaseModel):
    media_storage_configuration: Optional[MediaStorageConfiguration] = Field(
        default=UNSET, alias="MediaStorageConfiguration"
    )


class DescribeMediaStorageConfigurationOutputDict(TypedDict):
    media_storage_configuration: NotRequired[MediaStorageConfigurationDict]
