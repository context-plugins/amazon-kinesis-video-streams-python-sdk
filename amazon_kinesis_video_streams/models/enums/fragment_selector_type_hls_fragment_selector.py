from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FragmentSelectorTypeHlsFragmentSelector(str, Enum):
    """The source of the timestamps for the requested media. When FragmentSelectorType is set to PRODUCER_TIMESTAMP and
    GetHLSStreamingSessionURLInput$PlaybackMode is ON_DEMAND or LIVE_REPLAY, the first fragment ingested with a producer
    timestamp within the specified FragmentSelector$TimestampRange is included in the media playlist. In addition, the
    fragments with producer timestamps within the TimestampRange ingested immediately following the first fragment (up
    to the GetHLSStreamingSessionURLInput$MaxMediaPlaylistFragmentResults value) are included. Fragments that have
    duplicate producer timestamps"""

    PRODUCER_TIMESTAMP = "PRODUCER_TIMESTAMP"
    SERVER_TIMESTAMP = "SERVER_TIMESTAMP"

    __str__ = str.__str__


FragmentSelectorTypeHlsFragmentSelectorOrStr: TypeAlias = Annotated[
    FragmentSelectorTypeHlsFragmentSelector | str, open_enum_validator(FragmentSelectorTypeHlsFragmentSelector)
]
