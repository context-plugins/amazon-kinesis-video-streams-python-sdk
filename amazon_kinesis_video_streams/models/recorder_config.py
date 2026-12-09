from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .media_source_config import MediaSourceConfig, MediaSourceConfigDict
from .schedule_config import ScheduleConfig, ScheduleConfigDict


class RecorderConfig(SdkBaseModel):
    media_source_config: MediaSourceConfig = Field(alias="MediaSourceConfig")
    schedule_config: Optional[ScheduleConfig] = Field(default=UNSET, alias="ScheduleConfig")


class RecorderConfigDict(TypedDict):
    media_source_config: MediaSourceConfigDict
    schedule_config: NotRequired[ScheduleConfigDict]
