from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTagsForStreamRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If you specify this parameter and the result of a ListTagsForStream call is truncated, the response includes a
    token that you can use in the next request to fetch the next batch of tags."""

    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamARN")
    """The Amazon Resource Name (ARN) of the stream that you want to list tags for."""

    stream_name: Optional[str] = Field(default=UNSET, alias="StreamName")
    """The name of the stream that you want to list tags for."""


class ListTagsForStreamRequestDict(TypedDict):
    next_token: NotRequired[str]
    stream_arn: NotRequired[str]
    stream_name: NotRequired[str]
