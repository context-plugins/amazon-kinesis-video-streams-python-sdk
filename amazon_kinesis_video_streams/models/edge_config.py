from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deletion_config import DeletionConfig, DeletionConfigDict
from .recorder_config import RecorderConfig, RecorderConfigDict
from .uploader_config import UploaderConfig, UploaderConfigDict


class EdgeConfig(SdkBaseModel):
    hub_device_arn: str = Field(alias="HubDeviceArn")
    """The "Internet of Things (IoT) Thing" Arn of the stream."""

    recorder_config: RecorderConfig = Field(alias="RecorderConfig")
    uploader_config: Optional[UploaderConfig] = Field(default=UNSET, alias="UploaderConfig")
    deletion_config: Optional[DeletionConfig] = Field(default=UNSET, alias="DeletionConfig")


class EdgeConfigDict(TypedDict):
    hub_device_arn: str
    recorder_config: RecorderConfigDict
    uploader_config: NotRequired[UploaderConfigDict]
    deletion_config: NotRequired[DeletionConfigDict]
