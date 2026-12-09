from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparisonOperatorAmazonKinesisVideoStreamsStreamsApi(str, Enum):
    """A comparison operator. Currently, you can specify only the BEGINS_WITH operator, which finds streams whose names
    start with a given prefix."""

    BEGINS_WITH = "BEGINS_WITH"

    __str__ = str.__str__


ComparisonOperatorAmazonKinesisVideoStreamsStreamsApiOrStr: TypeAlias = Annotated[
    ComparisonOperatorAmazonKinesisVideoStreamsStreamsApi | str,
    open_enum_validator(ComparisonOperatorAmazonKinesisVideoStreamsStreamsApi),
]
