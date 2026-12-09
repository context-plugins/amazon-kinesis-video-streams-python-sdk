from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KinesisvideoAccessDeniedExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class KinesisvideoAccessDeniedExceptionErrorDict(TypedDict):
    message: NotRequired[str]
