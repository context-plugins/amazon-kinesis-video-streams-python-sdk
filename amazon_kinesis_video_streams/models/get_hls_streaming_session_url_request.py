from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.container_format import ContainerFormatOrStr
from .enums.discontinuity_mode import DiscontinuityModeOrStr
from .enums.display_fragment_timestamp_get_hls_streaming_session_url_request import (
    DisplayFragmentTimestampGetHlsStreamingSessionUrlRequestOrStr,
)
from .enums.playback_mode_get_hls_streaming_session_url_request import PlaybackModeGetHlsStreamingSessionUrlRequestOrStr
from .hls_fragment_selector import HlsFragmentSelector, HlsFragmentSelectorDict


class GetHlsStreamingSessionUrlRequest(SdkBaseModel):
    stream_name: Optional[str] = Field(default=UNSET, alias="StreamName")
    """The name of the stream for which to retrieve the HLS master playlist URL. You must specify either the StreamName
    or the StreamARN."""

    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamARN")
    """The Amazon Resource Name (ARN) of the stream for which to retrieve the HLS master playlist URL. You must specify
    either the StreamName or the StreamARN."""

    playback_mode: Optional[PlaybackModeGetHlsStreamingSessionUrlRequestOrStr] = Field(
        default=UNSET, alias="PlaybackMode"
    )
    """Whether to retrieve live, live replay, or archived, on-demand data. Features of the three types of sessions
    include the following: LIVE : For sessions of this type, the HLS media playlist is continually updated with the
    latest fragments as they become available. We recommend that the media player retrieve a new playlist on a
    one-second interval. When this type of session is played in a media player, the user interface typically displays a
    "live" notification, with no scrubber control for choosing the position in the playback window to display. In LIVE
    mode, the newest available fragments are i"""

    hls_fragment_selector: Optional[HlsFragmentSelector] = Field(default=UNSET, alias="HLSFragmentSelector")
    container_format: Optional[ContainerFormatOrStr] = Field(default=UNSET, alias="ContainerFormat")
    """Specifies which format should be used for packaging the media. Specifying the FRAGMENTED_MP4 container format
    packages the media into MP4 fragments (fMP4 or CMAF). This is the recommended packaging because there is minimal
    packaging overhead. The other container format option is MPEG_TS. HLS has supported MPEG TS chunks since it was
    released and is sometimes the only supported packaging on older HLS players. MPEG TS typically has a 5-25 percent
    packaging overhead. This means MPEG TS typically requires 5-25 percent more bandwidth and cost than fMP4. The
    default is FRAGMENTED_MP4."""

    discontinuity_mode: Optional[DiscontinuityModeOrStr] = Field(default=UNSET, alias="DiscontinuityMode")
    """Specifies when flags marking discontinuities between fragments are added to the media playlists. Media players
    typically build a timeline of media content to play, based on the timestamps of each fragment. This means that if
    there is any overlap or gap between fragments (as is typical if HLSFragmentSelector is set to SERVER_TIMESTAMP), the
    media player timeline will also have small gaps between fragments in some places, and will overwrite frames in other
    places. Gaps in the media player timeline can cause playback to stall and overlaps can cause playback to be jittery.
    When there are discontin"""

    display_fragment_timestamp: Optional[DisplayFragmentTimestampGetHlsStreamingSessionUrlRequestOrStr] = Field(
        default=UNSET, alias="DisplayFragmentTimestamp"
    )
    """Specifies when the fragment start timestamps should be included in the HLS media playlist. Typically, media
    players report the playhead position as a time relative to the start of the first fragment in the playback session.
    However, when the start timestamps are included in the HLS media playlist, some media players might report the
    current playhead as an absolute time based on the fragment timestamps. This can be useful for creating a playback
    experience that shows viewers the wall-clock time of the media. The default is NEVER. When HLSFragmentSelector is
    SERVER_TIMESTAMP, the timestamps will"""

    expires: Optional[int] = Field(default=UNSET, alias="Expires")
    """The time in seconds until the requested session expires. This value can be between 300 (5 minutes) and 43200 (12
    hours). When a session expires, no new calls to GetHLSMasterPlaylist, GetHLSMediaPlaylist, GetMP4InitFragment,
    GetMP4MediaFragment, or GetTSFragment can be made for that session. The default is 300 (5 minutes)."""

    max_media_playlist_fragment_results: Optional[int] = Field(default=UNSET, alias="MaxMediaPlaylistFragmentResults")
    """The maximum number of fragments that are returned in the HLS media playlists. When the PlaybackMode is LIVE, the
    most recent fragments are returned up to this value. When the PlaybackMode is ON_DEMAND, the oldest fragments are
    returned, up to this maximum number. When there are a higher number of fragments available in a live HLS media
    playlist, video players often buffer content before starting playback. Increasing the buffer size increases the
    playback latency, but it decreases the likelihood that rebuffering will occur during playback. We recommend that a
    live HLS media playlist have a mini"""


class GetHlsStreamingSessionUrlRequestDict(TypedDict):
    stream_name: NotRequired[str]
    stream_arn: NotRequired[str]
    playback_mode: NotRequired[PlaybackModeGetHlsStreamingSessionUrlRequestOrStr]
    hls_fragment_selector: NotRequired[HlsFragmentSelectorDict]
    container_format: NotRequired[ContainerFormatOrStr]
    discontinuity_mode: NotRequired[DiscontinuityModeOrStr]
    display_fragment_timestamp: NotRequired[DisplayFragmentTimestampGetHlsStreamingSessionUrlRequestOrStr]
    expires: NotRequired[int]
    max_media_playlist_fragment_results: NotRequired[int]
