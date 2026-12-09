from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_media_storage_configuration import StatusMediaStorageConfigurationOrStr


class MediaStorageConfiguration(SdkBaseModel):
    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamARN")
    """The Amazon Resource Name (ARN) of the stream."""

    status: StatusMediaStorageConfigurationOrStr = Field(alias="Status")
    """The status of the media storage configuration."""


class MediaStorageConfigurationDict(TypedDict):
    stream_arn: NotRequired[str]
    status: StatusMediaStorageConfigurationOrStr
