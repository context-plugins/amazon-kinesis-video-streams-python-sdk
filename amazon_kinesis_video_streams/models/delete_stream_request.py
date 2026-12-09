from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteStreamRequest(SdkBaseModel):
    stream_arn: str = Field(alias="StreamARN")
    """The Amazon Resource Name (ARN) of the stream that you want to delete."""

    current_version: Optional[str] = Field(default=UNSET, alias="CurrentVersion")
    """Optional: The version of the stream that you want to delete. Specify the version as a safeguard to ensure that
    your are deleting the correct stream. To get the stream version, use the DescribeStream API. If not specified, only
    the CreationTime is checked before deleting the stream."""


class DeleteStreamRequestDict(TypedDict):
    stream_arn: str
    current_version: NotRequired[str]
