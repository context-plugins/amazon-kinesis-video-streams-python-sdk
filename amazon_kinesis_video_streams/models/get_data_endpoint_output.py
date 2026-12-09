from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetDataEndpointOutput(SdkBaseModel):
    data_endpoint: Optional[str] = Field(default=UNSET, alias="DataEndpoint")
    """The endpoint value. To read data from the stream or to write data to it, specify this endpoint in your
    application."""


class GetDataEndpointOutputDict(TypedDict):
    data_endpoint: NotRequired[str]
