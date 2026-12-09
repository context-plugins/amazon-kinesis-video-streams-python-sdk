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
from ..errors.create_signaling_channel_error import (
    CreateSignalingChannelErrorBody,
    create_signaling_channel_error_mapper,
)
from ..errors.delete_signaling_channel_error import (
    DeleteSignalingChannelErrorBody,
    delete_signaling_channel_error_mapper,
)
from ..errors.describe_signaling_channel_error import (
    DescribeSignalingChannelErrorBody,
    describe_signaling_channel_error_mapper,
)
from ..errors.list_signaling_channels_error import ListSignalingChannelsErrorBody, list_signaling_channels_error_mapper
from ..models.create_signaling_channel_output import CreateSignalingChannelOutput
from ..models.create_signaling_channel_request import CreateSignalingChannelRequest, CreateSignalingChannelRequestDict
from ..models.delete_signaling_channel_request import DeleteSignalingChannelRequest, DeleteSignalingChannelRequestDict
from ..models.describe_signaling_channel_output import DescribeSignalingChannelOutput
from ..models.describe_signaling_channel_request import (
    DescribeSignalingChannelRequest,
    DescribeSignalingChannelRequestDict,
)
from ..models.list_signaling_channels_output import ListSignalingChannelsOutput
from ..models.list_signaling_channels_request import ListSignalingChannelsRequest, ListSignalingChannelsRequestDict
from ..server.server import Server


class SignalingChannels:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SignalingChannelsWithRawResponse(client, server, auth)

    def create_signaling_channel(
        self,
        *,
        body: CreateSignalingChannelRequest | CreateSignalingChannelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateSignalingChannelOutput:
        """Creates a signaling channel. CreateSignalingChannel is an asynchronous operation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountChannelLimitExceededException; ClientLimitExceededException;
                InvalidArgumentException; ResourceInUseException; TagsPerResourceExceededLimitException ``error`` is
                ``AccountChannelLimitExceededException | AccessDeniedException | RawError``."""
        return unwrap(self._with_raw_response.create_signaling_channel(body=body, request_options=request_options))

    def delete_signaling_channel(
        self,
        *,
        body: DeleteSignalingChannelRequest | DeleteSignalingChannelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a specified signaling channel. DeleteSignalingChannel is an asynchronous operation. If you don't
        specify the channel's current version, the most recent version is deleted.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientLimitExceededException; InvalidArgumentException;
                ResourceInUseException; VersionMismatchException ResourceNotFoundException ``error`` is
                ``ClientLimitExceededException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.delete_signaling_channel(body=body, request_options=request_options))

    def describe_signaling_channel(
        self,
        *,
        body: DescribeSignalingChannelRequest | DescribeSignalingChannelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeSignalingChannelOutput:
        """Returns the most current information about the signaling channel. You must specify either the name or the
        Amazon Resource Name (ARN) of the channel that you want to describe.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientLimitExceededException; InvalidArgumentException
                ResourceNotFoundException ``error`` is ``ClientLimitExceededException | AccessDeniedException |
                ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.describe_signaling_channel(body=body, request_options=request_options))

    def list_signaling_channels(
        self,
        *,
        body: ListSignalingChannelsRequest | ListSignalingChannelsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSignalingChannelsOutput:
        """Returns an array of ChannelInfo objects. Each object describes a signaling channel. To retrieve only those
        channels that satisfy a specific condition, you can specify a ChannelNameCondition.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientLimitExceededException; InvalidArgumentException ``error`` is
                ``ClientLimitExceededException | AccessDeniedException | RawError``."""
        return unwrap(self._with_raw_response.list_signaling_channels(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> SignalingChannelsWithRawResponse:
        return self._with_raw_response


class AsyncSignalingChannels:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSignalingChannelsWithRawResponse(client, server, auth)

    async def create_signaling_channel(
        self,
        *,
        body: CreateSignalingChannelRequest | CreateSignalingChannelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateSignalingChannelOutput:
        """Creates a signaling channel. CreateSignalingChannel is an asynchronous operation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountChannelLimitExceededException; ClientLimitExceededException;
                InvalidArgumentException; ResourceInUseException; TagsPerResourceExceededLimitException ``error`` is
                ``AccountChannelLimitExceededException | AccessDeniedException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_signaling_channel(body=body, request_options=request_options)
        )

    async def delete_signaling_channel(
        self,
        *,
        body: DeleteSignalingChannelRequest | DeleteSignalingChannelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a specified signaling channel. DeleteSignalingChannel is an asynchronous operation. If you don't
        specify the channel's current version, the most recent version is deleted.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientLimitExceededException; InvalidArgumentException;
                ResourceInUseException; VersionMismatchException ResourceNotFoundException ``error`` is
                ``ClientLimitExceededException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_signaling_channel(body=body, request_options=request_options)
        )

    async def describe_signaling_channel(
        self,
        *,
        body: DescribeSignalingChannelRequest | DescribeSignalingChannelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeSignalingChannelOutput:
        """Returns the most current information about the signaling channel. You must specify either the name or the
        Amazon Resource Name (ARN) of the channel that you want to describe.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientLimitExceededException; InvalidArgumentException
                ResourceNotFoundException ``error`` is ``ClientLimitExceededException | AccessDeniedException |
                ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_signaling_channel(body=body, request_options=request_options)
        )

    async def list_signaling_channels(
        self,
        *,
        body: ListSignalingChannelsRequest | ListSignalingChannelsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSignalingChannelsOutput:
        """Returns an array of ChannelInfo objects. Each object describes a signaling channel. To retrieve only those
        channels that satisfy a specific condition, you can specify a ChannelNameCondition.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientLimitExceededException; InvalidArgumentException ``error`` is
                ``ClientLimitExceededException | AccessDeniedException | RawError``."""
        return unwrap(await self._with_raw_response.list_signaling_channels(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSignalingChannelsWithRawResponse:
        return self._with_raw_response


class SignalingChannelsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_signaling_channel(
        self,
        *,
        body: CreateSignalingChannelRequest | CreateSignalingChannelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSignalingChannelOutput, CreateSignalingChannelErrorBody]:
        """Creates a signaling channel. CreateSignalingChannel is an asynchronous operation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/createSignalingChannel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateSignalingChannelRequest | CreateSignalingChannelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateSignalingChannelOutput],
            error_mapper=create_signaling_channel_error_mapper,
            request_options=request_options,
        )

    def delete_signaling_channel(
        self,
        *,
        body: DeleteSignalingChannelRequest | DeleteSignalingChannelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteSignalingChannelErrorBody]:
        """Deletes a specified signaling channel. DeleteSignalingChannel is an asynchronous operation. If you don't
        specify the channel's current version, the most recent version is deleted.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/deleteSignalingChannel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteSignalingChannelRequest | DeleteSignalingChannelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_signaling_channel_error_mapper,
            request_options=request_options,
        )

    def describe_signaling_channel(
        self,
        *,
        body: DescribeSignalingChannelRequest | DescribeSignalingChannelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeSignalingChannelOutput, DescribeSignalingChannelErrorBody]:
        """Returns the most current information about the signaling channel. You must specify either the name or the
        Amazon Resource Name (ARN) of the channel that you want to describe.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describeSignalingChannel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeSignalingChannelRequest | DescribeSignalingChannelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeSignalingChannelOutput],
            error_mapper=describe_signaling_channel_error_mapper,
            request_options=request_options,
        )

    def list_signaling_channels(
        self,
        *,
        body: ListSignalingChannelsRequest | ListSignalingChannelsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSignalingChannelsOutput, ListSignalingChannelsErrorBody]:
        """Returns an array of ChannelInfo objects. Each object describes a signaling channel. To retrieve only those
        channels that satisfy a specific condition, you can specify a ChannelNameCondition.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/listSignalingChannels"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListSignalingChannelsRequest | ListSignalingChannelsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSignalingChannelsOutput],
            error_mapper=list_signaling_channels_error_mapper,
            request_options=request_options,
        )


class AsyncSignalingChannelsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_signaling_channel(
        self,
        *,
        body: CreateSignalingChannelRequest | CreateSignalingChannelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSignalingChannelOutput, CreateSignalingChannelErrorBody]:
        """Creates a signaling channel. CreateSignalingChannel is an asynchronous operation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/createSignalingChannel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateSignalingChannelRequest | CreateSignalingChannelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateSignalingChannelOutput],
            error_mapper=create_signaling_channel_error_mapper,
            request_options=request_options,
        )

    async def delete_signaling_channel(
        self,
        *,
        body: DeleteSignalingChannelRequest | DeleteSignalingChannelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteSignalingChannelErrorBody]:
        """Deletes a specified signaling channel. DeleteSignalingChannel is an asynchronous operation. If you don't
        specify the channel's current version, the most recent version is deleted.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/deleteSignalingChannel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteSignalingChannelRequest | DeleteSignalingChannelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_signaling_channel_error_mapper,
            request_options=request_options,
        )

    async def describe_signaling_channel(
        self,
        *,
        body: DescribeSignalingChannelRequest | DescribeSignalingChannelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeSignalingChannelOutput, DescribeSignalingChannelErrorBody]:
        """Returns the most current information about the signaling channel. You must specify either the name or the
        Amazon Resource Name (ARN) of the channel that you want to describe.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describeSignalingChannel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeSignalingChannelRequest | DescribeSignalingChannelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeSignalingChannelOutput],
            error_mapper=describe_signaling_channel_error_mapper,
            request_options=request_options,
        )

    async def list_signaling_channels(
        self,
        *,
        body: ListSignalingChannelsRequest | ListSignalingChannelsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSignalingChannelsOutput, ListSignalingChannelsErrorBody]:
        """Returns an array of ChannelInfo objects. Each object describes a signaling channel. To retrieve only those
        channels that satisfy a specific condition, you can specify a ChannelNameCondition.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/listSignalingChannels"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListSignalingChannelsRequest | ListSignalingChannelsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSignalingChannelsOutput],
            error_mapper=list_signaling_channels_error_mapper,
            request_options=request_options,
        )
