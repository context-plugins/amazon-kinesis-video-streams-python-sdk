from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .clip_timestamp_range import ClipTimestampRange, ClipTimestampRangeDict
from .enums.fragment_selector_type import FragmentSelectorTypeOrStr


class ClipFragmentSelector(SdkBaseModel):
    fragment_selector_type: FragmentSelectorTypeOrStr = Field(alias="FragmentSelectorType")
    """The origin of the timestamps to use (Server or Producer)."""

    timestamp_range: ClipTimestampRange = Field(alias="TimestampRange")


class ClipFragmentSelectorDict(TypedDict):
    fragment_selector_type: FragmentSelectorTypeOrStr
    timestamp_range: ClipTimestampRangeDict
