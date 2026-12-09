from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SingleMasterConfiguration(SdkBaseModel):
    message_ttl_seconds: Optional[int] = Field(default=UNSET, alias="MessageTtlSeconds")
    """The period of time (in seconds) a signaling channel retains undelivered messages before they are discarded. Use
    to update this value."""


class SingleMasterConfigurationDict(TypedDict):
    message_ttl_seconds: NotRequired[int]
