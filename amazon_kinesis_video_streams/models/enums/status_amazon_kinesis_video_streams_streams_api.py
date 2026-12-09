from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonKinesisVideoStreamsStreamsApi(str, Enum):
    """The status of the stream."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    UPDATING = "UPDATING"
    DELETING = "DELETING"

    __str__ = str.__str__


StatusAmazonKinesisVideoStreamsStreamsApiOrStr: TypeAlias = Annotated[
    StatusAmazonKinesisVideoStreamsStreamsApi | str, open_enum_validator(StatusAmazonKinesisVideoStreamsStreamsApi)
]
