from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlaybackMode(str, Enum):
    """Whether to retrieve live, live replay, or archived, on-demand data. Features of the three types of sessions
    include the following: LIVE : For sessions of this type, the MPEG-DASH manifest is continually updated with the
    latest fragments as they become available. We recommend that the media player retrieve a new manifest on a
    one-second interval. When this type of session is played in a media player, the user interface typically displays a
    "live" notification, with no scrubber control for choosing the position in the playback window to display. In LIVE
    mode, the newest available fragments are i"""

    LIVE = "LIVE"
    LIVE_REPLAY = "LIVE_REPLAY"
    ON_DEMAND = "ON_DEMAND"

    __str__ = str.__str__


PlaybackModeOrStr: TypeAlias = Annotated[PlaybackMode | str, open_enum_validator(PlaybackMode)]
