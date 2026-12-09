from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.start_selector_type import StartSelectorTypeOrStr


class StartSelector(SdkBaseModel):
    start_selector_type: StartSelectorTypeOrStr = Field(alias="StartSelectorType")
    """Identifies the fragment on the Kinesis video stream where you want to start getting the data from. NOW - Start
    with the latest chunk on the stream. EARLIEST - Start with earliest available chunk on the stream. FRAGMENT_NUMBER -
    Start with the chunk after a specific fragment. You must also specify the AfterFragmentNumber parameter.
    PRODUCER_TIMESTAMP or SERVER_TIMESTAMP - Start with the chunk containing a fragment with the specified producer or
    server timestamp. You specify the timestamp by adding StartTimestamp. CONTINUATION_TOKEN - Read using the specified
    continuation token. If you choose th"""

    after_fragment_number: Optional[str] = Field(default=UNSET, alias="AfterFragmentNumber")
    """Specifies the fragment number from where you want the GetMedia API to start returning the fragments."""

    start_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTimestamp")
    """A timestamp value. This value is required if you choose the PRODUCER_TIMESTAMP or the SERVER_TIMESTAMP as the
    startSelectorType. The GetMedia API then starts with the chunk containing the fragment that has the specified
    timestamp."""

    continuation_token: Optional[str] = Field(default=UNSET, alias="ContinuationToken")
    """Continuation token that Kinesis Video Streams returned in the previous GetMedia response. The GetMedia API then
    starts with the chunk identified by the continuation token."""


class StartSelectorDict(TypedDict):
    start_selector_type: StartSelectorTypeOrStr
    after_fragment_number: NotRequired[str]
    start_timestamp: NotRequired[RFC3339DateTime]
    continuation_token: NotRequired[str]
