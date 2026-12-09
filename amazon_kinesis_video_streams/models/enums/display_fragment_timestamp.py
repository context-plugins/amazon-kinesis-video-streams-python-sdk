from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DisplayFragmentTimestamp(str, Enum):
    """Per the MPEG-DASH specification, the wall-clock time of fragments in the manifest file can be derived using
    attributes in the manifest itself. However, typically, MPEG-DASH compatible media players do not properly handle
    gaps in the media timeline. Kinesis Video Streams adjusts the media timeline in the manifest file to enable playback
    of media with discontinuities. Therefore, the wall-clock time derived from the manifest file may be inaccurate. If
    DisplayFragmentTimestamp is set to ALWAYS, the accurate fragment timestamp is added to each S element in the
    manifest file with the attribute name"""

    ALWAYS = "ALWAYS"
    NEVER = "NEVER"

    __str__ = str.__str__


DisplayFragmentTimestampOrStr: TypeAlias = Annotated[
    DisplayFragmentTimestamp | str, open_enum_validator(DisplayFragmentTimestamp)
]
