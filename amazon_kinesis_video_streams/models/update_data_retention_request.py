from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.operation import OperationOrStr


class UpdateDataRetentionRequest(SdkBaseModel):
    stream_name: Optional[str] = Field(default=UNSET, alias="StreamName")
    """The name of the stream whose retention period you want to change."""

    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamARN")
    """The Amazon Resource Name (ARN) of the stream whose retention period you want to change."""

    current_version: str = Field(alias="CurrentVersion")
    """The version of the stream whose retention period you want to change. To get the version, call either the
    DescribeStream or the ListStreams API."""

    operation: OperationOrStr = Field(alias="Operation")
    """Indicates whether you want to increase or decrease the retention period."""

    data_retention_change_in_hours: int = Field(alias="DataRetentionChangeInHours")
    """The number of hours to adjust the current retention by. The value you specify is added to or subtracted from the
    current value, depending on the operation. The minimum value for data retention is 0 and the maximum value is 87600
    (ten years)."""


class UpdateDataRetentionRequestDict(TypedDict):
    stream_name: NotRequired[str]
    stream_arn: NotRequired[str]
    current_version: str
    operation: OperationOrStr
    data_retention_change_in_hours: int
