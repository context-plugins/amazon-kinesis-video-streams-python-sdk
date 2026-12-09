from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Service(str, Enum):
    """Specifies the desired service. Currently, TURN is the only valid value."""

    TURN = "TURN"

    __str__ = str.__str__


ServiceOrStr: TypeAlias = Annotated[Service | str, open_enum_validator(Service)]
