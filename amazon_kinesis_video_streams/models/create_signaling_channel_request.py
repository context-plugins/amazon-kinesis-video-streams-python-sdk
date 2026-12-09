from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.channel_type_create_signaling_channel_request import ChannelTypeCreateSignalingChannelRequestOrStr
from .single_master_configuration import SingleMasterConfiguration, SingleMasterConfigurationDict
from .tag_model import TagModel, TagModelDict


class CreateSignalingChannelRequest(SdkBaseModel):
    channel_name: str = Field(alias="ChannelName")
    """A name for the signaling channel that you are creating. It must be unique for each Amazon Web Services account
    and Amazon Web Services Region."""

    channel_type: Optional[ChannelTypeCreateSignalingChannelRequestOrStr] = Field(default=UNSET, alias="ChannelType")
    """A type of the signaling channel that you are creating. Currently, SINGLE_MASTER is the only supported channel
    type."""

    single_master_configuration: Optional[SingleMasterConfiguration] = Field(
        default=UNSET, alias="SingleMasterConfiguration"
    )
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A set of tags (key-value pairs) that you want to associate with this channel."""


class CreateSignalingChannelRequestDict(TypedDict):
    channel_name: str
    channel_type: NotRequired[ChannelTypeCreateSignalingChannelRequestOrStr]
    single_master_configuration: NotRequired[SingleMasterConfigurationDict]
    tags: NotRequired[list[TagModelDict]]
