from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.api_name import ApiNameOrStr


class GetDataEndpointRequest(SdkBaseModel):
    stream_name: Optional[str] = Field(default=UNSET, alias="StreamName")
    """The name of the stream that you want to get the endpoint for. You must specify either this parameter or a
    StreamARN in the request."""

    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamARN")
    """The Amazon Resource Name (ARN) of the stream that you want to get the endpoint for. You must specify either this
    parameter or a StreamName in the request."""

    api_name: ApiNameOrStr = Field(alias="APIName")
    """The name of the API action for which to get an endpoint."""


class GetDataEndpointRequestDict(TypedDict):
    stream_name: NotRequired[str]
    stream_arn: NotRequired[str]
    api_name: ApiNameOrStr
