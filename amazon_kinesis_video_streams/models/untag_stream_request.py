from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UntagStreamRequest(SdkBaseModel):
    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamARN")
    """The Amazon Resource Name (ARN) of the stream that you want to remove tags from."""

    stream_name: Optional[str] = Field(default=UNSET, alias="StreamName")
    """The name of the stream that you want to remove tags from."""

    tag_key_list: list[str] = Field(alias="TagKeyList")
    """A list of the keys of the tags that you want to remove."""


class UntagStreamRequestDict(TypedDict):
    stream_arn: NotRequired[str]
    stream_name: NotRequired[str]
    tag_key_list: list[str]
