from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_notification_configuration import StatusNotificationConfigurationOrStr
from .notification_destination_config import NotificationDestinationConfig, NotificationDestinationConfigDict


class NotificationConfiguration(SdkBaseModel):
    status: StatusNotificationConfigurationOrStr = Field(alias="Status")
    """Indicates if a notification configuration is enabled or disabled."""

    destination_config: NotificationDestinationConfig = Field(alias="DestinationConfig")


class NotificationConfigurationDict(TypedDict):
    status: StatusNotificationConfigurationOrStr
    destination_config: NotificationDestinationConfigDict
