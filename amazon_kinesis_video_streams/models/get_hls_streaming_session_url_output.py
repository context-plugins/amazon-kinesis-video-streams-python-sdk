from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetHlsStreamingSessionUrlOutput(SdkBaseModel):
    hls_streaming_session_url: Optional[str] = Field(default=UNSET, alias="HLSStreamingSessionURL")
    """The URL (containing the session token) that a media player can use to retrieve the HLS master playlist."""


class GetHlsStreamingSessionUrlOutputDict(TypedDict):
    hls_streaming_session_url: NotRequired[str]
