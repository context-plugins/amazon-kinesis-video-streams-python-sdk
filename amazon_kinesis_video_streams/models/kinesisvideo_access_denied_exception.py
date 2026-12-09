from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KinesisvideoAccessDeniedException(SdkBaseModel):
    message: Optional[str] = UNSET


class KinesisvideoAccessDeniedExceptionDict(TypedDict):
    message: NotRequired[str]
