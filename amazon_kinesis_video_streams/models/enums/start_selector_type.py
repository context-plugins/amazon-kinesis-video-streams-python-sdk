from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StartSelectorType(str, Enum):
    """Identifies the fragment on the Kinesis video stream where you want to start getting the data from. NOW - Start
    with the latest chunk on the stream. EARLIEST - Start with earliest available chunk on the stream. FRAGMENT_NUMBER -
    Start with the chunk after a specific fragment. You must also specify the AfterFragmentNumber parameter.
    PRODUCER_TIMESTAMP or SERVER_TIMESTAMP - Start with the chunk containing a fragment with the specified producer or
    server timestamp. You specify the timestamp by adding StartTimestamp. CONTINUATION_TOKEN - Read using the specified
    continuation token. If you choose th"""

    FRAGMENT_NUMBER = "FRAGMENT_NUMBER"
    SERVER_TIMESTAMP = "SERVER_TIMESTAMP"
    PRODUCER_TIMESTAMP = "PRODUCER_TIMESTAMP"
    NOW = "NOW"
    EARLIEST = "EARLIEST"
    CONTINUATION_TOKEN = "CONTINUATION_TOKEN"

    __str__ = str.__str__


StartSelectorTypeOrStr: TypeAlias = Annotated[StartSelectorType | str, open_enum_validator(StartSelectorType)]
