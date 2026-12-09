from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.media_uri_type import MediaUriTypeOrStr


class MediaSourceConfig(SdkBaseModel):
    media_uri_secret_arn: str = Field(alias="MediaUriSecretArn")
    """The Amazon Web Services Secrets Manager ARN for the username and password of the camera, or a local media file
    location."""

    media_uri_type: MediaUriTypeOrStr = Field(alias="MediaUriType")
    """The Uniform Resource Identifier (URI) type. The FILE_URI value can be used to stream local media files. Preview
    only supports the RTSP_URI media source URI format ."""


class MediaSourceConfigDict(TypedDict):
    media_uri_secret_arn: str
    media_uri_type: MediaUriTypeOrStr
