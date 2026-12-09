from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stream_name_condition import StreamNameCondition, StreamNameConditionDict


class ListStreamsRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of streams to return in the response. The default is 10,000."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If you specify this parameter, when the result of a ListStreams operation is truncated, the call returns the
    NextToken in the response. To get another batch of streams, provide this token in your next request."""

    stream_name_condition: Optional[StreamNameCondition] = Field(default=UNSET, alias="StreamNameCondition")


class ListStreamsRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    stream_name_condition: NotRequired[StreamNameConditionDict]
