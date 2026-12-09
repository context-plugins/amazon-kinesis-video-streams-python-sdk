from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ice_server import IceServer, IceServerDict


class GetIceServerConfigResponse(SdkBaseModel):
    ice_server_list: Optional[list[IceServer]] = Field(default=UNSET, alias="IceServerList")
    """The list of ICE server information objects."""


class GetIceServerConfigResponseDict(TypedDict):
    ice_server_list: NotRequired[list[IceServerDict]]
