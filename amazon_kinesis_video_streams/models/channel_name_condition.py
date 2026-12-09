from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparison_operator import ComparisonOperatorOrStr


class ChannelNameCondition(SdkBaseModel):
    comparison_operator: Optional[ComparisonOperatorOrStr] = Field(default=UNSET, alias="ComparisonOperator")
    """A comparison operator. Currently, you can only specify the BEGINS_WITH operator, which finds signaling channels
    whose names begin with a given prefix."""

    comparison_value: Optional[str] = Field(default=UNSET, alias="ComparisonValue")
    """A value to compare."""


class ChannelNameConditionDict(TypedDict):
    comparison_operator: NotRequired[ComparisonOperatorOrStr]
    comparison_value: NotRequired[str]
