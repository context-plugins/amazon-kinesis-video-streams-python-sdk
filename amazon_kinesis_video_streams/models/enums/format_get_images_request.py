from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormatGetImagesRequest(str, Enum):
    """The format that will be used to encode the image."""

    JPEG = "JPEG"
    PNG = "PNG"

    __str__ = str.__str__


FormatGetImagesRequestOrStr: TypeAlias = Annotated[
    FormatGetImagesRequest | str, open_enum_validator(FormatGetImagesRequest)
]
