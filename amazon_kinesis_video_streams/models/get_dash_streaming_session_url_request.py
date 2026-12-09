from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dash_fragment_selector import DashFragmentSelector, DashFragmentSelectorDict
from .enums.display_fragment_number import DisplayFragmentNumberOrStr
from .enums.display_fragment_timestamp import DisplayFragmentTimestampOrStr
from .enums.playback_mode import PlaybackModeOrStr


class GetDashStreamingSessionUrlRequest(SdkBaseModel):
    stream_name: Optional[str] = Field(default=UNSET, alias="StreamName")
    """The name of the stream for which to retrieve the MPEG-DASH manifest URL. You must specify either the StreamName
    or the StreamARN."""

    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamARN")
    """The Amazon Resource Name (ARN) of the stream for which to retrieve the MPEG-DASH manifest URL. You must specify
    either the StreamName or the StreamARN."""

    playback_mode: Optional[PlaybackModeOrStr] = Field(default=UNSET, alias="PlaybackMode")
    """Whether to retrieve live, live replay, or archived, on-demand data. Features of the three types of sessions
    include the following: LIVE : For sessions of this type, the MPEG-DASH manifest is continually updated with the
    latest fragments as they become available. We recommend that the media player retrieve a new manifest on a
    one-second interval. When this type of session is played in a media player, the user interface typically displays a
    "live" notification, with no scrubber control for choosing the position in the playback window to display. In LIVE
    mode, the newest available fragments are i"""

    display_fragment_timestamp: Optional[DisplayFragmentTimestampOrStr] = Field(
        default=UNSET, alias="DisplayFragmentTimestamp"
    )
    """Per the MPEG-DASH specification, the wall-clock time of fragments in the manifest file can be derived using
    attributes in the manifest itself. However, typically, MPEG-DASH compatible media players do not properly handle
    gaps in the media timeline. Kinesis Video Streams adjusts the media timeline in the manifest file to enable playback
    of media with discontinuities. Therefore, the wall-clock time derived from the manifest file may be inaccurate. If
    DisplayFragmentTimestamp is set to ALWAYS, the accurate fragment timestamp is added to each S element in the
    manifest file with the attribute name"""

    display_fragment_number: Optional[DisplayFragmentNumberOrStr] = Field(default=UNSET, alias="DisplayFragmentNumber")
    """Fragments are identified in the manifest file based on their sequence number in the session. If
    DisplayFragmentNumber is set to ALWAYS, the Kinesis Video Streams fragment number is added to each S element in the
    manifest file with the attribute name “kvs:fn”. These fragment numbers can be used for logging or for use with other
    APIs (e.g. GetMedia and GetMediaForFragmentList). A custom MPEG-DASH media player is necessary to leverage these
    this custom attribute. The default value is NEVER."""

    dash_fragment_selector: Optional[DashFragmentSelector] = Field(default=UNSET, alias="DASHFragmentSelector")
    expires: Optional[int] = Field(default=UNSET, alias="Expires")
    """The time in seconds until the requested session expires. This value can be between 300 (5 minutes) and 43200 (12
    hours). When a session expires, no new calls to GetDashManifest, GetMP4InitFragment, or GetMP4MediaFragment can be
    made for that session. The default is 300 (5 minutes)."""

    max_manifest_fragment_results: Optional[int] = Field(default=UNSET, alias="MaxManifestFragmentResults")
    """The maximum number of fragments that are returned in the MPEG-DASH manifest. When the PlaybackMode is LIVE, the
    most recent fragments are returned up to this value. When the PlaybackMode is ON_DEMAND, the oldest fragments are
    returned, up to this maximum number. When there are a higher number of fragments available in a live MPEG-DASH
    manifest, video players often buffer content before starting playback. Increasing the buffer size increases the
    playback latency, but it decreases the likelihood that rebuffering will occur during playback. We recommend that a
    live MPEG-DASH manifest have a minim"""


class GetDashStreamingSessionUrlRequestDict(TypedDict):
    stream_name: NotRequired[str]
    stream_arn: NotRequired[str]
    playback_mode: NotRequired[PlaybackModeOrStr]
    display_fragment_timestamp: NotRequired[DisplayFragmentTimestampOrStr]
    display_fragment_number: NotRequired[DisplayFragmentNumberOrStr]
    dash_fragment_selector: NotRequired[DashFragmentSelectorDict]
    expires: NotRequired[int]
    max_manifest_fragment_results: NotRequired[int]
