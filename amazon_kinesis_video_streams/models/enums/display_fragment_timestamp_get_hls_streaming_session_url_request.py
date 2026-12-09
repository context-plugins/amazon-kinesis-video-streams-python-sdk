from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DisplayFragmentTimestampGetHlsStreamingSessionUrlRequest(str, Enum):
    """Specifies when the fragment start timestamps should be included in the HLS media playlist. Typically, media
    players report the playhead position as a time relative to the start of the first fragment in the playback session.
    However, when the start timestamps are included in the HLS media playlist, some media players might report the
    current playhead as an absolute time based on the fragment timestamps. This can be useful for creating a playback
    experience that shows viewers the wall-clock time of the media. The default is NEVER. When HLSFragmentSelector is
    SERVER_TIMESTAMP, the timestamps will"""

    ALWAYS = "ALWAYS"
    NEVER = "NEVER"

    __str__ = str.__str__


DisplayFragmentTimestampGetHlsStreamingSessionUrlRequestOrStr: TypeAlias = Annotated[
    DisplayFragmentTimestampGetHlsStreamingSessionUrlRequest | str,
    open_enum_validator(DisplayFragmentTimestampGetHlsStreamingSessionUrlRequest),
]
