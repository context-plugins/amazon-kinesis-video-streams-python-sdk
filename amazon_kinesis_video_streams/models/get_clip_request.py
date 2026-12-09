from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .clip_fragment_selector import ClipFragmentSelector, ClipFragmentSelectorDict


class GetClipRequest(SdkBaseModel):
    stream_name: Optional[str] = Field(default=UNSET, alias="StreamName")
    """The name of the stream for which to retrieve the media clip. You must specify either the StreamName or the
    StreamARN."""

    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamARN")
    """The Amazon Resource Name (ARN) of the stream for which to retrieve the media clip. You must specify either the
    StreamName or the StreamARN."""

    clip_fragment_selector: ClipFragmentSelector = Field(alias="ClipFragmentSelector")


class GetClipRequestDict(TypedDict):
    stream_name: NotRequired[str]
    stream_arn: NotRequired[str]
    clip_fragment_selector: ClipFragmentSelectorDict
