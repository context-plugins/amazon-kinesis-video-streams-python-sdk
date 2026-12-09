from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_edge_agent_configurations_edge_config import (
    ListEdgeAgentConfigurationsEdgeConfig,
    ListEdgeAgentConfigurationsEdgeConfigDict,
)


class ListEdgeAgentConfigurationsOutput(SdkBaseModel):
    edge_configs: Optional[list[ListEdgeAgentConfigurationsEdgeConfig]] = Field(default=UNSET, alias="EdgeConfigs")
    """A description of a single stream's edge configuration."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the response is truncated, the call returns this element with a given token. To get the next batch of edge
    configurations, use this token in your next request."""


class ListEdgeAgentConfigurationsOutputDict(TypedDict):
    edge_configs: NotRequired[list[ListEdgeAgentConfigurationsEdgeConfigDict]]
    next_token: NotRequired[str]
