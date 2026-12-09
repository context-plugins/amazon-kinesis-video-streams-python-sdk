from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .edge_config import EdgeConfig, EdgeConfigDict


class StartEdgeConfigurationUpdateRequest(SdkBaseModel):
    stream_name: Optional[str] = Field(default=UNSET, alias="StreamName")
    """The name of the stream whose edge configuration you want to update. Specify either the StreamName or the
    StreamARN."""

    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamARN")
    """The Amazon Resource Name (ARN) of the stream. Specify either the StreamName or the StreamARN."""

    edge_config: EdgeConfig = Field(alias="EdgeConfig")


class StartEdgeConfigurationUpdateRequestDict(TypedDict):
    stream_name: NotRequired[str]
    stream_arn: NotRequired[str]
    edge_config: EdgeConfigDict
