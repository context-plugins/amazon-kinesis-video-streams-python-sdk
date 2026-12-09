from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KinesisvideoClientLimitExceededExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class KinesisvideoClientLimitExceededExceptionErrorDict(TypedDict):
    message: NotRequired[str]
