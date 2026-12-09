from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Fragment(SdkBaseModel):
    fragment_number: Optional[str] = Field(default=UNSET, alias="FragmentNumber")
    """The unique identifier of the fragment. This value monotonically increases based on the ingestion order."""

    fragment_size_in_bytes: Optional[int] = Field(default=UNSET, alias="FragmentSizeInBytes")
    """The total fragment size, including information about the fragment and contained media data."""

    producer_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ProducerTimestamp")
    """The timestamp from the producer corresponding to the fragment."""

    server_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ServerTimestamp")
    """The timestamp from the Amazon Web Services server corresponding to the fragment."""

    fragment_length_in_milliseconds: Optional[int] = Field(default=UNSET, alias="FragmentLengthInMilliseconds")
    """The playback duration or other time value associated with the fragment."""


class FragmentDict(TypedDict):
    fragment_number: NotRequired[str]
    fragment_size_in_bytes: NotRequired[int]
    producer_timestamp: NotRequired[RFC3339DateTime]
    server_timestamp: NotRequired[RFC3339DateTime]
    fragment_length_in_milliseconds: NotRequired[int]
