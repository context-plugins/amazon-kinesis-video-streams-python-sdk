from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fragment_selector import FragmentSelector, FragmentSelectorDict


class ListFragmentsRequest(SdkBaseModel):
    stream_name: Optional[str] = Field(default=UNSET, alias="StreamName")
    """The name of the stream from which to retrieve a fragment list. Specify either this parameter or the StreamARN
    parameter."""

    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamARN")
    """The Amazon Resource Name (ARN) of the stream from which to retrieve a fragment list. Specify either this
    parameter or the StreamName parameter."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The total number of fragments to return. If the total number of fragments available is more than the value
    specified in max-results, then a ListFragmentsOutput$NextToken is provided in the output that you can use to resume
    pagination."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token to specify where to start paginating. This is the ListFragmentsOutput$NextToken from a previously
    truncated response."""

    fragment_selector: Optional[FragmentSelector] = Field(default=UNSET, alias="FragmentSelector")


class ListFragmentsRequestDict(TypedDict):
    stream_name: NotRequired[str]
    stream_arn: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    fragment_selector: NotRequired[FragmentSelectorDict]
