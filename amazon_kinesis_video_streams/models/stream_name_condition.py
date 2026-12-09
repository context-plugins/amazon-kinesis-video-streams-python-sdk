from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparison_operator_amazon_kinesis_video_streams_streams_api import (
    ComparisonOperatorAmazonKinesisVideoStreamsStreamsApiOrStr,
)


class StreamNameCondition(SdkBaseModel):
    comparison_operator: Optional[ComparisonOperatorAmazonKinesisVideoStreamsStreamsApiOrStr] = Field(
        default=UNSET, alias="ComparisonOperator"
    )
    """A comparison operator. Currently, you can specify only the BEGINS_WITH operator, which finds streams whose names
    start with a given prefix."""

    comparison_value: Optional[str] = Field(default=UNSET, alias="ComparisonValue")
    """A value to compare."""


class StreamNameConditionDict(TypedDict):
    comparison_operator: NotRequired[ComparisonOperatorAmazonKinesisVideoStreamsStreamsApiOrStr]
    comparison_value: NotRequired[str]
