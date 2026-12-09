from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeNotificationConfigurationRequest(SdkBaseModel):
    stream_name: Optional[str] = Field(default=UNSET, alias="StreamName")
    """The name of the stream from which to retrieve the notification configuration. You must specify either the
    StreamName or the StreamARN."""

    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamARN")
    """The Amazon Resource Name (ARN) of the Kinesis video stream from where you want to retrieve the notification
    configuration. You must specify either the StreamName or the StreamARN."""


class DescribeNotificationConfigurationRequestDict(TypedDict):
    stream_name: NotRequired[str]
    stream_arn: NotRequired[str]
