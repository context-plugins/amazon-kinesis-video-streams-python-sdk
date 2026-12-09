from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_kinesis_video_streams_streams_api import StatusAmazonKinesisVideoStreamsStreamsApiOrStr


class StreamInfo(SdkBaseModel):
    device_name: Optional[str] = Field(default=UNSET, alias="DeviceName")
    """The name of the device that is associated with the stream."""

    stream_name: Optional[str] = Field(default=UNSET, alias="StreamName")
    """The name of the stream."""

    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamARN")
    """The Amazon Resource Name (ARN) of the stream."""

    media_type: Optional[str] = Field(default=UNSET, alias="MediaType")
    """The MediaType of the stream."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The ID of the Key Management Service (KMS) key that Kinesis Video Streams uses to encrypt data on the stream."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """The version of the stream."""

    status: Optional[StatusAmazonKinesisVideoStreamsStreamsApiOrStr] = Field(default=UNSET, alias="Status")
    """The status of the stream."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """A time stamp that indicates when the stream was created."""

    data_retention_in_hours: Optional[int] = Field(default=UNSET, alias="DataRetentionInHours")
    """How long the stream retains data, in hours."""


class StreamInfoDict(TypedDict):
    device_name: NotRequired[str]
    stream_name: NotRequired[str]
    stream_arn: NotRequired[str]
    media_type: NotRequired[str]
    kms_key_id: NotRequired[str]
    version: NotRequired[str]
    status: NotRequired[StatusAmazonKinesisVideoStreamsStreamsApiOrStr]
    creation_time: NotRequired[RFC3339DateTime]
    data_retention_in_hours: NotRequired[int]
