from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetMediaForFragmentListRequest(SdkBaseModel):
    stream_name: Optional[str] = Field(default=UNSET, alias="StreamName")
    """The name of the stream from which to retrieve fragment media. Specify either this parameter or the StreamARN
    parameter."""

    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamARN")
    """The Amazon Resource Name (ARN) of the stream from which to retrieve fragment media. Specify either this parameter
    or the StreamName parameter."""

    fragments: list[str] = Field(alias="Fragments")
    """A list of the numbers of fragments for which to retrieve media. You retrieve these values with ListFragments."""


class GetMediaForFragmentListRequestDict(TypedDict):
    stream_name: NotRequired[str]
    stream_arn: NotRequired[str]
    fragments: list[str]
