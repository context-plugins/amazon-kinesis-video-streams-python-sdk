from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .notification_configuration import NotificationConfiguration, NotificationConfigurationDict


class UpdateNotificationConfigurationRequest(SdkBaseModel):
    stream_name: Optional[str] = Field(default=UNSET, alias="StreamName")
    """The name of the stream from which to update the notification configuration. You must specify either the
    StreamName or the StreamARN."""

    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamARN")
    """The Amazon Resource Name (ARN) of the Kinesis video stream from where you want to update the notification
    configuration. You must specify either the StreamName or the StreamARN."""

    notification_configuration: Optional[NotificationConfiguration] = Field(
        default=UNSET, alias="NotificationConfiguration"
    )


class UpdateNotificationConfigurationRequestDict(TypedDict):
    stream_name: NotRequired[str]
    stream_arn: NotRequired[str]
    notification_configuration: NotRequired[NotificationConfigurationDict]
