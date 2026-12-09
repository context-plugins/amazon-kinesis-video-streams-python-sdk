from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SyncStatusStartEdgeConfigurationUpdateOutput(str, Enum):
    """The current sync status of the stream's edge configuration. When you invoke this API, the sync status will be set
    to the SYNCING state. Use the DescribeEdgeConfiguration API to get the latest status of the edge configuration."""

    SYNCING = "SYNCING"
    ACKNOWLEDGED = "ACKNOWLEDGED"
    IN_SYNC = "IN_SYNC"
    SYNC_FAILED = "SYNC_FAILED"
    DELETING = "DELETING"
    DELETE_FAILED = "DELETE_FAILED"
    DELETING_ACKNOWLEDGED = "DELETING_ACKNOWLEDGED"

    __str__ = str.__str__


SyncStatusStartEdgeConfigurationUpdateOutputOrStr: TypeAlias = Annotated[
    SyncStatusStartEdgeConfigurationUpdateOutput | str,
    open_enum_validator(SyncStatusStartEdgeConfigurationUpdateOutput),
]
