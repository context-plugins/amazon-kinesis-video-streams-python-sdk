from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .single_master_channel_endpoint_configuration import (
    SingleMasterChannelEndpointConfiguration,
    SingleMasterChannelEndpointConfigurationDict,
)


class GetSignalingChannelEndpointRequest(SdkBaseModel):
    channel_arn: str = Field(alias="ChannelARN")
    """The Amazon Resource Name (ARN) of the signalling channel for which you want to get an endpoint."""

    single_master_channel_endpoint_configuration: Optional[SingleMasterChannelEndpointConfiguration] = Field(
        default=UNSET, alias="SingleMasterChannelEndpointConfiguration"
    )


class GetSignalingChannelEndpointRequestDict(TypedDict):
    channel_arn: str
    single_master_channel_endpoint_configuration: NotRequired[SingleMasterChannelEndpointConfigurationDict]
