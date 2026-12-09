from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparisonOperator(str, Enum):
    """A comparison operator. Currently, you can only specify the BEGINS_WITH operator, which finds signaling channels
    whose names begin with a given prefix."""

    BEGINS_WITH = "BEGINS_WITH"

    __str__ = str.__str__


ComparisonOperatorOrStr: TypeAlias = Annotated[ComparisonOperator | str, open_enum_validator(ComparisonOperator)]
