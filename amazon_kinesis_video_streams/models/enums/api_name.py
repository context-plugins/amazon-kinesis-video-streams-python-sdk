from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApiName(str, Enum):
    """The name of the API action for which to get an endpoint."""

    PUT_MEDIA = "PUT_MEDIA"
    GET_MEDIA = "GET_MEDIA"
    LIST_FRAGMENTS = "LIST_FRAGMENTS"
    GET_MEDIA_FOR_FRAGMENT_LIST = "GET_MEDIA_FOR_FRAGMENT_LIST"
    GET_HLS_STREAMING_SESSION_URL = "GET_HLS_STREAMING_SESSION_URL"
    GET_DASH_STREAMING_SESSION_URL = "GET_DASH_STREAMING_SESSION_URL"
    GET_CLIP = "GET_CLIP"
    GET_IMAGES = "GET_IMAGES"

    __str__ = str.__str__


ApiNameOrStr: TypeAlias = Annotated[ApiName | str, open_enum_validator(ApiName)]
