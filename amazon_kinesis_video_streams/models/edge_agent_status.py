from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .last_recorder_status import LastRecorderStatus, LastRecorderStatusDict
from .last_uploader_status import LastUploaderStatus, LastUploaderStatusDict


class EdgeAgentStatus(SdkBaseModel):
    last_recorder_status: Optional[LastRecorderStatus] = Field(default=UNSET, alias="LastRecorderStatus")
    last_uploader_status: Optional[LastUploaderStatus] = Field(default=UNSET, alias="LastUploaderStatus")


class EdgeAgentStatusDict(TypedDict):
    last_recorder_status: NotRequired[LastRecorderStatusDict]
    last_uploader_status: NotRequired[LastUploaderStatusDict]
