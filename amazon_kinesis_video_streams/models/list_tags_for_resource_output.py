from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTagsForResourceOutput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If you specify this parameter and the result of a ListTagsForResource call is truncated, the response includes a
    token that you can use in the next request to fetch the next set of tags."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """A map of tag keys and values associated with the specified signaling channel."""


class ListTagsForResourceOutputDict(TypedDict):
    next_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
