from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClientLimitExceededException(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")


class ClientLimitExceededExceptionDict(TypedDict):
    message: NotRequired[str]
