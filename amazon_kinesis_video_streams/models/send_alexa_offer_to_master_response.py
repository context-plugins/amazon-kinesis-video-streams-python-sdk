from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SendAlexaOfferToMasterResponse(SdkBaseModel):
    answer: Optional[str] = Field(default=UNSET, alias="Answer")
    """The base64-encoded SDP answer content."""


class SendAlexaOfferToMasterResponseDict(TypedDict):
    answer: NotRequired[str]
