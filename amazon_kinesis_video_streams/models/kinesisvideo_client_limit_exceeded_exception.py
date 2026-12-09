from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KinesisvideoClientLimitExceededException(SdkBaseModel):
    message: Optional[str] = UNSET


class KinesisvideoClientLimitExceededExceptionDict(TypedDict):
    message: NotRequired[str]
