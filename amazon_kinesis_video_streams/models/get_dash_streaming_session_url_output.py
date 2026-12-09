from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetDashStreamingSessionUrlOutput(SdkBaseModel):
    dash_streaming_session_url: Optional[str] = Field(default=UNSET, alias="DASHStreamingSessionURL")
    """The URL (containing the session token) that a media player can use to retrieve the MPEG-DASH manifest."""


class GetDashStreamingSessionUrlOutputDict(TypedDict):
    dash_streaming_session_url: NotRequired[str]
