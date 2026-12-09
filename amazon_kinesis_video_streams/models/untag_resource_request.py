from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceARN")
    """The Amazon Resource Name (ARN) of the signaling channel from which you want to remove tags."""

    tag_key_list: list[str] = Field(alias="TagKeyList")
    """A list of the keys of the tags that you want to remove."""


class UntagResourceRequestDict(TypedDict):
    resource_arn: str
    tag_key_list: list[str]
