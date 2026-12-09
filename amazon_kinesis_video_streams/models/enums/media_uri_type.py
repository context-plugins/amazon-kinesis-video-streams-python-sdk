from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MediaUriType(str, Enum):
    """The Uniform Resource Identifier (URI) type. The FILE_URI value can be used to stream local media files. Preview
    only supports the RTSP_URI media source URI format ."""

    RTSP_URI = "RTSP_URI"
    FILE_URI = "FILE_URI"

    __str__ = str.__str__


MediaUriTypeOrStr: TypeAlias = Annotated[MediaUriType | str, open_enum_validator(MediaUriType)]
