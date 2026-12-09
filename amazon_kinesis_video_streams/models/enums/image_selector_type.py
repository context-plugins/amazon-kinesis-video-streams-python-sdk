from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImageSelectorType(str, Enum):
    """The origin of the Server or Producer timestamps to use to generate the images."""

    SERVER_TIMESTAMP = "SERVER_TIMESTAMP"
    PRODUCER_TIMESTAMP = "PRODUCER_TIMESTAMP"

    __str__ = str.__str__


ImageSelectorTypeOrStr: TypeAlias = Annotated[ImageSelectorType | str, open_enum_validator(ImageSelectorType)]
