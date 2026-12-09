from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.uploader_status import UploaderStatusOrStr


class LastUploaderStatus(SdkBaseModel):
    job_status_details: Optional[str] = Field(default=UNSET, alias="JobStatusDetails")
    """A description of an uploader job’s latest status."""

    last_collected_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastCollectedTime")
    """The timestamp at which the uploader job was last executed and media collected to the cloud."""

    last_updated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedTime")
    """The timestamp at which the uploader status was last updated."""

    uploader_status: Optional[UploaderStatusOrStr] = Field(default=UNSET, alias="UploaderStatus")
    """The status of the latest uploader job."""


class LastUploaderStatusDict(TypedDict):
    job_status_details: NotRequired[str]
    last_collected_time: NotRequired[RFC3339DateTime]
    last_updated_time: NotRequired[RFC3339DateTime]
    uploader_status: NotRequired[UploaderStatusOrStr]
