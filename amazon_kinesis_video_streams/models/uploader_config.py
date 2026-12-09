from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .schedule_config import ScheduleConfig, ScheduleConfigDict


class UploaderConfig(SdkBaseModel):
    schedule_config: ScheduleConfig = Field(alias="ScheduleConfig")


class UploaderConfigDict(TypedDict):
    schedule_config: ScheduleConfigDict
