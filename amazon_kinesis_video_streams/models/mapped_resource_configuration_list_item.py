from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MappedResourceConfigurationListItem(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The type of the associated resource for the kinesis video stream."""

    arn: Optional[str] = Field(default=UNSET, alias="ARN")
    """The Amazon Resource Name (ARN) of the Kinesis Video Stream resource, associated with the stream."""


class MappedResourceConfigurationListItemDict(TypedDict):
    type_: NotRequired[str]
    arn: NotRequired[str]
