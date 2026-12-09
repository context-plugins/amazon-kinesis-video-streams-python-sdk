from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .edge_config import EdgeConfig, EdgeConfigDict
from .enums.sync_status_list_edge_agent_configurations_edge_config import (
    SyncStatusListEdgeAgentConfigurationsEdgeConfigOrStr,
)


class ListEdgeAgentConfigurationsEdgeConfig(SdkBaseModel):
    stream_name: Optional[str] = Field(default=UNSET, alias="StreamName")
    """The name of the stream."""

    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamARN")
    """The Amazon Resource Name (ARN) of the stream."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The timestamp when the stream first created the edge config."""

    last_updated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedTime")
    """The timestamp when the stream last updated the edge config."""

    sync_status: Optional[SyncStatusListEdgeAgentConfigurationsEdgeConfigOrStr] = Field(
        default=UNSET, alias="SyncStatus"
    )
    """The current sync status of the stream's edge configuration."""

    failed_status_details: Optional[str] = Field(default=UNSET, alias="FailedStatusDetails")
    """A description of the generated failure status."""

    edge_config: Optional[EdgeConfig] = Field(default=UNSET, alias="EdgeConfig")


class ListEdgeAgentConfigurationsEdgeConfigDict(TypedDict):
    stream_name: NotRequired[str]
    stream_arn: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    last_updated_time: NotRequired[RFC3339DateTime]
    sync_status: NotRequired[SyncStatusListEdgeAgentConfigurationsEdgeConfigOrStr]
    failed_status_details: NotRequired[str]
    edge_config: NotRequired[EdgeConfigDict]
