from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.default_storage_tier import DefaultStorageTierOrStr


class StreamStorageConfiguration(SdkBaseModel):
    default_storage_tier: DefaultStorageTierOrStr = Field(alias="DefaultStorageTier")
    """The default storage tier for the stream data. This setting determines the storage class used for stream data,
    affecting both performance characteristics and storage costs. Available storage tiers: HOT - Optimized for frequent
    access with the lowest latency and highest performance. Ideal for real-time applications and frequently accessed
    data. WARM - Balanced performance and cost for moderately accessed data. Suitable for data that is accessed
    regularly but not continuously."""


class StreamStorageConfigurationDict(TypedDict):
    default_storage_tier: DefaultStorageTierOrStr
