from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ScheduleConfig(SdkBaseModel):
    schedule_expression: str = Field(alias="ScheduleExpression")
    """The Quartz cron expression that takes care of scheduling jobs to record from the camera, or local media file,
    onto the Edge Agent. If the ScheduleExpression is not provided for the RecorderConfig, then the Edge Agent will
    always be set to recording mode. For more information about Quartz, refer to the Cron Trigger Tutorial page to
    understand the valid expressions and its use."""

    duration_in_seconds: int = Field(alias="DurationInSeconds")
    """The total duration to record the media. If the ScheduleExpression attribute is provided, then the
    DurationInSeconds attribute should also be specified."""


class ScheduleConfigDict(TypedDict):
    schedule_expression: str
    duration_in_seconds: int
