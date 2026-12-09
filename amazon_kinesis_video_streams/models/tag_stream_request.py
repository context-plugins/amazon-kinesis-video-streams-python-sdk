from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagStreamRequest(SdkBaseModel):
    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamARN")
    """The Amazon Resource Name (ARN) of the resource that you want to add the tag or tags to."""

    stream_name: Optional[str] = Field(default=UNSET, alias="StreamName")
    """The name of the stream that you want to add the tag or tags to."""

    tags: dict[str, str] = Field(alias="Tags")
    """A list of tags to associate with the specified stream. Each tag is a key-value pair (the value is optional)."""


class TagStreamRequestDict(TypedDict):
    stream_arn: NotRequired[str]
    stream_name: NotRequired[str]
    tags: dict[str, str]
