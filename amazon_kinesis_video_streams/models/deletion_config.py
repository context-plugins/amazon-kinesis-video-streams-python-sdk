from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .local_size_config import LocalSizeConfig, LocalSizeConfigDict


class DeletionConfig(SdkBaseModel):
    edge_retention_in_hours: Optional[int] = Field(default=UNSET, alias="EdgeRetentionInHours")
    """The number of hours that you want to retain the data in the stream on the Edge Agent. The default value of the
    retention time is 720 hours, which translates to 30 days."""

    local_size_config: Optional[LocalSizeConfig] = Field(default=UNSET, alias="LocalSizeConfig")
    delete_after_upload: Optional[bool] = Field(default=UNSET, alias="DeleteAfterUpload")
    """The boolean value used to indicate whether or not you want to mark the media for deletion, once it has been
    uploaded to the Kinesis Video Stream cloud. The media files can be deleted if any of the deletion configuration
    values are set to true, such as when the limit for the EdgeRetentionInHours, or the MaxLocalMediaSizeInMB, has been
    reached. Since the default value is set to true, configure the uploader schedule such that the media files are not
    being deleted before they are initially uploaded to the Amazon Web Services cloud."""


class DeletionConfigDict(TypedDict):
    edge_retention_in_hours: NotRequired[int]
    local_size_config: NotRequired[LocalSizeConfigDict]
    delete_after_upload: NotRequired[bool]
