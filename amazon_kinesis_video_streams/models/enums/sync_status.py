from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SyncStatus(str, Enum):
    """The latest status of the edge configuration update."""

    SYNCING = "SYNCING"
    ACKNOWLEDGED = "ACKNOWLEDGED"
    IN_SYNC = "IN_SYNC"
    SYNC_FAILED = "SYNC_FAILED"
    DELETING = "DELETING"
    DELETE_FAILED = "DELETE_FAILED"
    DELETING_ACKNOWLEDGED = "DELETING_ACKNOWLEDGED"

    __str__ = str.__str__


SyncStatusOrStr: TypeAlias = Annotated[SyncStatus | str, open_enum_validator(SyncStatus)]
