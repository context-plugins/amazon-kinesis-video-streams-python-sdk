from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SyncStatusListEdgeAgentConfigurationsEdgeConfig(str, Enum):
    """The current sync status of the stream's edge configuration."""

    SYNCING = "SYNCING"
    ACKNOWLEDGED = "ACKNOWLEDGED"
    IN_SYNC = "IN_SYNC"
    SYNC_FAILED = "SYNC_FAILED"
    DELETING = "DELETING"
    DELETE_FAILED = "DELETE_FAILED"
    DELETING_ACKNOWLEDGED = "DELETING_ACKNOWLEDGED"

    __str__ = str.__str__


SyncStatusListEdgeAgentConfigurationsEdgeConfigOrStr: TypeAlias = Annotated[
    SyncStatusListEdgeAgentConfigurationsEdgeConfig | str,
    open_enum_validator(SyncStatusListEdgeAgentConfigurationsEdgeConfig),
]
