from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DefaultStorageTier(str, Enum):
    """The default storage tier for the stream data. This setting determines the storage class used for stream data,
    affecting both performance characteristics and storage costs. Available storage tiers: HOT - Optimized for frequent
    access with the lowest latency and highest performance. Ideal for real-time applications and frequently accessed
    data. WARM - Balanced performance and cost for moderately accessed data. Suitable for data that is accessed
    regularly but not continuously."""

    HOT = "HOT"
    WARM = "WARM"

    __str__ = str.__str__


DefaultStorageTierOrStr: TypeAlias = Annotated[DefaultStorageTier | str, open_enum_validator(DefaultStorageTier)]
