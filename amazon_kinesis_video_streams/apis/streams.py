from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_stream_error import CreateStreamErrorBody, create_stream_error_mapper
from ..errors.delete_stream_error import DeleteStreamErrorBody, delete_stream_error_mapper
from ..errors.describe_stream_error import DescribeStreamErrorBody, describe_stream_error_mapper
from ..errors.list_streams_error import ListStreamsErrorBody, list_streams_error_mapper
from ..errors.update_stream_error import UpdateStreamErrorBody, update_stream_error_mapper
from ..models.create_stream_output import CreateStreamOutput
from ..models.create_stream_request import CreateStreamRequest, CreateStreamRequestDict
from ..models.delete_stream_request import DeleteStreamRequest, DeleteStreamRequestDict
from ..models.describe_stream_output import DescribeStreamOutput
from ..models.describe_stream_request import DescribeStreamRequest, DescribeStreamRequestDict
from ..models.list_streams_output import ListStreamsOutput
from ..models.list_streams_request import ListStreamsRequest, ListStreamsRequestDict
from ..models.update_stream_request import UpdateStreamRequest, UpdateStreamRequestDict
from ..server.server import Server


class Streams:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StreamsWithRawResponse(client, server, auth)

    def create_stream(
        self,
        *,
        body: CreateStreamRequest | CreateStreamRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateStreamOutput:
        """Creates a new Kinesis video stream. When you create a new stream, Kinesis Video Streams assigns it a version
        number. When you change the stream's metadata, Kinesis Video Streams updates the version. CreateStream is an
        asynchronous operation. For information about how the service works, see How it Works. You must have permissions
        for the KinesisVideo:CreateStream action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccountStreamLimitExceededException; ClientLimitExceededException;
                DeviceStreamLimitExceededException; InvalidArgumentException; InvalidDeviceException;
                ResourceInUseException; TagsPerResourceExceededLimitException ``error`` is
                ``AccountStreamLimitExceededException | RawError``."""
        return unwrap(self._with_raw_response.create_stream(body=body, request_options=request_options))

    def delete_stream(
        self,
        *,
        body: DeleteStreamRequest | DeleteStreamRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a Kinesis video stream and the data contained in the stream. This method marks the stream for
        deletion, and makes the data in the stream inaccessible immediately. To ensure that you have the latest version
        of the stream before deleting it, you can specify the stream version. Kinesis Video Streams assigns a version to
        each stream. When you update a stream, Kinesis Video Streams assigns a new version number. To get the latest
        stream version, use the DescribeStream API. This operation requires permission for the KinesisVideo:DeleteStream
        action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; InvalidArgumentException; ResourceInUseException;
                VersionMismatchException NotAuthorizedException ResourceNotFoundException ``error`` is
                ``ClientLimitExceededException | NotAuthorizedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.delete_stream(body=body, request_options=request_options))

    def describe_stream(
        self,
        *,
        body: DescribeStreamRequest | DescribeStreamRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeStreamOutput:
        """Returns the most current information about the specified stream. You must specify either the StreamName or
        the StreamARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; InvalidArgumentException NotAuthorizedException
                ResourceNotFoundException ``error`` is ``ClientLimitExceededException | NotAuthorizedException |
                ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.describe_stream(body=body, request_options=request_options))

    def list_streams(
        self,
        *,
        body: ListStreamsRequest | ListStreamsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListStreamsOutput:
        """Returns an array of StreamInfo objects. Each object describes a stream. To retrieve only streams that satisfy
        a specific condition, you can specify a StreamNameCondition.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; InvalidArgumentException ``error`` is ``ClientLimitExceededException
                | RawError``."""
        return unwrap(self._with_raw_response.list_streams(body=body, request_options=request_options))

    def update_stream(
        self,
        *,
        body: UpdateStreamRequest | UpdateStreamRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates stream metadata, such as the device name and media type. You must provide the stream name or the
        Amazon Resource Name (ARN) of the stream. To make sure that you have the latest version of the stream before
        updating it, you can specify the stream version. Kinesis Video Streams assigns a version to each stream. When
        you update a stream, Kinesis Video Streams assigns a new version number. To get the latest stream version, use
        the DescribeStream API. UpdateStream is an asynchronous operation, and takes time to complete.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; InvalidArgumentException; ResourceInUseException;
                VersionMismatchException NotAuthorizedException ResourceNotFoundException ``error`` is
                ``ClientLimitExceededException | NotAuthorizedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.update_stream(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> StreamsWithRawResponse:
        return self._with_raw_response


class AsyncStreams:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStreamsWithRawResponse(client, server, auth)

    async def create_stream(
        self,
        *,
        body: CreateStreamRequest | CreateStreamRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateStreamOutput:
        """Creates a new Kinesis video stream. When you create a new stream, Kinesis Video Streams assigns it a version
        number. When you change the stream's metadata, Kinesis Video Streams updates the version. CreateStream is an
        asynchronous operation. For information about how the service works, see How it Works. You must have permissions
        for the KinesisVideo:CreateStream action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccountStreamLimitExceededException; ClientLimitExceededException;
                DeviceStreamLimitExceededException; InvalidArgumentException; InvalidDeviceException;
                ResourceInUseException; TagsPerResourceExceededLimitException ``error`` is
                ``AccountStreamLimitExceededException | RawError``."""
        return unwrap(await self._with_raw_response.create_stream(body=body, request_options=request_options))

    async def delete_stream(
        self,
        *,
        body: DeleteStreamRequest | DeleteStreamRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a Kinesis video stream and the data contained in the stream. This method marks the stream for
        deletion, and makes the data in the stream inaccessible immediately. To ensure that you have the latest version
        of the stream before deleting it, you can specify the stream version. Kinesis Video Streams assigns a version to
        each stream. When you update a stream, Kinesis Video Streams assigns a new version number. To get the latest
        stream version, use the DescribeStream API. This operation requires permission for the KinesisVideo:DeleteStream
        action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; InvalidArgumentException; ResourceInUseException;
                VersionMismatchException NotAuthorizedException ResourceNotFoundException ``error`` is
                ``ClientLimitExceededException | NotAuthorizedException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.delete_stream(body=body, request_options=request_options))

    async def describe_stream(
        self,
        *,
        body: DescribeStreamRequest | DescribeStreamRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeStreamOutput:
        """Returns the most current information about the specified stream. You must specify either the StreamName or
        the StreamARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; InvalidArgumentException NotAuthorizedException
                ResourceNotFoundException ``error`` is ``ClientLimitExceededException | NotAuthorizedException |
                ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.describe_stream(body=body, request_options=request_options))

    async def list_streams(
        self,
        *,
        body: ListStreamsRequest | ListStreamsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListStreamsOutput:
        """Returns an array of StreamInfo objects. Each object describes a stream. To retrieve only streams that satisfy
        a specific condition, you can specify a StreamNameCondition.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; InvalidArgumentException ``error`` is ``ClientLimitExceededException
                | RawError``."""
        return unwrap(await self._with_raw_response.list_streams(body=body, request_options=request_options))

    async def update_stream(
        self,
        *,
        body: UpdateStreamRequest | UpdateStreamRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates stream metadata, such as the device name and media type. You must provide the stream name or the
        Amazon Resource Name (ARN) of the stream. To make sure that you have the latest version of the stream before
        updating it, you can specify the stream version. Kinesis Video Streams assigns a version to each stream. When
        you update a stream, Kinesis Video Streams assigns a new version number. To get the latest stream version, use
        the DescribeStream API. UpdateStream is an asynchronous operation, and takes time to complete.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; InvalidArgumentException; ResourceInUseException;
                VersionMismatchException NotAuthorizedException ResourceNotFoundException ``error`` is
                ``ClientLimitExceededException | NotAuthorizedException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.update_stream(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncStreamsWithRawResponse:
        return self._with_raw_response


class StreamsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_stream(
        self,
        *,
        body: CreateStreamRequest | CreateStreamRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateStreamOutput, CreateStreamErrorBody]:
        """Creates a new Kinesis video stream. When you create a new stream, Kinesis Video Streams assigns it a version
        number. When you change the stream's metadata, Kinesis Video Streams updates the version. CreateStream is an
        asynchronous operation. For information about how the service works, see How it Works. You must have permissions
        for the KinesisVideo:CreateStream action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/createStream"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateStreamRequest | CreateStreamRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateStreamOutput],
            error_mapper=create_stream_error_mapper,
            request_options=request_options,
        )

    def delete_stream(
        self,
        *,
        body: DeleteStreamRequest | DeleteStreamRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteStreamErrorBody]:
        """Deletes a Kinesis video stream and the data contained in the stream. This method marks the stream for
        deletion, and makes the data in the stream inaccessible immediately. To ensure that you have the latest version
        of the stream before deleting it, you can specify the stream version. Kinesis Video Streams assigns a version to
        each stream. When you update a stream, Kinesis Video Streams assigns a new version number. To get the latest
        stream version, use the DescribeStream API. This operation requires permission for the KinesisVideo:DeleteStream
        action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/deleteStream"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteStreamRequest | DeleteStreamRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_stream_error_mapper,
            request_options=request_options,
        )

    def describe_stream(
        self,
        *,
        body: DescribeStreamRequest | DescribeStreamRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeStreamOutput, DescribeStreamErrorBody]:
        """Returns the most current information about the specified stream. You must specify either the StreamName or
        the StreamARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describeStream"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeStreamRequest | DescribeStreamRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeStreamOutput],
            error_mapper=describe_stream_error_mapper,
            request_options=request_options,
        )

    def list_streams(
        self,
        *,
        body: ListStreamsRequest | ListStreamsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStreamsOutput, ListStreamsErrorBody]:
        """Returns an array of StreamInfo objects. Each object describes a stream. To retrieve only streams that satisfy
        a specific condition, you can specify a StreamNameCondition.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/listStreams"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListStreamsRequest | ListStreamsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListStreamsOutput],
            error_mapper=list_streams_error_mapper,
            request_options=request_options,
        )

    def update_stream(
        self,
        *,
        body: UpdateStreamRequest | UpdateStreamRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateStreamErrorBody]:
        """Updates stream metadata, such as the device name and media type. You must provide the stream name or the
        Amazon Resource Name (ARN) of the stream. To make sure that you have the latest version of the stream before
        updating it, you can specify the stream version. Kinesis Video Streams assigns a version to each stream. When
        you update a stream, Kinesis Video Streams assigns a new version number. To get the latest stream version, use
        the DescribeStream API. UpdateStream is an asynchronous operation, and takes time to complete.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/updateStream"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateStreamRequest | UpdateStreamRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_stream_error_mapper,
            request_options=request_options,
        )


class AsyncStreamsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_stream(
        self,
        *,
        body: CreateStreamRequest | CreateStreamRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateStreamOutput, CreateStreamErrorBody]:
        """Creates a new Kinesis video stream. When you create a new stream, Kinesis Video Streams assigns it a version
        number. When you change the stream's metadata, Kinesis Video Streams updates the version. CreateStream is an
        asynchronous operation. For information about how the service works, see How it Works. You must have permissions
        for the KinesisVideo:CreateStream action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/createStream"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateStreamRequest | CreateStreamRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateStreamOutput],
            error_mapper=create_stream_error_mapper,
            request_options=request_options,
        )

    async def delete_stream(
        self,
        *,
        body: DeleteStreamRequest | DeleteStreamRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteStreamErrorBody]:
        """Deletes a Kinesis video stream and the data contained in the stream. This method marks the stream for
        deletion, and makes the data in the stream inaccessible immediately. To ensure that you have the latest version
        of the stream before deleting it, you can specify the stream version. Kinesis Video Streams assigns a version to
        each stream. When you update a stream, Kinesis Video Streams assigns a new version number. To get the latest
        stream version, use the DescribeStream API. This operation requires permission for the KinesisVideo:DeleteStream
        action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/deleteStream"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteStreamRequest | DeleteStreamRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_stream_error_mapper,
            request_options=request_options,
        )

    async def describe_stream(
        self,
        *,
        body: DescribeStreamRequest | DescribeStreamRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeStreamOutput, DescribeStreamErrorBody]:
        """Returns the most current information about the specified stream. You must specify either the StreamName or
        the StreamARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describeStream"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeStreamRequest | DescribeStreamRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeStreamOutput],
            error_mapper=describe_stream_error_mapper,
            request_options=request_options,
        )

    async def list_streams(
        self,
        *,
        body: ListStreamsRequest | ListStreamsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStreamsOutput, ListStreamsErrorBody]:
        """Returns an array of StreamInfo objects. Each object describes a stream. To retrieve only streams that satisfy
        a specific condition, you can specify a StreamNameCondition.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/listStreams"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListStreamsRequest | ListStreamsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListStreamsOutput],
            error_mapper=list_streams_error_mapper,
            request_options=request_options,
        )

    async def update_stream(
        self,
        *,
        body: UpdateStreamRequest | UpdateStreamRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateStreamErrorBody]:
        """Updates stream metadata, such as the device name and media type. You must provide the stream name or the
        Amazon Resource Name (ARN) of the stream. To make sure that you have the latest version of the stream before
        updating it, you can specify the stream version. Kinesis Video Streams assigns a version to each stream. When
        you update a stream, Kinesis Video Streams assigns a new version number. To get the latest stream version, use
        the DescribeStream API. UpdateStream is an asynchronous operation, and takes time to complete.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/updateStream"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateStreamRequest | UpdateStreamRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_stream_error_mapper,
            request_options=request_options,
        )
