from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KinesisvideoResourceNotFoundExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class KinesisvideoResourceNotFoundExceptionErrorDict(TypedDict):
    message: NotRequired[str]
