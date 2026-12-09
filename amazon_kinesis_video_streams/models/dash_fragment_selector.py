from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dash_timestamp_range import DashTimestampRange, DashTimestampRangeDict
from .enums.fragment_selector_type_dash_fragment_selector import FragmentSelectorTypeDashFragmentSelectorOrStr


class DashFragmentSelector(SdkBaseModel):
    fragment_selector_type: Optional[FragmentSelectorTypeDashFragmentSelectorOrStr] = Field(
        default=UNSET, alias="FragmentSelectorType"
    )
    """The source of the timestamps for the requested media. When FragmentSelectorType is set to PRODUCER_TIMESTAMP and
    GetDASHStreamingSessionURLInput$PlaybackMode is ON_DEMAND or LIVE_REPLAY, the first fragment ingested with a
    producer timestamp within the specified FragmentSelector$TimestampRange is included in the media playlist. In
    addition, the fragments with producer timestamps within the TimestampRange ingested immediately following the first
    fragment (up to the GetDASHStreamingSessionURLInput$MaxManifestFragmentResults value) are included. Fragments that
    have duplicate producer timestamps ar"""

    timestamp_range: Optional[DashTimestampRange] = Field(default=UNSET, alias="TimestampRange")


class DashFragmentSelectorDict(TypedDict):
    fragment_selector_type: NotRequired[FragmentSelectorTypeDashFragmentSelectorOrStr]
    timestamp_range: NotRequired[DashTimestampRangeDict]
