from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IceServer(SdkBaseModel):
    uris: Optional[list[str]] = Field(default=UNSET, alias="Uris")
    """An array of URIs, in the form specified in the I-D.petithuguenin-behave-turn-uris spec. These URIs provide the
    different addresses and/or protocols that can be used to reach the TURN server."""

    username: Optional[str] = Field(default=UNSET, alias="Username")
    """A username to login to the ICE server."""

    password: Optional[str] = Field(default=UNSET, alias="Password")
    """A password to login to the ICE server."""

    ttl: Optional[int] = Field(default=UNSET, alias="Ttl")
    """The period of time, in seconds, during which the username and password are valid."""


class IceServerDict(TypedDict):
    uris: NotRequired[list[str]]
    username: NotRequired[str]
    password: NotRequired[str]
    ttl: NotRequired[int]
