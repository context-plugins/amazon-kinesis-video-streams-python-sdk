from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fragment import Fragment, FragmentDict


class ListFragmentsOutput(SdkBaseModel):
    fragments: Optional[list[Fragment]] = Field(default=UNSET, alias="Fragments")
    """A list of archived Fragment objects from the stream that meet the selector criteria. Results are in no specific
    order, even across pages."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the returned list is truncated, the operation returns this token to use to retrieve the next page of results.
    This value is null when there are no more results to return."""


class ListFragmentsOutputDict(TypedDict):
    fragments: NotRequired[list[FragmentDict]]
    next_token: NotRequired[str]
