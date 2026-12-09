from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Error(str, Enum):
    """The error message shown when the image for the provided timestamp was not extracted due to a non-tryable error.
    An error will be returned if: There is no media that exists for the specified Timestamp. The media for the specified
    time does not allow an image to be extracted. In this case the media is audio only, or the incorrect media has been
    ingested."""

    NO_MEDIA = "NO_MEDIA"
    MEDIA_ERROR = "MEDIA_ERROR"

    __str__ = str.__str__


ErrorOrStr: TypeAlias = Annotated[Error | str, open_enum_validator(Error)]
