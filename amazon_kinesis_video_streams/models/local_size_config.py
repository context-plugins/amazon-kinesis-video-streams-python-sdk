from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.strategy_on_full_size import StrategyOnFullSizeOrStr


class LocalSizeConfig(SdkBaseModel):
    max_local_media_size_in_mb: Optional[int] = Field(default=UNSET, alias="MaxLocalMediaSizeInMB")
    """The overall maximum size of the media that you want to store for a stream on the Edge Agent."""

    strategy_on_full_size: Optional[StrategyOnFullSizeOrStr] = Field(default=UNSET, alias="StrategyOnFullSize")
    """The strategy to perform when a stream’s MaxLocalMediaSizeInMB limit is reached."""


class LocalSizeConfigDict(TypedDict):
    max_local_media_size_in_mb: NotRequired[int]
    strategy_on_full_size: NotRequired[StrategyOnFullSizeOrStr]
