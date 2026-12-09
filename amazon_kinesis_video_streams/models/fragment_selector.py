from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.fragment_selector_type import FragmentSelectorTypeOrStr
from .timestamp_range import TimestampRange, TimestampRangeDict


class FragmentSelector(SdkBaseModel):
    fragment_selector_type: FragmentSelectorTypeOrStr = Field(alias="FragmentSelectorType")
    """The origin of the timestamps to use (Server or Producer)."""

    timestamp_range: TimestampRange = Field(alias="TimestampRange")


class FragmentSelectorDict(TypedDict):
    fragment_selector_type: FragmentSelectorTypeOrStr
    timestamp_range: TimestampRangeDict
