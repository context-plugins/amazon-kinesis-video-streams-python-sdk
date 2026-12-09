from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTagsForResourceRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If you specify this parameter and the result of a ListTagsForResource call is truncated, the response includes a
    token that you can use in the next request to fetch the next batch of tags."""

    resource_arn: str = Field(alias="ResourceARN")
    """The Amazon Resource Name (ARN) of the signaling channel for which you want to list tags."""


class ListTagsForResourceRequestDict(TypedDict):
    next_token: NotRequired[str]
    resource_arn: str
