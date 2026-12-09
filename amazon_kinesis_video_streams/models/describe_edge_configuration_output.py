from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .edge_agent_status import EdgeAgentStatus, EdgeAgentStatusDict
from .edge_config import EdgeConfig, EdgeConfigDict
from .enums.sync_status import SyncStatusOrStr


class DescribeEdgeConfigurationOutput(SdkBaseModel):
    stream_name: Optional[str] = Field(default=UNSET, alias="StreamName")
    """The name of the stream from which the edge configuration was updated."""

    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamARN")
    """The Amazon Resource Name (ARN) of the stream."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The timestamp at which a stream’s edge configuration was first created."""

    last_updated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedTime")
    """The timestamp at which a stream’s edge configuration was last updated."""

    sync_status: Optional[SyncStatusOrStr] = Field(default=UNSET, alias="SyncStatus")
    """The latest status of the edge configuration update."""

    failed_status_details: Optional[str] = Field(default=UNSET, alias="FailedStatusDetails")
    """A description of the generated failure status."""

    edge_config: Optional[EdgeConfig] = Field(default=UNSET, alias="EdgeConfig")
    edge_agent_status: Optional[EdgeAgentStatus] = Field(default=UNSET, alias="EdgeAgentStatus")


class DescribeEdgeConfigurationOutputDict(TypedDict):
    stream_name: NotRequired[str]
    stream_arn: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    last_updated_time: NotRequired[RFC3339DateTime]
    sync_status: NotRequired[SyncStatusOrStr]
    failed_status_details: NotRequired[str]
    edge_config: NotRequired[EdgeConfigDict]
    edge_agent_status: NotRequired[EdgeAgentStatusDict]
