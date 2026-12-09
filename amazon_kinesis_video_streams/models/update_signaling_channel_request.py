from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .single_master_configuration import SingleMasterConfiguration, SingleMasterConfigurationDict


class UpdateSignalingChannelRequest(SdkBaseModel):
    channel_arn: str = Field(alias="ChannelARN")
    """The Amazon Resource Name (ARN) of the signaling channel that you want to update."""

    current_version: str = Field(alias="CurrentVersion")
    """The current version of the signaling channel that you want to update."""

    single_master_configuration: Optional[SingleMasterConfiguration] = Field(
        default=UNSET, alias="SingleMasterConfiguration"
    )


class UpdateSignalingChannelRequestDict(TypedDict):
    channel_arn: str
    current_version: str
    single_master_configuration: NotRequired[SingleMasterConfigurationDict]
