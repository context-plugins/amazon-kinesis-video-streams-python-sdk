from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .notification_configuration import NotificationConfiguration, NotificationConfigurationDict


class DescribeNotificationConfigurationOutput(SdkBaseModel):
    notification_configuration: Optional[NotificationConfiguration] = Field(
        default=UNSET, alias="NotificationConfiguration"
    )


class DescribeNotificationConfigurationOutputDict(TypedDict):
    notification_configuration: NotRequired[NotificationConfigurationDict]
