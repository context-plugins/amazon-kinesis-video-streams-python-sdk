from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FragmentSelectorType(str, Enum):
    """The origin of the timestamps to use (Server or Producer)."""

    PRODUCER_TIMESTAMP = "PRODUCER_TIMESTAMP"
    SERVER_TIMESTAMP = "SERVER_TIMESTAMP"

    __str__ = str.__str__


FragmentSelectorTypeOrStr: TypeAlias = Annotated[FragmentSelectorType | str, open_enum_validator(FragmentSelectorType)]
