from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.channel_status import ChannelStatusOrStr
from .enums.channel_type import ChannelTypeOrStr
from .single_master_configuration import SingleMasterConfiguration, SingleMasterConfigurationDict


class ChannelInfo(SdkBaseModel):
    channel_name: Optional[str] = Field(default=UNSET, alias="ChannelName")
    """The name of the signaling channel."""

    channel_arn: Optional[str] = Field(default=UNSET, alias="ChannelARN")
    """The Amazon Resource Name (ARN) of the signaling channel."""

    channel_type: Optional[ChannelTypeOrStr] = Field(default=UNSET, alias="ChannelType")
    """The type of the signaling channel."""

    channel_status: Optional[ChannelStatusOrStr] = Field(default=UNSET, alias="ChannelStatus")
    """Current status of the signaling channel."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time at which the signaling channel was created."""

    single_master_configuration: Optional[SingleMasterConfiguration] = Field(
        default=UNSET, alias="SingleMasterConfiguration"
    )
    version: Optional[str] = Field(default=UNSET, alias="Version")
    """The current version of the signaling channel."""


class ChannelInfoDict(TypedDict):
    channel_name: NotRequired[str]
    channel_arn: NotRequired[str]
    channel_type: NotRequired[ChannelTypeOrStr]
    channel_status: NotRequired[ChannelStatusOrStr]
    creation_time: NotRequired[RFC3339DateTime]
    single_master_configuration: NotRequired[SingleMasterConfigurationDict]
    version: NotRequired[str]
