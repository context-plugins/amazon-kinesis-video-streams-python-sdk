from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stream_storage_configuration import StreamStorageConfiguration, StreamStorageConfigurationDict


class CreateStreamRequest(SdkBaseModel):
    device_name: Optional[str] = Field(default=UNSET, alias="DeviceName")
    """The name of the device that is writing to the stream. In the current implementation, Kinesis Video Streams
    doesn't use this name."""

    stream_name: str = Field(alias="StreamName")
    """A name for the stream that you are creating. The stream name is an identifier for the stream, and must be unique
    for each account and region."""

    media_type: Optional[str] = Field(default=UNSET, alias="MediaType")
    """The media type of the stream. Consumers of the stream can use this information when processing the stream. For
    more information about media types, see Media Types. If you choose to specify the MediaType, see Naming Requirements
    for guidelines. Example valid values include "video/h264" and "video/h264,audio/aac". This parameter is optional;
    the default value is null (or empty in JSON)."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The ID of the Key Management Service (KMS) key that you want Kinesis Video Streams to use to encrypt stream data.
    If no key ID is specified, the default, Kinesis Video-managed key (aws/kinesisvideo) is used. For more information,
    see DescribeKey."""

    data_retention_in_hours: Optional[int] = Field(default=UNSET, alias="DataRetentionInHours")
    """The number of hours that you want to retain the data in the stream. Kinesis Video Streams retains the data in a
    data store that is associated with the stream. The default value is 0, indicating that the stream does not persist
    data. The minimum is 1 hour. When the DataRetentionInHours value is 0, consumers can still consume the fragments
    that remain in the service host buffer, which has a retention time limit of 5 minutes and a retention memory limit
    of 200 MB. Fragments are removed from the buffer when either limit is reached."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """A list of tags to associate with the specified stream. Each tag is a key-value pair (the value is optional)."""

    stream_storage_configuration: Optional[StreamStorageConfiguration] = Field(
        default=UNSET, alias="StreamStorageConfiguration"
    )


class CreateStreamRequestDict(TypedDict):
    device_name: NotRequired[str]
    stream_name: str
    media_type: NotRequired[str]
    kms_key_id: NotRequired[str]
    data_retention_in_hours: NotRequired[int]
    tags: NotRequired[dict[str, str]]
    stream_storage_configuration: NotRequired[StreamStorageConfigurationDict]
