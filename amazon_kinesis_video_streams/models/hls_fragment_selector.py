from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.fragment_selector_type_hls_fragment_selector import FragmentSelectorTypeHlsFragmentSelectorOrStr
from .hls_timestamp_range import HlsTimestampRange, HlsTimestampRangeDict


class HlsFragmentSelector(SdkBaseModel):
    fragment_selector_type: Optional[FragmentSelectorTypeHlsFragmentSelectorOrStr] = Field(
        default=UNSET, alias="FragmentSelectorType"
    )
    """The source of the timestamps for the requested media. When FragmentSelectorType is set to PRODUCER_TIMESTAMP and
    GetHLSStreamingSessionURLInput$PlaybackMode is ON_DEMAND or LIVE_REPLAY, the first fragment ingested with a producer
    timestamp within the specified FragmentSelector$TimestampRange is included in the media playlist. In addition, the
    fragments with producer timestamps within the TimestampRange ingested immediately following the first fragment (up
    to the GetHLSStreamingSessionURLInput$MaxMediaPlaylistFragmentResults value) are included. Fragments that have
    duplicate producer timestamps"""

    timestamp_range: Optional[HlsTimestampRange] = Field(default=UNSET, alias="TimestampRange")


class HlsFragmentSelectorDict(TypedDict):
    fragment_selector_type: NotRequired[FragmentSelectorTypeHlsFragmentSelectorOrStr]
    timestamp_range: NotRequired[HlsTimestampRangeDict]
