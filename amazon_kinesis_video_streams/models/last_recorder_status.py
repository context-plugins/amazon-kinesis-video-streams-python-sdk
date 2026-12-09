from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.recorder_status import RecorderStatusOrStr


class LastRecorderStatus(SdkBaseModel):
    job_status_details: Optional[str] = Field(default=UNSET, alias="JobStatusDetails")
    """A description of a recorder job’s latest status."""

    last_collected_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastCollectedTime")
    """The timestamp at which the recorder job was last executed and media stored to local disk."""

    last_updated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedTime")
    """The timestamp at which the recorder status was last updated."""

    recorder_status: Optional[RecorderStatusOrStr] = Field(default=UNSET, alias="RecorderStatus")
    """The status of the latest recorder job."""


class LastRecorderStatusDict(TypedDict):
    job_status_details: NotRequired[str]
    last_collected_time: NotRequired[RFC3339DateTime]
    last_updated_time: NotRequired[RFC3339DateTime]
    recorder_status: NotRequired[RecorderStatusOrStr]
