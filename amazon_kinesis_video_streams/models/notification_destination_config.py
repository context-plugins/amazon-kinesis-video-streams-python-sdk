from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class NotificationDestinationConfig(SdkBaseModel):
    uri: str = Field(alias="Uri")
    """The Uniform Resource Identifier (URI) that identifies where the images will be delivered."""


class NotificationDestinationConfigDict(TypedDict):
    uri: str
