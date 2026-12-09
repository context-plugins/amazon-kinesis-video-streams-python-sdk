from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class TimestampRange(SdkBaseModel):
    start_timestamp: RFC3339DateTime = Field(alias="StartTimestamp")
    """The starting timestamp in the range of timestamps for which to return fragments."""

    end_timestamp: RFC3339DateTime = Field(alias="EndTimestamp")
    """The ending timestamp in the range of timestamps for which to return fragments."""


class TimestampRangeDict(TypedDict):
    start_timestamp: RFC3339DateTime
    end_timestamp: RFC3339DateTime
