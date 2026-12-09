from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagModel(SdkBaseModel):
    key: str = Field(alias="Key")
    """The key of the tag that is associated with the specified signaling channel."""

    value: str = Field(alias="Value")
    """The value of the tag that is associated with the specified signaling channel."""


class TagModelDict(TypedDict):
    key: str
    value: str
