from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DiscontinuityMode(str, Enum):
    """Specifies when flags marking discontinuities between fragments are added to the media playlists. Media players
    typically build a timeline of media content to play, based on the timestamps of each fragment. This means that if
    there is any overlap or gap between fragments (as is typical if HLSFragmentSelector is set to SERVER_TIMESTAMP), the
    media player timeline will also have small gaps between fragments in some places, and will overwrite frames in other
    places. Gaps in the media player timeline can cause playback to stall and overlaps can cause playback to be jittery.
    When there are discontin"""

    ALWAYS = "ALWAYS"
    NEVER = "NEVER"
    ON_DISCONTINUITY = "ON_DISCONTINUITY"

    __str__ = str.__str__


DiscontinuityModeOrStr: TypeAlias = Annotated[DiscontinuityMode | str, open_enum_validator(DiscontinuityMode)]
