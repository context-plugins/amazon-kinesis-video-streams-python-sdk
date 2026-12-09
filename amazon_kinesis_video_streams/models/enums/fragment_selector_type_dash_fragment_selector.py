from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FragmentSelectorTypeDashFragmentSelector(str, Enum):
    """The source of the timestamps for the requested media. When FragmentSelectorType is set to PRODUCER_TIMESTAMP and
    GetDASHStreamingSessionURLInput$PlaybackMode is ON_DEMAND or LIVE_REPLAY, the first fragment ingested with a
    producer timestamp within the specified FragmentSelector$TimestampRange is included in the media playlist. In
    addition, the fragments with producer timestamps within the TimestampRange ingested immediately following the first
    fragment (up to the GetDASHStreamingSessionURLInput$MaxManifestFragmentResults value) are included. Fragments that
    have duplicate producer timestamps ar"""

    PRODUCER_TIMESTAMP = "PRODUCER_TIMESTAMP"
    SERVER_TIMESTAMP = "SERVER_TIMESTAMP"

    __str__ = str.__str__


FragmentSelectorTypeDashFragmentSelectorOrStr: TypeAlias = Annotated[
    FragmentSelectorTypeDashFragmentSelector | str, open_enum_validator(FragmentSelectorTypeDashFragmentSelector)
]
