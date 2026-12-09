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
from ..errors.delete_edge_configuration_error import (
    DeleteEdgeConfigurationErrorBody,
    delete_edge_configuration_error_mapper,
)
from ..errors.describe_edge_configuration_error import (
    DescribeEdgeConfigurationErrorBody,
    describe_edge_configuration_error_mapper,
)
from ..errors.describe_image_generation_configuration_error import (
    DescribeImageGenerationConfigurationErrorBody,
    describe_image_generation_configuration_error_mapper,
)
from ..errors.describe_mapped_resource_configuration_error import (
    DescribeMappedResourceConfigurationErrorBody,
    describe_mapped_resource_configuration_error_mapper,
)
from ..errors.describe_media_storage_configuration_error import (
    DescribeMediaStorageConfigurationErrorBody,
    describe_media_storage_configuration_error_mapper,
)
from ..errors.describe_notification_configuration_error import (
    DescribeNotificationConfigurationErrorBody,
    describe_notification_configuration_error_mapper,
)
from ..errors.describe_stream_storage_configuration_error import (
    DescribeStreamStorageConfigurationErrorBody,
    describe_stream_storage_configuration_error_mapper,
)
from ..errors.get_clip_error import GetClipErrorBody, get_clip_error_mapper
from ..errors.get_dash_streaming_session_url_error import (
    GetDashStreamingSessionUrlErrorBody,
    get_dash_streaming_session_url_error_mapper,
)
from ..errors.get_data_endpoint_error import GetDataEndpointErrorBody, get_data_endpoint_error_mapper
from ..errors.get_hls_streaming_session_url_error import (
    GetHlsStreamingSessionUrlErrorBody,
    get_hls_streaming_session_url_error_mapper,
)
from ..errors.get_ice_server_config_error import GetIceServerConfigErrorBody, get_ice_server_config_error_mapper
from ..errors.get_images_error import GetImagesErrorBody, get_images_error_mapper
from ..errors.get_media_error import GetMediaErrorBody, get_media_error_mapper
from ..errors.get_media_for_fragment_list_error import (
    GetMediaForFragmentListErrorBody,
    get_media_for_fragment_list_error_mapper,
)
from ..errors.get_signaling_channel_endpoint_error import (
    GetSignalingChannelEndpointErrorBody,
    get_signaling_channel_endpoint_error_mapper,
)
from ..errors.join_storage_session_as_viewer_error import (
    JoinStorageSessionAsViewerErrorBody,
    join_storage_session_as_viewer_error_mapper,
)
from ..errors.join_storage_session_error import JoinStorageSessionErrorBody, join_storage_session_error_mapper
from ..errors.list_edge_agent_configurations_error import (
    ListEdgeAgentConfigurationsErrorBody,
    list_edge_agent_configurations_error_mapper,
)
from ..errors.list_fragments_error import ListFragmentsErrorBody, list_fragments_error_mapper
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.list_tags_for_stream_error import ListTagsForStreamErrorBody, list_tags_for_stream_error_mapper
from ..errors.send_alexa_offer_to_master_error import (
    SendAlexaOfferToMasterErrorBody,
    send_alexa_offer_to_master_error_mapper,
)
from ..errors.start_edge_configuration_update_error import (
    StartEdgeConfigurationUpdateErrorBody,
    start_edge_configuration_update_error_mapper,
)
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.tag_stream_error import TagStreamErrorBody, tag_stream_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..errors.untag_stream_error import UntagStreamErrorBody, untag_stream_error_mapper
from ..errors.update_data_retention_error import UpdateDataRetentionErrorBody, update_data_retention_error_mapper
from ..errors.update_image_generation_configuration_error import (
    UpdateImageGenerationConfigurationErrorBody,
    update_image_generation_configuration_error_mapper,
)
from ..errors.update_media_storage_configuration_error import (
    UpdateMediaStorageConfigurationErrorBody,
    update_media_storage_configuration_error_mapper,
)
from ..errors.update_notification_configuration_error import (
    UpdateNotificationConfigurationErrorBody,
    update_notification_configuration_error_mapper,
)
from ..errors.update_signaling_channel_error import (
    UpdateSignalingChannelErrorBody,
    update_signaling_channel_error_mapper,
)
from ..errors.update_stream_storage_configuration_error import (
    UpdateStreamStorageConfigurationErrorBody,
    update_stream_storage_configuration_error_mapper,
)
from ..models.delete_edge_configuration_request import (
    DeleteEdgeConfigurationRequest,
    DeleteEdgeConfigurationRequestDict,
)
from ..models.describe_edge_configuration_output import DescribeEdgeConfigurationOutput
from ..models.describe_edge_configuration_request import (
    DescribeEdgeConfigurationRequest,
    DescribeEdgeConfigurationRequestDict,
)
from ..models.describe_image_generation_configuration_output import DescribeImageGenerationConfigurationOutput
from ..models.describe_image_generation_configuration_request import (
    DescribeImageGenerationConfigurationRequest,
    DescribeImageGenerationConfigurationRequestDict,
)
from ..models.describe_mapped_resource_configuration_output import DescribeMappedResourceConfigurationOutput
from ..models.describe_mapped_resource_configuration_request import (
    DescribeMappedResourceConfigurationRequest,
    DescribeMappedResourceConfigurationRequestDict,
)
from ..models.describe_media_storage_configuration_output import DescribeMediaStorageConfigurationOutput
from ..models.describe_media_storage_configuration_request import (
    DescribeMediaStorageConfigurationRequest,
    DescribeMediaStorageConfigurationRequestDict,
)
from ..models.describe_notification_configuration_output import DescribeNotificationConfigurationOutput
from ..models.describe_notification_configuration_request import (
    DescribeNotificationConfigurationRequest,
    DescribeNotificationConfigurationRequestDict,
)
from ..models.describe_stream_storage_configuration_output import DescribeStreamStorageConfigurationOutput
from ..models.describe_stream_storage_configuration_request import (
    DescribeStreamStorageConfigurationRequest,
    DescribeStreamStorageConfigurationRequestDict,
)
from ..models.get_clip_output import GetClipOutput
from ..models.get_clip_request import GetClipRequest, GetClipRequestDict
from ..models.get_dash_streaming_session_url_output import GetDashStreamingSessionUrlOutput
from ..models.get_dash_streaming_session_url_request import (
    GetDashStreamingSessionUrlRequest,
    GetDashStreamingSessionUrlRequestDict,
)
from ..models.get_data_endpoint_output import GetDataEndpointOutput
from ..models.get_data_endpoint_request import GetDataEndpointRequest, GetDataEndpointRequestDict
from ..models.get_hls_streaming_session_url_output import GetHlsStreamingSessionUrlOutput
from ..models.get_hls_streaming_session_url_request import (
    GetHlsStreamingSessionUrlRequest,
    GetHlsStreamingSessionUrlRequestDict,
)
from ..models.get_ice_server_config_response import GetIceServerConfigResponse
from ..models.get_images_output import GetImagesOutput
from ..models.get_images_request import GetImagesRequest, GetImagesRequestDict
from ..models.get_media_for_fragment_list_output import GetMediaForFragmentListOutput
from ..models.get_media_for_fragment_list_request import (
    GetMediaForFragmentListRequest,
    GetMediaForFragmentListRequestDict,
)
from ..models.get_media_output import GetMediaOutput
from ..models.get_media_request import GetMediaRequest, GetMediaRequestDict
from ..models.get_signaling_channel_endpoint_output import GetSignalingChannelEndpointOutput
from ..models.get_signaling_channel_endpoint_request import (
    GetSignalingChannelEndpointRequest,
    GetSignalingChannelEndpointRequestDict,
)
from ..models.join_storage_session_as_viewer_request import (
    JoinStorageSessionAsViewerRequest,
    JoinStorageSessionAsViewerRequestDict,
)
from ..models.join_storage_session_request import JoinStorageSessionRequest, JoinStorageSessionRequestDict
from ..models.list_edge_agent_configurations_output import ListEdgeAgentConfigurationsOutput
from ..models.list_edge_agent_configurations_request import (
    ListEdgeAgentConfigurationsRequest,
    ListEdgeAgentConfigurationsRequestDict,
)
from ..models.list_fragments_output import ListFragmentsOutput
from ..models.list_fragments_request import ListFragmentsRequest, ListFragmentsRequestDict
from ..models.list_tags_for_resource_output import ListTagsForResourceOutput
from ..models.list_tags_for_resource_request import ListTagsForResourceRequest, ListTagsForResourceRequestDict
from ..models.list_tags_for_stream_output import ListTagsForStreamOutput
from ..models.list_tags_for_stream_request import ListTagsForStreamRequest, ListTagsForStreamRequestDict
from ..models.send_alexa_offer_to_master_response import SendAlexaOfferToMasterResponse
from ..models.start_edge_configuration_update_output import StartEdgeConfigurationUpdateOutput
from ..models.start_edge_configuration_update_request import (
    StartEdgeConfigurationUpdateRequest,
    StartEdgeConfigurationUpdateRequestDict,
)
from ..models.tag_resource_request import TagResourceRequest, TagResourceRequestDict
from ..models.tag_stream_request import TagStreamRequest, TagStreamRequestDict
from ..models.untag_resource_request import UntagResourceRequest, UntagResourceRequestDict
from ..models.untag_stream_request import UntagStreamRequest, UntagStreamRequestDict
from ..models.update_data_retention_request import UpdateDataRetentionRequest, UpdateDataRetentionRequestDict
from ..models.update_image_generation_configuration_request import (
    UpdateImageGenerationConfigurationRequest,
    UpdateImageGenerationConfigurationRequestDict,
)
from ..models.update_media_storage_configuration_request import (
    UpdateMediaStorageConfigurationRequest,
    UpdateMediaStorageConfigurationRequestDict,
)
from ..models.update_notification_configuration_request import (
    UpdateNotificationConfigurationRequest,
    UpdateNotificationConfigurationRequestDict,
)
from ..models.update_signaling_channel_request import UpdateSignalingChannelRequest, UpdateSignalingChannelRequestDict
from ..models.update_stream_storage_configuration_request import (
    UpdateStreamStorageConfigurationRequest,
    UpdateStreamStorageConfigurationRequestDict,
)
from ..models.v1_get_ice_server_config_request import V1GetIceServerConfigRequest, V1GetIceServerConfigRequestDict
from ..models.v1_send_alexa_offer_to_master_request import (
    V1SendAlexaOfferToMasterRequest,
    V1SendAlexaOfferToMasterRequestDict,
)
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def delete_edge_configuration(
        self,
        *,
        body: DeleteEdgeConfigurationRequest | DeleteEdgeConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """An asynchronous API that deletes a stream’s existing edge configuration, as well as the corresponding media
        from the Edge Agent. When you invoke this API, the sync status is set to DELETING. A deletion process starts, in
        which active edge jobs are stopped and all media is deleted from the edge device. The time to delete varies,
        depending on the total amount of stored media. If the deletion process fails, the sync status changes to
        DELETE_FAILED. You will need to re-try the deletion. When the deletion process has completed successfully, the
        edge configuration is no longer accessible.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientLimitExceededException; InvalidArgumentException
                ResourceNotFoundException; StreamEdgeConfigurationNotFoundException ``error`` is
                ``ClientLimitExceededException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.delete_edge_configuration(body=body, request_options=request_options))

    def describe_edge_configuration(
        self,
        *,
        body: DescribeEdgeConfigurationRequest | DescribeEdgeConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeEdgeConfigurationOutput:
        """Describes a stream’s edge configuration that was set using the StartEdgeConfigurationUpdate API and the
        latest status of the edge agent's recorder and uploader jobs. Use this API to get the status of the
        configuration to determine if the configuration is in sync with the Edge Agent. Use this API to evaluate the
        health of the Edge Agent.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientLimitExceededException; InvalidArgumentException
                ResourceNotFoundException; StreamEdgeConfigurationNotFoundException ``error`` is
                ``ClientLimitExceededException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.describe_edge_configuration(body=body, request_options=request_options))

    def describe_image_generation_configuration(
        self,
        *,
        body: (
            DescribeImageGenerationConfigurationRequest | DescribeImageGenerationConfigurationRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeImageGenerationConfigurationOutput:
        """Gets the ImageGenerationConfiguration for a given Kinesis video stream.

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
            self._with_raw_response.describe_image_generation_configuration(body=body, request_options=request_options)
        )

    def describe_mapped_resource_configuration(
        self,
        *,
        body: DescribeMappedResourceConfigurationRequest | DescribeMappedResourceConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeMappedResourceConfigurationOutput:
        """Returns the most current information about the stream. The streamName or streamARN should be provided in the
        input.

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
            self._with_raw_response.describe_mapped_resource_configuration(body=body, request_options=request_options)
        )

    def describe_media_storage_configuration(
        self,
        *,
        body: DescribeMediaStorageConfigurationRequest | DescribeMediaStorageConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeMediaStorageConfigurationOutput:
        """Returns the most current information about the channel. Specify the ChannelName or ChannelARN in the input.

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
            self._with_raw_response.describe_media_storage_configuration(body=body, request_options=request_options)
        )

    def describe_notification_configuration(
        self,
        *,
        body: DescribeNotificationConfigurationRequest | DescribeNotificationConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeNotificationConfigurationOutput:
        """Gets the NotificationConfiguration for a given Kinesis video stream.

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
            self._with_raw_response.describe_notification_configuration(body=body, request_options=request_options)
        )

    def describe_stream_storage_configuration(
        self,
        *,
        body: DescribeStreamStorageConfigurationRequest | DescribeStreamStorageConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeStreamStorageConfigurationOutput:
        """Retrieves the current storage configuration for the specified Kinesis video stream. In the request, you must
        specify either the StreamName or the StreamARN. You must have permissions for the
        KinesisVideo:DescribeStreamStorageConfiguration action.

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
            self._with_raw_response.describe_stream_storage_configuration(body=body, request_options=request_options)
        )

    def get_clip(
        self,
        *,
        body: GetClipRequest | GetClipRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetClipOutput:
        """Downloads an MP4 file (clip) containing the archived, on-demand media from the specified video stream over
        the specified time range. Both the StreamName and the StreamARN parameters are optional, but you must specify
        either the StreamName or the StreamARN when invoking this API operation. As a prerequisite to using GetCLip API,
        you must obtain an endpoint using GetDataEndpoint, specifying GET_CLIP for the APIName parameter. An Amazon
        Kinesis video stream has the following requirements for providing data through MP4: The media must contain h.264
        or h.265 encoded video and, optionally, AAC or G.711 encoded audio. Specifically, the codec ID of track 1 should
        be V_MPEG/ISO/AVC (for h.264) or V_MPEGH/ISO/HEVC (for H.265). Optionally, the codec ID of track 2 should be
        A_AAC (for AAC) or A_MS/ACM (for G.711). Data retention must be greater than 0. The video track of each fragment
        must contain codec private data in the Advanced Video Coding (AVC) for H.264 format and HEVC for H.265 format.
        For more information, see MPEG-4 specification ISO/IEC 14496-15. For information about adapting stream data to a
        given format, see NAL Adaptation Flags. The audio track (if present) of each fragment must

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; InvalidArgumentException; InvalidCodecPrivateDataException;
                InvalidMediaFrameException; MissingCodecPrivateDataException; NoDataRetentionException;
                UnsupportedStreamMediaTypeException NotAuthorizedException ResourceNotFoundException ``error`` is
                ``ClientLimitExceededException | NotAuthorizedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.get_clip(body=body, request_options=request_options))

    def get_dash_streaming_session_url(
        self,
        *,
        body: GetDashStreamingSessionUrlRequest | GetDashStreamingSessionUrlRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetDashStreamingSessionUrlOutput:
        """Retrieves an MPEG Dynamic Adaptive Streaming over HTTP (DASH) URL for the stream. You can then open the URL
        in a media player to view the stream contents. Both the StreamName and the StreamARN parameters are optional,
        but you must specify either the StreamName or the StreamARN when invoking this API operation. An Amazon Kinesis
        video stream has the following requirements for providing data through MPEG-DASH: The media must contain h.264
        or h.265 encoded video and, optionally, AAC or G.711 encoded audio. Specifically, the codec ID of track 1 should
        be V_MPEG/ISO/AVC (for h.264) or V_MPEGH/ISO/HEVC (for H.265). Optionally, the codec ID of track 2 should be
        A_AAC (for AAC) or A_MS/ACM (for G.711). Data retention must be greater than 0. The video track of each fragment
        must contain codec private data in the Advanced Video Coding (AVC) for H.264 format and HEVC for H.265 format.
        For more information, see MPEG-4 specification ISO/IEC 14496-15. For information about adapting stream data to a
        given format, see NAL Adaptation Flags. The audio track (if present) of each fragment must contain codec private
        data in the AAC format (AAC specification ISO/IEC 13818-7) or the MS Wave format. The f

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; InvalidArgumentException; InvalidCodecPrivateDataException;
                MissingCodecPrivateDataException; NoDataRetentionException; UnsupportedStreamMediaTypeException
                NotAuthorizedException ResourceNotFoundException ``error`` is ``ClientLimitExceededException |
                NotAuthorizedException | ResourceNotFoundException | RawError``."""
        return unwrap(
            self._with_raw_response.get_dash_streaming_session_url(body=body, request_options=request_options)
        )

    def get_data_endpoint(
        self,
        *,
        body: GetDataEndpointRequest | GetDataEndpointRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetDataEndpointOutput:
        """Gets an endpoint for a specified stream for either reading or writing. Use this endpoint in your application
        to read from the specified stream (using the GetMedia or GetMediaForFragmentList operations) or write to it
        (using the PutMedia operation). The returned endpoint does not have the API name appended. The client needs to
        add the API name to the returned endpoint. In the request, specify the stream either by StreamName or StreamARN.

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
        return unwrap(self._with_raw_response.get_data_endpoint(body=body, request_options=request_options))

    def get_hls_streaming_session_url(
        self,
        *,
        body: GetHlsStreamingSessionUrlRequest | GetHlsStreamingSessionUrlRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetHlsStreamingSessionUrlOutput:
        """Retrieves an HTTP Live Streaming (HLS) URL for the stream. You can then open the URL in a browser or media
        player to view the stream contents. Both the StreamName and the StreamARN parameters are optional, but you must
        specify either the StreamName or the StreamARN when invoking this API operation. An Amazon Kinesis video stream
        has the following requirements for providing data through HLS: For streaming video, the media must contain H.264
        or H.265 encoded video and, optionally, AAC encoded audio. Specifically, the codec ID of track 1 should be
        V_MPEG/ISO/AVC (for H.264) or V_MPEG/ISO/HEVC (for H.265). Optionally, the codec ID of track 2 should be A_AAC.
        For audio only streaming, the codec ID of track 1 should be A_AAC. Data retention must be greater than 0. The
        video track of each fragment must contain codec private data in the Advanced Video Coding (AVC) for H.264 format
        or HEVC for H.265 format (MPEG-4 specification ISO/IEC 14496-15). For information about adapting stream data to
        a given format, see NAL Adaptation Flags. The audio track (if present) of each fragment must contain codec
        private data in the AAC format (AAC specification ISO/IEC 13818-7). Kinesis Video Streams HLS s

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; InvalidArgumentException; InvalidCodecPrivateDataException;
                MissingCodecPrivateDataException; NoDataRetentionException; UnsupportedStreamMediaTypeException
                NotAuthorizedException ResourceNotFoundException ``error`` is ``ClientLimitExceededException |
                NotAuthorizedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.get_hls_streaming_session_url(body=body, request_options=request_options))

    def get_ice_server_config(
        self,
        *,
        body: V1GetIceServerConfigRequest | V1GetIceServerConfigRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetIceServerConfigResponse:
        """Gets the Interactive Connectivity Establishment (ICE) server configuration information, including URIs,
        username, and password which can be used to configure the WebRTC connection. The ICE component uses this
        configuration information to setup the WebRTC connection, including authenticating with the Traversal Using
        Relays around NAT (TURN) relay server. TURN is a protocol that is used to improve the connectivity of
        peer-to-peer applications. By providing a cloud-based relay service, TURN ensures that a connection can be
        established even when one or more peers are incapable of a direct peer-to-peer connection. For more information,
        see A REST API For Access To TURN Services. You can invoke this API to establish a fallback mechanism in case
        either of the peers is unable to establish a direct peer-to-peer connection over a signaling channel. You must
        specify either a signaling channel ARN or the client ID in order to invoke this API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; InvalidArgumentException; InvalidClientException;
                SessionExpiredException NotAuthorizedException ResourceNotFoundException ``error`` is
                ``ClientLimitExceededException | NotAuthorizedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.get_ice_server_config(body=body, request_options=request_options))

    def get_images(
        self,
        *,
        body: GetImagesRequest | GetImagesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetImagesOutput:
        """Retrieves a list of images corresponding to each timestamp for a given time range, sampling interval, and
        image format configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; InvalidArgumentException; NoDataRetentionException
                NotAuthorizedException ResourceNotFoundException ``error`` is ``ClientLimitExceededException |
                NotAuthorizedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.get_images(body=body, request_options=request_options))

    def get_media(
        self,
        *,
        body: GetMediaRequest | GetMediaRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetMediaOutput:
        """Use this API to retrieve media content from a Kinesis video stream. In the request, you identify the stream
        name or stream Amazon Resource Name (ARN), and the starting chunk. Kinesis Video Streams then returns a stream
        of chunks in order by fragment number. You must first call the GetDataEndpoint API to get an endpoint. Then send
        the GetMedia requests to this endpoint using the --endpoint-url parameter. When you put media data (fragments)
        on a stream, Kinesis Video Streams stores each incoming fragment and related metadata in what is called a
        "chunk." For more information, see PutMedia. The GetMedia API returns a stream of these chunks starting from the
        chunk that you specify in the request. The following limits apply when using the GetMedia API: A client can call
        GetMedia up to five times per second per stream. Kinesis Video Streams sends media data at a rate of up to 25
        megabytes per second (or 200 megabits per second) during a GetMedia session. If an error is thrown after
        invoking a Kinesis Video Streams media API, in addition to the HTTP status code and the response body, it
        includes the following pieces of information: x-amz-ErrorType HTTP header – contains a more specific err

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; ConnectionLimitExceededException; InvalidArgumentException;
                InvalidEndpointException NotAuthorizedException ResourceNotFoundException ``error`` is
                ``ClientLimitExceededException | NotAuthorizedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.get_media(body=body, request_options=request_options))

    def get_media_for_fragment_list(
        self,
        *,
        body: GetMediaForFragmentListRequest | GetMediaForFragmentListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetMediaForFragmentListOutput:
        """Gets media for a list of fragments (specified by fragment number) from the archived data in an Amazon Kinesis
        video stream. You must first call the GetDataEndpoint API to get an endpoint. Then send the
        GetMediaForFragmentList requests to this endpoint using the --endpoint-url parameter. For limits, see Kinesis
        Video Streams Limits. If an error is thrown after invoking a Kinesis Video Streams archived media API, in
        addition to the HTTP status code and the response body, it includes the following pieces of information:
        x-amz-ErrorType HTTP header – contains a more specific error type in addition to what the HTTP status code
        provides. x-amz-RequestId HTTP header – if you want to report an issue to Amazon Web Services, the support team
        can better diagnose the problem if given the Request Id. Both the HTTP status code and the ErrorType header can
        be utilized to make programmatic decisions about whether errors are retry-able and under what conditions, as
        well as provide information on what actions the client programmer might need to take in order to successfully
        try again. For more information, see the Errors section at the bottom of this topic, as well as Common Errors.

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
        return unwrap(self._with_raw_response.get_media_for_fragment_list(body=body, request_options=request_options))

    def get_signaling_channel_endpoint(
        self,
        *,
        body: GetSignalingChannelEndpointRequest | GetSignalingChannelEndpointRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetSignalingChannelEndpointOutput:
        """Provides an endpoint for the specified signaling channel to send and receive messages. This API uses the
        SingleMasterChannelEndpointConfiguration input parameter, which consists of the Protocols and Role properties.
        Protocols is used to determine the communication mechanism. For example, if you specify WSS as the protocol,
        this API produces a secure websocket endpoint. If you specify HTTPS as the protocol, this API generates an HTTPS
        endpoint. If you specify WEBRTC as the protocol, but the signaling channel isn't configured for ingestion, you
        will receive the error InvalidArgumentException. Role determines the messaging permissions. A MASTER role
        results in this API generating an endpoint that a client can use to communicate with any of the viewers on the
        channel. A VIEWER role results in this API generating an endpoint that a client can use to communicate only with
        a MASTER.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientLimitExceededException; InvalidArgumentException;
                ResourceInUseException ResourceNotFoundException ``error`` is ``ClientLimitExceededException |
                AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(
            self._with_raw_response.get_signaling_channel_endpoint(body=body, request_options=request_options)
        )

    def join_storage_session(
        self,
        *,
        body: JoinStorageSessionRequest | JoinStorageSessionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Before using this API, you must call the GetSignalingChannelEndpoint API to request the WEBRTC endpoint. You
        then specify the endpoint and region in your JoinStorageSession API request. Join the ongoing one way-video
        and/or multi-way audio WebRTC session as a video producing device for an input channel. If there’s no existing
        session for the channel, a new streaming session needs to be created, and the Amazon Resource Name (ARN) of the
        signaling channel must be provided. Currently for the SINGLE_MASTER type, a video producing device is able to
        ingest both audio and video media into a stream. Only video producing devices can join the session and record
        media. Both audio and video tracks are currently required for WebRTC ingestion. Current requirements: Video
        track: H.264 Audio track: Opus The resulting ingested video in the Kinesis video stream will have the following
        parameters: H.264 video and AAC audio. Once a master participant has negotiated a connection through WebRTC, the
        ingested media session will be stored in the Kinesis video stream. Multiple viewers are then able to play back
        real-time media through our Playback APIs. You can also use existing Kinesis Video Streams featu

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientLimitExceededException; InvalidArgumentException
                ResourceNotFoundException ``error`` is ``KinesisvideoClientLimitExceededException |
                KinesisvideoAccessDeniedException | KinesisvideoResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.join_storage_session(body=body, request_options=request_options))

    def join_storage_session_as_viewer(
        self,
        *,
        body: JoinStorageSessionAsViewerRequest | JoinStorageSessionAsViewerRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Join the ongoing one way-video and/or multi-way audio WebRTC session as a viewer for an input channel. If
        there’s no existing session for the channel, create a new streaming session and provide the Amazon Resource Name
        (ARN) of the signaling channel (channelArn) and client id (clientId). Currently for SINGLE_MASTER type, a video
        producing device is able to ingest both audio and video media into a stream, while viewers can only ingest
        audio. Both a video producing device and viewers can join a session first and wait for other participants. While
        participants are having peer to peer conversations through WebRTC, the ingested media session will be stored
        into the Kinesis Video Stream. Multiple viewers are able to playback real-time media. Customers can also use
        existing Kinesis Video Streams features like HLS or DASH playback, Image generation, and more with ingested
        WebRTC media. If there’s an existing session with the same clientId that's found in the join session request,
        the new request takes precedence.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientLimitExceededException; InvalidArgumentException
                ResourceNotFoundException ``error`` is ``KinesisvideoClientLimitExceededException |
                KinesisvideoAccessDeniedException | KinesisvideoResourceNotFoundException | RawError``."""
        return unwrap(
            self._with_raw_response.join_storage_session_as_viewer(body=body, request_options=request_options)
        )

    def list_edge_agent_configurations(
        self,
        *,
        body: ListEdgeAgentConfigurationsRequest | ListEdgeAgentConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListEdgeAgentConfigurationsOutput:
        """Returns an array of edge configurations associated with the specified Edge Agent. In the request, you must
        specify the Edge Agent HubDeviceArn.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; InvalidArgumentException NotAuthorizedException ``error`` is
                ``ClientLimitExceededException | NotAuthorizedException | RawError``."""
        return unwrap(
            self._with_raw_response.list_edge_agent_configurations(body=body, request_options=request_options)
        )

    def list_fragments(
        self,
        *,
        body: ListFragmentsRequest | ListFragmentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFragmentsOutput:
        """Returns a list of Fragment objects from the specified stream and timestamp range within the archived data.
        Listing fragments is eventually consistent. This means that even if the producer receives an acknowledgment that
        a fragment is persisted, the result might not be returned immediately from a request to ListFragments. However,
        results are typically available in less than one second. You must first call the GetDataEndpoint API to get an
        endpoint. Then send the ListFragments requests to this endpoint using the --endpoint-url parameter. If an error
        is thrown after invoking a Kinesis Video Streams archived media API, in addition to the HTTP status code and the
        response body, it includes the following pieces of information: x-amz-ErrorType HTTP header – contains a more
        specific error type in addition to what the HTTP status code provides. x-amz-RequestId HTTP header – if you want
        to report an issue to Amazon Web Services, the support team can better diagnose the problem if given the Request
        Id. Both the HTTP status code and the ErrorType header can be utilized to make programmatic decisions about
        whether errors are retry-able and under what conditions, as well as provide information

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
        return unwrap(self._with_raw_response.list_fragments(body=body, request_options=request_options))

    def list_tags_for_resource(
        self,
        *,
        body: ListTagsForResourceRequest | ListTagsForResourceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListTagsForResourceOutput:
        """Returns a list of tags associated with the specified signaling channel.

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
        return unwrap(self._with_raw_response.list_tags_for_resource(body=body, request_options=request_options))

    def list_tags_for_stream(
        self,
        *,
        body: ListTagsForStreamRequest | ListTagsForStreamRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListTagsForStreamOutput:
        """Returns a list of tags associated with the specified stream. In the request, you must specify either the
        StreamName or the StreamARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; InvalidArgumentException; InvalidResourceFormatException
                NotAuthorizedException ResourceNotFoundException ``error`` is ``ClientLimitExceededException |
                NotAuthorizedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_stream(body=body, request_options=request_options))

    def send_alexa_offer_to_master(
        self,
        *,
        body: V1SendAlexaOfferToMasterRequest | V1SendAlexaOfferToMasterRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SendAlexaOfferToMasterResponse:
        """This API allows you to connect WebRTC-enabled devices with Alexa display devices. When invoked, it sends the
        Alexa Session Description Protocol (SDP) offer to the master peer. The offer is delivered as soon as the master
        is connected to the specified signaling channel. This API returns the SDP answer from the connected master. If
        the master is not connected to the signaling channel, redelivery requests are made until the message expires.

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
        return unwrap(self._with_raw_response.send_alexa_offer_to_master(body=body, request_options=request_options))

    def start_edge_configuration_update(
        self,
        *,
        body: StartEdgeConfigurationUpdateRequest | StartEdgeConfigurationUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartEdgeConfigurationUpdateOutput:
        """An asynchronous API that updates a stream’s existing edge configuration. The Kinesis Video Stream will sync
        the stream’s edge configuration with the Edge Agent IoT Greengrass component that runs on an IoT Hub Device,
        setup at your premise. The time to sync can vary and depends on the connectivity of the Hub Device. The
        SyncStatus will be updated as the edge configuration is acknowledged, and synced with the Edge Agent. If this
        API is invoked for the first time, a new edge configuration will be created for the stream, and the sync status
        will be set to SYNCING. You will have to wait for the sync status to reach a terminal state such as: IN_SYNC, or
        SYNC_FAILED, before using this API again. If you invoke this API during the syncing process, a
        ResourceInUseException will be thrown. The connectivity of the stream’s edge configuration and the Edge Agent
        will be retried for 15 minutes. After 15 minutes, the status will transition into the SYNC_FAILED state. To move
        an edge configuration from one device to another, use DeleteEdgeConfiguration to delete the current edge
        configuration. You can then invoke StartEdgeConfigurationUpdate with an updated Hub Device ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientLimitExceededException; InvalidArgumentException;
                NoDataRetentionException; ResourceInUseException ResourceNotFoundException ``error`` is
                ``ClientLimitExceededException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(
            self._with_raw_response.start_edge_configuration_update(body=body, request_options=request_options)
        )

    def tag_resource(
        self,
        *,
        body: TagResourceRequest | TagResourceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Adds one or more tags to a signaling channel. A tag is a key-value pair (the value is optional) that you can
        define and assign to Amazon Web Services resources. If you specify a tag that already exists, the tag value is
        replaced with the value that you specify in the request. For more information, see Using Cost Allocation Tags in
        the Billing and Cost Management and Cost Management User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientLimitExceededException; InvalidArgumentException;
                TagsPerResourceExceededLimitException ResourceNotFoundException ``error`` is
                ``ClientLimitExceededException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.tag_resource(body=body, request_options=request_options))

    def tag_stream(
        self,
        *,
        body: TagStreamRequest | TagStreamRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Adds one or more tags to a stream. A tag is a key-value pair (the value is optional) that you can define and
        assign to Amazon Web Services resources. If you specify a tag that already exists, the tag value is replaced
        with the value that you specify in the request. For more information, see Using Cost Allocation Tags in the
        Billing and Cost Management and Cost Management User Guide. You must provide either the StreamName or the
        StreamARN. This operation requires permission for the KinesisVideo:TagStream action. A Kinesis video stream can
        support up to 50 tags.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; InvalidArgumentException; InvalidResourceFormatException;
                TagsPerResourceExceededLimitException NotAuthorizedException ResourceNotFoundException ``error`` is
                ``ClientLimitExceededException | NotAuthorizedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.tag_stream(body=body, request_options=request_options))

    def untag_resource(
        self,
        *,
        body: UntagResourceRequest | UntagResourceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes one or more tags from a signaling channel. In the request, specify only a tag key or keys; don't
        specify the value. If you specify a tag key that does not exist, it's ignored.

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
        return unwrap(self._with_raw_response.untag_resource(body=body, request_options=request_options))

    def untag_stream(
        self,
        *,
        body: UntagStreamRequest | UntagStreamRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes one or more tags from a stream. In the request, specify only a tag key or keys; don't specify the
        value. If you specify a tag key that does not exist, it's ignored. In the request, you must provide the
        StreamName or StreamARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; InvalidArgumentException; InvalidResourceFormatException
                NotAuthorizedException ResourceNotFoundException ``error`` is ``ClientLimitExceededException |
                NotAuthorizedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.untag_stream(body=body, request_options=request_options))

    def update_data_retention(
        self,
        *,
        body: UpdateDataRetentionRequest | UpdateDataRetentionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Increases or decreases the stream's data retention period by the value that you specify. To indicate whether
        you want to increase or decrease the data retention period, specify the Operation parameter in the request body.
        In the request, you must specify either the StreamName or the StreamARN. This operation requires permission for
        the KinesisVideo:UpdateDataRetention action. Changing the data retention period affects the data in the stream
        as follows: If the data retention period is increased, existing data is retained for the new retention period.
        For example, if the data retention period is increased from one hour to seven hours, all existing data is
        retained for seven hours. If the data retention period is decreased, existing data is retained for the new
        retention period. For example, if the data retention period is decreased from seven hours to one hour, all
        existing data is retained for one hour, and any data older than one hour is deleted immediately.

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
        return unwrap(self._with_raw_response.update_data_retention(body=body, request_options=request_options))

    def update_image_generation_configuration(
        self,
        *,
        body: UpdateImageGenerationConfigurationRequest | UpdateImageGenerationConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the StreamInfo and ImageProcessingConfiguration fields.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientLimitExceededException; InvalidArgumentException;
                NoDataRetentionException; ResourceInUseException ResourceNotFoundException ``error`` is
                ``ClientLimitExceededException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(
            self._with_raw_response.update_image_generation_configuration(body=body, request_options=request_options)
        )

    def update_media_storage_configuration(
        self,
        *,
        body: UpdateMediaStorageConfigurationRequest | UpdateMediaStorageConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates a SignalingChannel to a stream to store the media. There are two signaling modes that you can
        specify : If StorageStatus is enabled, the data will be stored in the StreamARN provided. In order for WebRTC
        Ingestion to work, the stream must have data retention enabled. If StorageStatus is disabled, no data will be
        stored, and the StreamARN parameter will not be needed. If StorageStatus is enabled, direct peer-to-peer
        (master-viewer) connections no longer occur. Peers connect directly to the storage session. You must call the
        JoinStorageSession API to trigger an SDP offer send and establish a connection between a peer and the storage
        session.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientLimitExceededException; InvalidArgumentException;
                NoDataRetentionException; ResourceInUseException ResourceNotFoundException ``error`` is
                ``ClientLimitExceededException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(
            self._with_raw_response.update_media_storage_configuration(body=body, request_options=request_options)
        )

    def update_notification_configuration(
        self,
        *,
        body: UpdateNotificationConfigurationRequest | UpdateNotificationConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the notification information for a stream.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientLimitExceededException; InvalidArgumentException;
                NoDataRetentionException; ResourceInUseException ResourceNotFoundException ``error`` is
                ``ClientLimitExceededException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(
            self._with_raw_response.update_notification_configuration(body=body, request_options=request_options)
        )

    def update_signaling_channel(
        self,
        *,
        body: UpdateSignalingChannelRequest | UpdateSignalingChannelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the existing signaling channel. This is an asynchronous operation and takes time to complete. If the
        MessageTtlSeconds value is updated (either increased or reduced), it only applies to new messages sent via this
        channel after it's been updated. Existing messages are still expired as per the previous MessageTtlSeconds
        value.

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
        return unwrap(self._with_raw_response.update_signaling_channel(body=body, request_options=request_options))

    def update_stream_storage_configuration(
        self,
        *,
        body: UpdateStreamStorageConfigurationRequest | UpdateStreamStorageConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the storage configuration for an existing Kinesis video stream. This operation allows you to modify
        the storage tier settings for a stream, enabling you to optimize storage costs and performance based on your
        access patterns. UpdateStreamStorageConfiguration is an asynchronous operation. You must have permissions for
        the KinesisVideo:UpdateStreamStorageConfiguration action.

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
            self._with_raw_response.update_stream_storage_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def delete_edge_configuration(
        self,
        *,
        body: DeleteEdgeConfigurationRequest | DeleteEdgeConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """An asynchronous API that deletes a stream’s existing edge configuration, as well as the corresponding media
        from the Edge Agent. When you invoke this API, the sync status is set to DELETING. A deletion process starts, in
        which active edge jobs are stopped and all media is deleted from the edge device. The time to delete varies,
        depending on the total amount of stored media. If the deletion process fails, the sync status changes to
        DELETE_FAILED. You will need to re-try the deletion. When the deletion process has completed successfully, the
        edge configuration is no longer accessible.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientLimitExceededException; InvalidArgumentException
                ResourceNotFoundException; StreamEdgeConfigurationNotFoundException ``error`` is
                ``ClientLimitExceededException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_edge_configuration(body=body, request_options=request_options)
        )

    async def describe_edge_configuration(
        self,
        *,
        body: DescribeEdgeConfigurationRequest | DescribeEdgeConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeEdgeConfigurationOutput:
        """Describes a stream’s edge configuration that was set using the StartEdgeConfigurationUpdate API and the
        latest status of the edge agent's recorder and uploader jobs. Use this API to get the status of the
        configuration to determine if the configuration is in sync with the Edge Agent. Use this API to evaluate the
        health of the Edge Agent.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientLimitExceededException; InvalidArgumentException
                ResourceNotFoundException; StreamEdgeConfigurationNotFoundException ``error`` is
                ``ClientLimitExceededException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_edge_configuration(body=body, request_options=request_options)
        )

    async def describe_image_generation_configuration(
        self,
        *,
        body: (
            DescribeImageGenerationConfigurationRequest | DescribeImageGenerationConfigurationRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeImageGenerationConfigurationOutput:
        """Gets the ImageGenerationConfiguration for a given Kinesis video stream.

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
            await self._with_raw_response.describe_image_generation_configuration(
                body=body, request_options=request_options
            ),
        )

    async def describe_mapped_resource_configuration(
        self,
        *,
        body: DescribeMappedResourceConfigurationRequest | DescribeMappedResourceConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeMappedResourceConfigurationOutput:
        """Returns the most current information about the stream. The streamName or streamARN should be provided in the
        input.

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
            await self._with_raw_response.describe_mapped_resource_configuration(
                body=body, request_options=request_options
            ),
        )

    async def describe_media_storage_configuration(
        self,
        *,
        body: DescribeMediaStorageConfigurationRequest | DescribeMediaStorageConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeMediaStorageConfigurationOutput:
        """Returns the most current information about the channel. Specify the ChannelName or ChannelARN in the input.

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
            await self._with_raw_response.describe_media_storage_configuration(
                body=body, request_options=request_options
            ),
        )

    async def describe_notification_configuration(
        self,
        *,
        body: DescribeNotificationConfigurationRequest | DescribeNotificationConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeNotificationConfigurationOutput:
        """Gets the NotificationConfiguration for a given Kinesis video stream.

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
            await self._with_raw_response.describe_notification_configuration(
                body=body, request_options=request_options
            ),
        )

    async def describe_stream_storage_configuration(
        self,
        *,
        body: DescribeStreamStorageConfigurationRequest | DescribeStreamStorageConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeStreamStorageConfigurationOutput:
        """Retrieves the current storage configuration for the specified Kinesis video stream. In the request, you must
        specify either the StreamName or the StreamARN. You must have permissions for the
        KinesisVideo:DescribeStreamStorageConfiguration action.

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
            await self._with_raw_response.describe_stream_storage_configuration(
                body=body, request_options=request_options
            ),
        )

    async def get_clip(
        self,
        *,
        body: GetClipRequest | GetClipRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetClipOutput:
        """Downloads an MP4 file (clip) containing the archived, on-demand media from the specified video stream over
        the specified time range. Both the StreamName and the StreamARN parameters are optional, but you must specify
        either the StreamName or the StreamARN when invoking this API operation. As a prerequisite to using GetCLip API,
        you must obtain an endpoint using GetDataEndpoint, specifying GET_CLIP for the APIName parameter. An Amazon
        Kinesis video stream has the following requirements for providing data through MP4: The media must contain h.264
        or h.265 encoded video and, optionally, AAC or G.711 encoded audio. Specifically, the codec ID of track 1 should
        be V_MPEG/ISO/AVC (for h.264) or V_MPEGH/ISO/HEVC (for H.265). Optionally, the codec ID of track 2 should be
        A_AAC (for AAC) or A_MS/ACM (for G.711). Data retention must be greater than 0. The video track of each fragment
        must contain codec private data in the Advanced Video Coding (AVC) for H.264 format and HEVC for H.265 format.
        For more information, see MPEG-4 specification ISO/IEC 14496-15. For information about adapting stream data to a
        given format, see NAL Adaptation Flags. The audio track (if present) of each fragment must

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; InvalidArgumentException; InvalidCodecPrivateDataException;
                InvalidMediaFrameException; MissingCodecPrivateDataException; NoDataRetentionException;
                UnsupportedStreamMediaTypeException NotAuthorizedException ResourceNotFoundException ``error`` is
                ``ClientLimitExceededException | NotAuthorizedException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.get_clip(body=body, request_options=request_options))

    async def get_dash_streaming_session_url(
        self,
        *,
        body: GetDashStreamingSessionUrlRequest | GetDashStreamingSessionUrlRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetDashStreamingSessionUrlOutput:
        """Retrieves an MPEG Dynamic Adaptive Streaming over HTTP (DASH) URL for the stream. You can then open the URL
        in a media player to view the stream contents. Both the StreamName and the StreamARN parameters are optional,
        but you must specify either the StreamName or the StreamARN when invoking this API operation. An Amazon Kinesis
        video stream has the following requirements for providing data through MPEG-DASH: The media must contain h.264
        or h.265 encoded video and, optionally, AAC or G.711 encoded audio. Specifically, the codec ID of track 1 should
        be V_MPEG/ISO/AVC (for h.264) or V_MPEGH/ISO/HEVC (for H.265). Optionally, the codec ID of track 2 should be
        A_AAC (for AAC) or A_MS/ACM (for G.711). Data retention must be greater than 0. The video track of each fragment
        must contain codec private data in the Advanced Video Coding (AVC) for H.264 format and HEVC for H.265 format.
        For more information, see MPEG-4 specification ISO/IEC 14496-15. For information about adapting stream data to a
        given format, see NAL Adaptation Flags. The audio track (if present) of each fragment must contain codec private
        data in the AAC format (AAC specification ISO/IEC 13818-7) or the MS Wave format. The f

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; InvalidArgumentException; InvalidCodecPrivateDataException;
                MissingCodecPrivateDataException; NoDataRetentionException; UnsupportedStreamMediaTypeException
                NotAuthorizedException ResourceNotFoundException ``error`` is ``ClientLimitExceededException |
                NotAuthorizedException | ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_dash_streaming_session_url(body=body, request_options=request_options)
        )

    async def get_data_endpoint(
        self,
        *,
        body: GetDataEndpointRequest | GetDataEndpointRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetDataEndpointOutput:
        """Gets an endpoint for a specified stream for either reading or writing. Use this endpoint in your application
        to read from the specified stream (using the GetMedia or GetMediaForFragmentList operations) or write to it
        (using the PutMedia operation). The returned endpoint does not have the API name appended. The client needs to
        add the API name to the returned endpoint. In the request, specify the stream either by StreamName or StreamARN.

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
        return unwrap(await self._with_raw_response.get_data_endpoint(body=body, request_options=request_options))

    async def get_hls_streaming_session_url(
        self,
        *,
        body: GetHlsStreamingSessionUrlRequest | GetHlsStreamingSessionUrlRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetHlsStreamingSessionUrlOutput:
        """Retrieves an HTTP Live Streaming (HLS) URL for the stream. You can then open the URL in a browser or media
        player to view the stream contents. Both the StreamName and the StreamARN parameters are optional, but you must
        specify either the StreamName or the StreamARN when invoking this API operation. An Amazon Kinesis video stream
        has the following requirements for providing data through HLS: For streaming video, the media must contain H.264
        or H.265 encoded video and, optionally, AAC encoded audio. Specifically, the codec ID of track 1 should be
        V_MPEG/ISO/AVC (for H.264) or V_MPEG/ISO/HEVC (for H.265). Optionally, the codec ID of track 2 should be A_AAC.
        For audio only streaming, the codec ID of track 1 should be A_AAC. Data retention must be greater than 0. The
        video track of each fragment must contain codec private data in the Advanced Video Coding (AVC) for H.264 format
        or HEVC for H.265 format (MPEG-4 specification ISO/IEC 14496-15). For information about adapting stream data to
        a given format, see NAL Adaptation Flags. The audio track (if present) of each fragment must contain codec
        private data in the AAC format (AAC specification ISO/IEC 13818-7). Kinesis Video Streams HLS s

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; InvalidArgumentException; InvalidCodecPrivateDataException;
                MissingCodecPrivateDataException; NoDataRetentionException; UnsupportedStreamMediaTypeException
                NotAuthorizedException ResourceNotFoundException ``error`` is ``ClientLimitExceededException |
                NotAuthorizedException | ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hls_streaming_session_url(body=body, request_options=request_options)
        )

    async def get_ice_server_config(
        self,
        *,
        body: V1GetIceServerConfigRequest | V1GetIceServerConfigRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetIceServerConfigResponse:
        """Gets the Interactive Connectivity Establishment (ICE) server configuration information, including URIs,
        username, and password which can be used to configure the WebRTC connection. The ICE component uses this
        configuration information to setup the WebRTC connection, including authenticating with the Traversal Using
        Relays around NAT (TURN) relay server. TURN is a protocol that is used to improve the connectivity of
        peer-to-peer applications. By providing a cloud-based relay service, TURN ensures that a connection can be
        established even when one or more peers are incapable of a direct peer-to-peer connection. For more information,
        see A REST API For Access To TURN Services. You can invoke this API to establish a fallback mechanism in case
        either of the peers is unable to establish a direct peer-to-peer connection over a signaling channel. You must
        specify either a signaling channel ARN or the client ID in order to invoke this API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; InvalidArgumentException; InvalidClientException;
                SessionExpiredException NotAuthorizedException ResourceNotFoundException ``error`` is
                ``ClientLimitExceededException | NotAuthorizedException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.get_ice_server_config(body=body, request_options=request_options))

    async def get_images(
        self,
        *,
        body: GetImagesRequest | GetImagesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetImagesOutput:
        """Retrieves a list of images corresponding to each timestamp for a given time range, sampling interval, and
        image format configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; InvalidArgumentException; NoDataRetentionException
                NotAuthorizedException ResourceNotFoundException ``error`` is ``ClientLimitExceededException |
                NotAuthorizedException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.get_images(body=body, request_options=request_options))

    async def get_media(
        self,
        *,
        body: GetMediaRequest | GetMediaRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetMediaOutput:
        """Use this API to retrieve media content from a Kinesis video stream. In the request, you identify the stream
        name or stream Amazon Resource Name (ARN), and the starting chunk. Kinesis Video Streams then returns a stream
        of chunks in order by fragment number. You must first call the GetDataEndpoint API to get an endpoint. Then send
        the GetMedia requests to this endpoint using the --endpoint-url parameter. When you put media data (fragments)
        on a stream, Kinesis Video Streams stores each incoming fragment and related metadata in what is called a
        "chunk." For more information, see PutMedia. The GetMedia API returns a stream of these chunks starting from the
        chunk that you specify in the request. The following limits apply when using the GetMedia API: A client can call
        GetMedia up to five times per second per stream. Kinesis Video Streams sends media data at a rate of up to 25
        megabytes per second (or 200 megabits per second) during a GetMedia session. If an error is thrown after
        invoking a Kinesis Video Streams media API, in addition to the HTTP status code and the response body, it
        includes the following pieces of information: x-amz-ErrorType HTTP header – contains a more specific err

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; ConnectionLimitExceededException; InvalidArgumentException;
                InvalidEndpointException NotAuthorizedException ResourceNotFoundException ``error`` is
                ``ClientLimitExceededException | NotAuthorizedException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.get_media(body=body, request_options=request_options))

    async def get_media_for_fragment_list(
        self,
        *,
        body: GetMediaForFragmentListRequest | GetMediaForFragmentListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetMediaForFragmentListOutput:
        """Gets media for a list of fragments (specified by fragment number) from the archived data in an Amazon Kinesis
        video stream. You must first call the GetDataEndpoint API to get an endpoint. Then send the
        GetMediaForFragmentList requests to this endpoint using the --endpoint-url parameter. For limits, see Kinesis
        Video Streams Limits. If an error is thrown after invoking a Kinesis Video Streams archived media API, in
        addition to the HTTP status code and the response body, it includes the following pieces of information:
        x-amz-ErrorType HTTP header – contains a more specific error type in addition to what the HTTP status code
        provides. x-amz-RequestId HTTP header – if you want to report an issue to Amazon Web Services, the support team
        can better diagnose the problem if given the Request Id. Both the HTTP status code and the ErrorType header can
        be utilized to make programmatic decisions about whether errors are retry-able and under what conditions, as
        well as provide information on what actions the client programmer might need to take in order to successfully
        try again. For more information, see the Errors section at the bottom of this topic, as well as Common Errors.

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
        return unwrap(
            await self._with_raw_response.get_media_for_fragment_list(body=body, request_options=request_options)
        )

    async def get_signaling_channel_endpoint(
        self,
        *,
        body: GetSignalingChannelEndpointRequest | GetSignalingChannelEndpointRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetSignalingChannelEndpointOutput:
        """Provides an endpoint for the specified signaling channel to send and receive messages. This API uses the
        SingleMasterChannelEndpointConfiguration input parameter, which consists of the Protocols and Role properties.
        Protocols is used to determine the communication mechanism. For example, if you specify WSS as the protocol,
        this API produces a secure websocket endpoint. If you specify HTTPS as the protocol, this API generates an HTTPS
        endpoint. If you specify WEBRTC as the protocol, but the signaling channel isn't configured for ingestion, you
        will receive the error InvalidArgumentException. Role determines the messaging permissions. A MASTER role
        results in this API generating an endpoint that a client can use to communicate with any of the viewers on the
        channel. A VIEWER role results in this API generating an endpoint that a client can use to communicate only with
        a MASTER.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientLimitExceededException; InvalidArgumentException;
                ResourceInUseException ResourceNotFoundException ``error`` is ``ClientLimitExceededException |
                AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_signaling_channel_endpoint(body=body, request_options=request_options)
        )

    async def join_storage_session(
        self,
        *,
        body: JoinStorageSessionRequest | JoinStorageSessionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Before using this API, you must call the GetSignalingChannelEndpoint API to request the WEBRTC endpoint. You
        then specify the endpoint and region in your JoinStorageSession API request. Join the ongoing one way-video
        and/or multi-way audio WebRTC session as a video producing device for an input channel. If there’s no existing
        session for the channel, a new streaming session needs to be created, and the Amazon Resource Name (ARN) of the
        signaling channel must be provided. Currently for the SINGLE_MASTER type, a video producing device is able to
        ingest both audio and video media into a stream. Only video producing devices can join the session and record
        media. Both audio and video tracks are currently required for WebRTC ingestion. Current requirements: Video
        track: H.264 Audio track: Opus The resulting ingested video in the Kinesis video stream will have the following
        parameters: H.264 video and AAC audio. Once a master participant has negotiated a connection through WebRTC, the
        ingested media session will be stored in the Kinesis video stream. Multiple viewers are then able to play back
        real-time media through our Playback APIs. You can also use existing Kinesis Video Streams featu

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientLimitExceededException; InvalidArgumentException
                ResourceNotFoundException ``error`` is ``KinesisvideoClientLimitExceededException |
                KinesisvideoAccessDeniedException | KinesisvideoResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.join_storage_session(body=body, request_options=request_options))

    async def join_storage_session_as_viewer(
        self,
        *,
        body: JoinStorageSessionAsViewerRequest | JoinStorageSessionAsViewerRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Join the ongoing one way-video and/or multi-way audio WebRTC session as a viewer for an input channel. If
        there’s no existing session for the channel, create a new streaming session and provide the Amazon Resource Name
        (ARN) of the signaling channel (channelArn) and client id (clientId). Currently for SINGLE_MASTER type, a video
        producing device is able to ingest both audio and video media into a stream, while viewers can only ingest
        audio. Both a video producing device and viewers can join a session first and wait for other participants. While
        participants are having peer to peer conversations through WebRTC, the ingested media session will be stored
        into the Kinesis Video Stream. Multiple viewers are able to playback real-time media. Customers can also use
        existing Kinesis Video Streams features like HLS or DASH playback, Image generation, and more with ingested
        WebRTC media. If there’s an existing session with the same clientId that's found in the join session request,
        the new request takes precedence.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientLimitExceededException; InvalidArgumentException
                ResourceNotFoundException ``error`` is ``KinesisvideoClientLimitExceededException |
                KinesisvideoAccessDeniedException | KinesisvideoResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.join_storage_session_as_viewer(body=body, request_options=request_options)
        )

    async def list_edge_agent_configurations(
        self,
        *,
        body: ListEdgeAgentConfigurationsRequest | ListEdgeAgentConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListEdgeAgentConfigurationsOutput:
        """Returns an array of edge configurations associated with the specified Edge Agent. In the request, you must
        specify the Edge Agent HubDeviceArn.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; InvalidArgumentException NotAuthorizedException ``error`` is
                ``ClientLimitExceededException | NotAuthorizedException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_edge_agent_configurations(body=body, request_options=request_options)
        )

    async def list_fragments(
        self,
        *,
        body: ListFragmentsRequest | ListFragmentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFragmentsOutput:
        """Returns a list of Fragment objects from the specified stream and timestamp range within the archived data.
        Listing fragments is eventually consistent. This means that even if the producer receives an acknowledgment that
        a fragment is persisted, the result might not be returned immediately from a request to ListFragments. However,
        results are typically available in less than one second. You must first call the GetDataEndpoint API to get an
        endpoint. Then send the ListFragments requests to this endpoint using the --endpoint-url parameter. If an error
        is thrown after invoking a Kinesis Video Streams archived media API, in addition to the HTTP status code and the
        response body, it includes the following pieces of information: x-amz-ErrorType HTTP header – contains a more
        specific error type in addition to what the HTTP status code provides. x-amz-RequestId HTTP header – if you want
        to report an issue to Amazon Web Services, the support team can better diagnose the problem if given the Request
        Id. Both the HTTP status code and the ErrorType header can be utilized to make programmatic decisions about
        whether errors are retry-able and under what conditions, as well as provide information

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
        return unwrap(await self._with_raw_response.list_fragments(body=body, request_options=request_options))

    async def list_tags_for_resource(
        self,
        *,
        body: ListTagsForResourceRequest | ListTagsForResourceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListTagsForResourceOutput:
        """Returns a list of tags associated with the specified signaling channel.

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
        return unwrap(await self._with_raw_response.list_tags_for_resource(body=body, request_options=request_options))

    async def list_tags_for_stream(
        self,
        *,
        body: ListTagsForStreamRequest | ListTagsForStreamRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListTagsForStreamOutput:
        """Returns a list of tags associated with the specified stream. In the request, you must specify either the
        StreamName or the StreamARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; InvalidArgumentException; InvalidResourceFormatException
                NotAuthorizedException ResourceNotFoundException ``error`` is ``ClientLimitExceededException |
                NotAuthorizedException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.list_tags_for_stream(body=body, request_options=request_options))

    async def send_alexa_offer_to_master(
        self,
        *,
        body: V1SendAlexaOfferToMasterRequest | V1SendAlexaOfferToMasterRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SendAlexaOfferToMasterResponse:
        """This API allows you to connect WebRTC-enabled devices with Alexa display devices. When invoked, it sends the
        Alexa Session Description Protocol (SDP) offer to the master peer. The offer is delivered as soon as the master
        is connected to the specified signaling channel. This API returns the SDP answer from the connected master. If
        the master is not connected to the signaling channel, redelivery requests are made until the message expires.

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
        return unwrap(
            await self._with_raw_response.send_alexa_offer_to_master(body=body, request_options=request_options)
        )

    async def start_edge_configuration_update(
        self,
        *,
        body: StartEdgeConfigurationUpdateRequest | StartEdgeConfigurationUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartEdgeConfigurationUpdateOutput:
        """An asynchronous API that updates a stream’s existing edge configuration. The Kinesis Video Stream will sync
        the stream’s edge configuration with the Edge Agent IoT Greengrass component that runs on an IoT Hub Device,
        setup at your premise. The time to sync can vary and depends on the connectivity of the Hub Device. The
        SyncStatus will be updated as the edge configuration is acknowledged, and synced with the Edge Agent. If this
        API is invoked for the first time, a new edge configuration will be created for the stream, and the sync status
        will be set to SYNCING. You will have to wait for the sync status to reach a terminal state such as: IN_SYNC, or
        SYNC_FAILED, before using this API again. If you invoke this API during the syncing process, a
        ResourceInUseException will be thrown. The connectivity of the stream’s edge configuration and the Edge Agent
        will be retried for 15 minutes. After 15 minutes, the status will transition into the SYNC_FAILED state. To move
        an edge configuration from one device to another, use DeleteEdgeConfiguration to delete the current edge
        configuration. You can then invoke StartEdgeConfigurationUpdate with an updated Hub Device ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientLimitExceededException; InvalidArgumentException;
                NoDataRetentionException; ResourceInUseException ResourceNotFoundException ``error`` is
                ``ClientLimitExceededException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_edge_configuration_update(body=body, request_options=request_options)
        )

    async def tag_resource(
        self,
        *,
        body: TagResourceRequest | TagResourceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Adds one or more tags to a signaling channel. A tag is a key-value pair (the value is optional) that you can
        define and assign to Amazon Web Services resources. If you specify a tag that already exists, the tag value is
        replaced with the value that you specify in the request. For more information, see Using Cost Allocation Tags in
        the Billing and Cost Management and Cost Management User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientLimitExceededException; InvalidArgumentException;
                TagsPerResourceExceededLimitException ResourceNotFoundException ``error`` is
                ``ClientLimitExceededException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(body=body, request_options=request_options))

    async def tag_stream(
        self,
        *,
        body: TagStreamRequest | TagStreamRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Adds one or more tags to a stream. A tag is a key-value pair (the value is optional) that you can define and
        assign to Amazon Web Services resources. If you specify a tag that already exists, the tag value is replaced
        with the value that you specify in the request. For more information, see Using Cost Allocation Tags in the
        Billing and Cost Management and Cost Management User Guide. You must provide either the StreamName or the
        StreamARN. This operation requires permission for the KinesisVideo:TagStream action. A Kinesis video stream can
        support up to 50 tags.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; InvalidArgumentException; InvalidResourceFormatException;
                TagsPerResourceExceededLimitException NotAuthorizedException ResourceNotFoundException ``error`` is
                ``ClientLimitExceededException | NotAuthorizedException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.tag_stream(body=body, request_options=request_options))

    async def untag_resource(
        self,
        *,
        body: UntagResourceRequest | UntagResourceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes one or more tags from a signaling channel. In the request, specify only a tag key or keys; don't
        specify the value. If you specify a tag key that does not exist, it's ignored.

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
        return unwrap(await self._with_raw_response.untag_resource(body=body, request_options=request_options))

    async def untag_stream(
        self,
        *,
        body: UntagStreamRequest | UntagStreamRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes one or more tags from a stream. In the request, specify only a tag key or keys; don't specify the
        value. If you specify a tag key that does not exist, it's ignored. In the request, you must provide the
        StreamName or StreamARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientLimitExceededException; InvalidArgumentException; InvalidResourceFormatException
                NotAuthorizedException ResourceNotFoundException ``error`` is ``ClientLimitExceededException |
                NotAuthorizedException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.untag_stream(body=body, request_options=request_options))

    async def update_data_retention(
        self,
        *,
        body: UpdateDataRetentionRequest | UpdateDataRetentionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Increases or decreases the stream's data retention period by the value that you specify. To indicate whether
        you want to increase or decrease the data retention period, specify the Operation parameter in the request body.
        In the request, you must specify either the StreamName or the StreamARN. This operation requires permission for
        the KinesisVideo:UpdateDataRetention action. Changing the data retention period affects the data in the stream
        as follows: If the data retention period is increased, existing data is retained for the new retention period.
        For example, if the data retention period is increased from one hour to seven hours, all existing data is
        retained for seven hours. If the data retention period is decreased, existing data is retained for the new
        retention period. For example, if the data retention period is decreased from seven hours to one hour, all
        existing data is retained for one hour, and any data older than one hour is deleted immediately.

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
        return unwrap(await self._with_raw_response.update_data_retention(body=body, request_options=request_options))

    async def update_image_generation_configuration(
        self,
        *,
        body: UpdateImageGenerationConfigurationRequest | UpdateImageGenerationConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the StreamInfo and ImageProcessingConfiguration fields.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientLimitExceededException; InvalidArgumentException;
                NoDataRetentionException; ResourceInUseException ResourceNotFoundException ``error`` is
                ``ClientLimitExceededException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_image_generation_configuration(
                body=body, request_options=request_options
            ),
        )

    async def update_media_storage_configuration(
        self,
        *,
        body: UpdateMediaStorageConfigurationRequest | UpdateMediaStorageConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates a SignalingChannel to a stream to store the media. There are two signaling modes that you can
        specify : If StorageStatus is enabled, the data will be stored in the StreamARN provided. In order for WebRTC
        Ingestion to work, the stream must have data retention enabled. If StorageStatus is disabled, no data will be
        stored, and the StreamARN parameter will not be needed. If StorageStatus is enabled, direct peer-to-peer
        (master-viewer) connections no longer occur. Peers connect directly to the storage session. You must call the
        JoinStorageSession API to trigger an SDP offer send and establish a connection between a peer and the storage
        session.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientLimitExceededException; InvalidArgumentException;
                NoDataRetentionException; ResourceInUseException ResourceNotFoundException ``error`` is
                ``ClientLimitExceededException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_media_storage_configuration(body=body, request_options=request_options)
        )

    async def update_notification_configuration(
        self,
        *,
        body: UpdateNotificationConfigurationRequest | UpdateNotificationConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the notification information for a stream.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientLimitExceededException; InvalidArgumentException;
                NoDataRetentionException; ResourceInUseException ResourceNotFoundException ``error`` is
                ``ClientLimitExceededException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_notification_configuration(body=body, request_options=request_options)
        )

    async def update_signaling_channel(
        self,
        *,
        body: UpdateSignalingChannelRequest | UpdateSignalingChannelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the existing signaling channel. This is an asynchronous operation and takes time to complete. If the
        MessageTtlSeconds value is updated (either increased or reduced), it only applies to new messages sent via this
        channel after it's been updated. Existing messages are still expired as per the previous MessageTtlSeconds
        value.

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
            await self._with_raw_response.update_signaling_channel(body=body, request_options=request_options)
        )

    async def update_stream_storage_configuration(
        self,
        *,
        body: UpdateStreamStorageConfigurationRequest | UpdateStreamStorageConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the storage configuration for an existing Kinesis video stream. This operation allows you to modify
        the storage tier settings for a stream, enabling you to optimize storage costs and performance based on your
        access patterns. UpdateStreamStorageConfiguration is an asynchronous operation. You must have permissions for
        the KinesisVideo:UpdateStreamStorageConfiguration action.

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
            await self._with_raw_response.update_stream_storage_configuration(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_edge_configuration(
        self,
        *,
        body: DeleteEdgeConfigurationRequest | DeleteEdgeConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteEdgeConfigurationErrorBody]:
        """An asynchronous API that deletes a stream’s existing edge configuration, as well as the corresponding media
        from the Edge Agent. When you invoke this API, the sync status is set to DELETING. A deletion process starts, in
        which active edge jobs are stopped and all media is deleted from the edge device. The time to delete varies,
        depending on the total amount of stored media. If the deletion process fails, the sync status changes to
        DELETE_FAILED. You will need to re-try the deletion. When the deletion process has completed successfully, the
        edge configuration is no longer accessible.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/deleteEdgeConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteEdgeConfigurationRequest | DeleteEdgeConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_edge_configuration_error_mapper,
            request_options=request_options,
        )

    def describe_edge_configuration(
        self,
        *,
        body: DescribeEdgeConfigurationRequest | DescribeEdgeConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeEdgeConfigurationOutput, DescribeEdgeConfigurationErrorBody]:
        """Describes a stream’s edge configuration that was set using the StartEdgeConfigurationUpdate API and the
        latest status of the edge agent's recorder and uploader jobs. Use this API to get the status of the
        configuration to determine if the configuration is in sync with the Edge Agent. Use this API to evaluate the
        health of the Edge Agent.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describeEdgeConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeEdgeConfigurationRequest | DescribeEdgeConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeEdgeConfigurationOutput],
            error_mapper=describe_edge_configuration_error_mapper,
            request_options=request_options,
        )

    def describe_image_generation_configuration(
        self,
        *,
        body: (
            DescribeImageGenerationConfigurationRequest | DescribeImageGenerationConfigurationRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeImageGenerationConfigurationOutput, DescribeImageGenerationConfigurationErrorBody]:
        """Gets the ImageGenerationConfiguration for a given Kinesis video stream.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describeImageGenerationConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DescribeImageGenerationConfigurationRequest | DescribeImageGenerationConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeImageGenerationConfigurationOutput],
            error_mapper=describe_image_generation_configuration_error_mapper,
            request_options=request_options,
        )

    def describe_mapped_resource_configuration(
        self,
        *,
        body: DescribeMappedResourceConfigurationRequest | DescribeMappedResourceConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeMappedResourceConfigurationOutput, DescribeMappedResourceConfigurationErrorBody]:
        """Returns the most current information about the stream. The streamName or streamARN should be provided in the
        input.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describeMappedResourceConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DescribeMappedResourceConfigurationRequest | DescribeMappedResourceConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeMappedResourceConfigurationOutput],
            error_mapper=describe_mapped_resource_configuration_error_mapper,
            request_options=request_options,
        )

    def describe_media_storage_configuration(
        self,
        *,
        body: DescribeMediaStorageConfigurationRequest | DescribeMediaStorageConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeMediaStorageConfigurationOutput, DescribeMediaStorageConfigurationErrorBody]:
        """Returns the most current information about the channel. Specify the ChannelName or ChannelARN in the input.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describeMediaStorageConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DescribeMediaStorageConfigurationRequest | DescribeMediaStorageConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeMediaStorageConfigurationOutput],
            error_mapper=describe_media_storage_configuration_error_mapper,
            request_options=request_options,
        )

    def describe_notification_configuration(
        self,
        *,
        body: DescribeNotificationConfigurationRequest | DescribeNotificationConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeNotificationConfigurationOutput, DescribeNotificationConfigurationErrorBody]:
        """Gets the NotificationConfiguration for a given Kinesis video stream.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describeNotificationConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DescribeNotificationConfigurationRequest | DescribeNotificationConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeNotificationConfigurationOutput],
            error_mapper=describe_notification_configuration_error_mapper,
            request_options=request_options,
        )

    def describe_stream_storage_configuration(
        self,
        *,
        body: DescribeStreamStorageConfigurationRequest | DescribeStreamStorageConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeStreamStorageConfigurationOutput, DescribeStreamStorageConfigurationErrorBody]:
        """Retrieves the current storage configuration for the specified Kinesis video stream. In the request, you must
        specify either the StreamName or the StreamARN. You must have permissions for the
        KinesisVideo:DescribeStreamStorageConfiguration action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describeStreamStorageConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DescribeStreamStorageConfigurationRequest | DescribeStreamStorageConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeStreamStorageConfigurationOutput],
            error_mapper=describe_stream_storage_configuration_error_mapper,
            request_options=request_options,
        )

    def get_clip(
        self,
        *,
        body: GetClipRequest | GetClipRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetClipOutput, GetClipErrorBody]:
        """Downloads an MP4 file (clip) containing the archived, on-demand media from the specified video stream over
        the specified time range. Both the StreamName and the StreamARN parameters are optional, but you must specify
        either the StreamName or the StreamARN when invoking this API operation. As a prerequisite to using GetCLip API,
        you must obtain an endpoint using GetDataEndpoint, specifying GET_CLIP for the APIName parameter. An Amazon
        Kinesis video stream has the following requirements for providing data through MP4: The media must contain h.264
        or h.265 encoded video and, optionally, AAC or G.711 encoded audio. Specifically, the codec ID of track 1 should
        be V_MPEG/ISO/AVC (for h.264) or V_MPEGH/ISO/HEVC (for H.265). Optionally, the codec ID of track 2 should be
        A_AAC (for AAC) or A_MS/ACM (for G.711). Data retention must be greater than 0. The video track of each fragment
        must contain codec private data in the Advanced Video Coding (AVC) for H.264 format and HEVC for H.265 format.
        For more information, see MPEG-4 specification ISO/IEC 14496-15. For information about adapting stream data to a
        given format, see NAL Adaptation Flags. The audio track (if present) of each fragment must

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/getClip"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetClipRequest | GetClipRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetClipOutput],
            error_mapper=get_clip_error_mapper,
            request_options=request_options,
        )

    def get_dash_streaming_session_url(
        self,
        *,
        body: GetDashStreamingSessionUrlRequest | GetDashStreamingSessionUrlRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDashStreamingSessionUrlOutput, GetDashStreamingSessionUrlErrorBody]:
        """Retrieves an MPEG Dynamic Adaptive Streaming over HTTP (DASH) URL for the stream. You can then open the URL
        in a media player to view the stream contents. Both the StreamName and the StreamARN parameters are optional,
        but you must specify either the StreamName or the StreamARN when invoking this API operation. An Amazon Kinesis
        video stream has the following requirements for providing data through MPEG-DASH: The media must contain h.264
        or h.265 encoded video and, optionally, AAC or G.711 encoded audio. Specifically, the codec ID of track 1 should
        be V_MPEG/ISO/AVC (for h.264) or V_MPEGH/ISO/HEVC (for H.265). Optionally, the codec ID of track 2 should be
        A_AAC (for AAC) or A_MS/ACM (for G.711). Data retention must be greater than 0. The video track of each fragment
        must contain codec private data in the Advanced Video Coding (AVC) for H.264 format and HEVC for H.265 format.
        For more information, see MPEG-4 specification ISO/IEC 14496-15. For information about adapting stream data to a
        given format, see NAL Adaptation Flags. The audio track (if present) of each fragment must contain codec private
        data in the AAC format (AAC specification ISO/IEC 13818-7) or the MS Wave format. The f

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/getDASHStreamingSessionURL"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetDashStreamingSessionUrlRequest | GetDashStreamingSessionUrlRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDashStreamingSessionUrlOutput],
            error_mapper=get_dash_streaming_session_url_error_mapper,
            request_options=request_options,
        )

    def get_data_endpoint(
        self,
        *,
        body: GetDataEndpointRequest | GetDataEndpointRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDataEndpointOutput, GetDataEndpointErrorBody]:
        """Gets an endpoint for a specified stream for either reading or writing. Use this endpoint in your application
        to read from the specified stream (using the GetMedia or GetMediaForFragmentList operations) or write to it
        (using the PutMedia operation). The returned endpoint does not have the API name appended. The client needs to
        add the API name to the returned endpoint. In the request, specify the stream either by StreamName or StreamARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/getDataEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetDataEndpointRequest | GetDataEndpointRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDataEndpointOutput],
            error_mapper=get_data_endpoint_error_mapper,
            request_options=request_options,
        )

    def get_hls_streaming_session_url(
        self,
        *,
        body: GetHlsStreamingSessionUrlRequest | GetHlsStreamingSessionUrlRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetHlsStreamingSessionUrlOutput, GetHlsStreamingSessionUrlErrorBody]:
        """Retrieves an HTTP Live Streaming (HLS) URL for the stream. You can then open the URL in a browser or media
        player to view the stream contents. Both the StreamName and the StreamARN parameters are optional, but you must
        specify either the StreamName or the StreamARN when invoking this API operation. An Amazon Kinesis video stream
        has the following requirements for providing data through HLS: For streaming video, the media must contain H.264
        or H.265 encoded video and, optionally, AAC encoded audio. Specifically, the codec ID of track 1 should be
        V_MPEG/ISO/AVC (for H.264) or V_MPEG/ISO/HEVC (for H.265). Optionally, the codec ID of track 2 should be A_AAC.
        For audio only streaming, the codec ID of track 1 should be A_AAC. Data retention must be greater than 0. The
        video track of each fragment must contain codec private data in the Advanced Video Coding (AVC) for H.264 format
        or HEVC for H.265 format (MPEG-4 specification ISO/IEC 14496-15). For information about adapting stream data to
        a given format, see NAL Adaptation Flags. The audio track (if present) of each fragment must contain codec
        private data in the AAC format (AAC specification ISO/IEC 13818-7). Kinesis Video Streams HLS s

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/getHLSStreamingSessionURL"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetHlsStreamingSessionUrlRequest | GetHlsStreamingSessionUrlRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetHlsStreamingSessionUrlOutput],
            error_mapper=get_hls_streaming_session_url_error_mapper,
            request_options=request_options,
        )

    def get_ice_server_config(
        self,
        *,
        body: V1GetIceServerConfigRequest | V1GetIceServerConfigRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetIceServerConfigResponse, GetIceServerConfigErrorBody]:
        """Gets the Interactive Connectivity Establishment (ICE) server configuration information, including URIs,
        username, and password which can be used to configure the WebRTC connection. The ICE component uses this
        configuration information to setup the WebRTC connection, including authenticating with the Traversal Using
        Relays around NAT (TURN) relay server. TURN is a protocol that is used to improve the connectivity of
        peer-to-peer applications. By providing a cloud-based relay service, TURN ensures that a connection can be
        established even when one or more peers are incapable of a direct peer-to-peer connection. For more information,
        see A REST API For Access To TURN Services. You can invoke this API to establish a fallback mechanism in case
        either of the peers is unable to establish a direct peer-to-peer connection over a signaling channel. You must
        specify either a signaling channel ARN or the client ID in order to invoke this API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/get-ice-server-config"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1GetIceServerConfigRequest | V1GetIceServerConfigRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetIceServerConfigResponse],
            error_mapper=get_ice_server_config_error_mapper,
            request_options=request_options,
        )

    def get_images(
        self,
        *,
        body: GetImagesRequest | GetImagesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetImagesOutput, GetImagesErrorBody]:
        """Retrieves a list of images corresponding to each timestamp for a given time range, sampling interval, and
        image format configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/getImages"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetImagesRequest | GetImagesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetImagesOutput],
            error_mapper=get_images_error_mapper,
            request_options=request_options,
        )

    def get_media(
        self,
        *,
        body: GetMediaRequest | GetMediaRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMediaOutput, GetMediaErrorBody]:
        """Use this API to retrieve media content from a Kinesis video stream. In the request, you identify the stream
        name or stream Amazon Resource Name (ARN), and the starting chunk. Kinesis Video Streams then returns a stream
        of chunks in order by fragment number. You must first call the GetDataEndpoint API to get an endpoint. Then send
        the GetMedia requests to this endpoint using the --endpoint-url parameter. When you put media data (fragments)
        on a stream, Kinesis Video Streams stores each incoming fragment and related metadata in what is called a
        "chunk." For more information, see PutMedia. The GetMedia API returns a stream of these chunks starting from the
        chunk that you specify in the request. The following limits apply when using the GetMedia API: A client can call
        GetMedia up to five times per second per stream. Kinesis Video Streams sends media data at a rate of up to 25
        megabytes per second (or 200 megabits per second) during a GetMedia session. If an error is thrown after
        invoking a Kinesis Video Streams media API, in addition to the HTTP status code and the response body, it
        includes the following pieces of information: x-amz-ErrorType HTTP header – contains a more specific err

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/getMedia"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetMediaRequest | GetMediaRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMediaOutput],
            error_mapper=get_media_error_mapper,
            request_options=request_options,
        )

    def get_media_for_fragment_list(
        self,
        *,
        body: GetMediaForFragmentListRequest | GetMediaForFragmentListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMediaForFragmentListOutput, GetMediaForFragmentListErrorBody]:
        """Gets media for a list of fragments (specified by fragment number) from the archived data in an Amazon Kinesis
        video stream. You must first call the GetDataEndpoint API to get an endpoint. Then send the
        GetMediaForFragmentList requests to this endpoint using the --endpoint-url parameter. For limits, see Kinesis
        Video Streams Limits. If an error is thrown after invoking a Kinesis Video Streams archived media API, in
        addition to the HTTP status code and the response body, it includes the following pieces of information:
        x-amz-ErrorType HTTP header – contains a more specific error type in addition to what the HTTP status code
        provides. x-amz-RequestId HTTP header – if you want to report an issue to Amazon Web Services, the support team
        can better diagnose the problem if given the Request Id. Both the HTTP status code and the ErrorType header can
        be utilized to make programmatic decisions about whether errors are retry-able and under what conditions, as
        well as provide information on what actions the client programmer might need to take in order to successfully
        try again. For more information, see the Errors section at the bottom of this topic, as well as Common Errors.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/getMediaForFragmentList"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetMediaForFragmentListRequest | GetMediaForFragmentListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMediaForFragmentListOutput],
            error_mapper=get_media_for_fragment_list_error_mapper,
            request_options=request_options,
        )

    def get_signaling_channel_endpoint(
        self,
        *,
        body: GetSignalingChannelEndpointRequest | GetSignalingChannelEndpointRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSignalingChannelEndpointOutput, GetSignalingChannelEndpointErrorBody]:
        """Provides an endpoint for the specified signaling channel to send and receive messages. This API uses the
        SingleMasterChannelEndpointConfiguration input parameter, which consists of the Protocols and Role properties.
        Protocols is used to determine the communication mechanism. For example, if you specify WSS as the protocol,
        this API produces a secure websocket endpoint. If you specify HTTPS as the protocol, this API generates an HTTPS
        endpoint. If you specify WEBRTC as the protocol, but the signaling channel isn't configured for ingestion, you
        will receive the error InvalidArgumentException. Role determines the messaging permissions. A MASTER role
        results in this API generating an endpoint that a client can use to communicate with any of the viewers on the
        channel. A VIEWER role results in this API generating an endpoint that a client can use to communicate only with
        a MASTER.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/getSignalingChannelEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetSignalingChannelEndpointRequest | GetSignalingChannelEndpointRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSignalingChannelEndpointOutput],
            error_mapper=get_signaling_channel_endpoint_error_mapper,
            request_options=request_options,
        )

    def join_storage_session(
        self,
        *,
        body: JoinStorageSessionRequest | JoinStorageSessionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, JoinStorageSessionErrorBody]:
        """Before using this API, you must call the GetSignalingChannelEndpoint API to request the WEBRTC endpoint. You
        then specify the endpoint and region in your JoinStorageSession API request. Join the ongoing one way-video
        and/or multi-way audio WebRTC session as a video producing device for an input channel. If there’s no existing
        session for the channel, a new streaming session needs to be created, and the Amazon Resource Name (ARN) of the
        signaling channel must be provided. Currently for the SINGLE_MASTER type, a video producing device is able to
        ingest both audio and video media into a stream. Only video producing devices can join the session and record
        media. Both audio and video tracks are currently required for WebRTC ingestion. Current requirements: Video
        track: H.264 Audio track: Opus The resulting ingested video in the Kinesis video stream will have the following
        parameters: H.264 video and AAC audio. Once a master participant has negotiated a connection through WebRTC, the
        ingested media session will be stored in the Kinesis video stream. Multiple viewers are then able to play back
        real-time media through our Playback APIs. You can also use existing Kinesis Video Streams featu

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/joinStorageSession"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[JoinStorageSessionRequest | JoinStorageSessionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=join_storage_session_error_mapper,
            request_options=request_options,
        )

    def join_storage_session_as_viewer(
        self,
        *,
        body: JoinStorageSessionAsViewerRequest | JoinStorageSessionAsViewerRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, JoinStorageSessionAsViewerErrorBody]:
        """Join the ongoing one way-video and/or multi-way audio WebRTC session as a viewer for an input channel. If
        there’s no existing session for the channel, create a new streaming session and provide the Amazon Resource Name
        (ARN) of the signaling channel (channelArn) and client id (clientId). Currently for SINGLE_MASTER type, a video
        producing device is able to ingest both audio and video media into a stream, while viewers can only ingest
        audio. Both a video producing device and viewers can join a session first and wait for other participants. While
        participants are having peer to peer conversations through WebRTC, the ingested media session will be stored
        into the Kinesis Video Stream. Multiple viewers are able to playback real-time media. Customers can also use
        existing Kinesis Video Streams features like HLS or DASH playback, Image generation, and more with ingested
        WebRTC media. If there’s an existing session with the same clientId that's found in the join session request,
        the new request takes precedence.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/joinStorageSessionAsViewer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[JoinStorageSessionAsViewerRequest | JoinStorageSessionAsViewerRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=join_storage_session_as_viewer_error_mapper,
            request_options=request_options,
        )

    def list_edge_agent_configurations(
        self,
        *,
        body: ListEdgeAgentConfigurationsRequest | ListEdgeAgentConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEdgeAgentConfigurationsOutput, ListEdgeAgentConfigurationsErrorBody]:
        """Returns an array of edge configurations associated with the specified Edge Agent. In the request, you must
        specify the Edge Agent HubDeviceArn.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/listEdgeAgentConfigurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListEdgeAgentConfigurationsRequest | ListEdgeAgentConfigurationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListEdgeAgentConfigurationsOutput],
            error_mapper=list_edge_agent_configurations_error_mapper,
            request_options=request_options,
        )

    def list_fragments(
        self,
        *,
        body: ListFragmentsRequest | ListFragmentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFragmentsOutput, ListFragmentsErrorBody]:
        """Returns a list of Fragment objects from the specified stream and timestamp range within the archived data.
        Listing fragments is eventually consistent. This means that even if the producer receives an acknowledgment that
        a fragment is persisted, the result might not be returned immediately from a request to ListFragments. However,
        results are typically available in less than one second. You must first call the GetDataEndpoint API to get an
        endpoint. Then send the ListFragments requests to this endpoint using the --endpoint-url parameter. If an error
        is thrown after invoking a Kinesis Video Streams archived media API, in addition to the HTTP status code and the
        response body, it includes the following pieces of information: x-amz-ErrorType HTTP header – contains a more
        specific error type in addition to what the HTTP status code provides. x-amz-RequestId HTTP header – if you want
        to report an issue to Amazon Web Services, the support team can better diagnose the problem if given the Request
        Id. Both the HTTP status code and the ErrorType header can be utilized to make programmatic decisions about
        whether errors are retry-able and under what conditions, as well as provide information

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/listFragments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListFragmentsRequest | ListFragmentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFragmentsOutput],
            error_mapper=list_fragments_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self,
        *,
        body: ListTagsForResourceRequest | ListTagsForResourceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTagsForResourceOutput, ListTagsForResourceErrorBody]:
        """Returns a list of tags associated with the specified signaling channel.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListTagsForResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListTagsForResourceRequest | ListTagsForResourceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTagsForResourceOutput],
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_stream(
        self,
        *,
        body: ListTagsForStreamRequest | ListTagsForStreamRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTagsForStreamOutput, ListTagsForStreamErrorBody]:
        """Returns a list of tags associated with the specified stream. In the request, you must specify either the
        StreamName or the StreamARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/listTagsForStream"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListTagsForStreamRequest | ListTagsForStreamRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTagsForStreamOutput],
            error_mapper=list_tags_for_stream_error_mapper,
            request_options=request_options,
        )

    def send_alexa_offer_to_master(
        self,
        *,
        body: V1SendAlexaOfferToMasterRequest | V1SendAlexaOfferToMasterRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SendAlexaOfferToMasterResponse, SendAlexaOfferToMasterErrorBody]:
        """This API allows you to connect WebRTC-enabled devices with Alexa display devices. When invoked, it sends the
        Alexa Session Description Protocol (SDP) offer to the master peer. The offer is delivered as soon as the master
        is connected to the specified signaling channel. This API returns the SDP answer from the connected master. If
        the master is not connected to the signaling channel, redelivery requests are made until the message expires.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/send-alexa-offer-to-master"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1SendAlexaOfferToMasterRequest | V1SendAlexaOfferToMasterRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SendAlexaOfferToMasterResponse],
            error_mapper=send_alexa_offer_to_master_error_mapper,
            request_options=request_options,
        )

    def start_edge_configuration_update(
        self,
        *,
        body: StartEdgeConfigurationUpdateRequest | StartEdgeConfigurationUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartEdgeConfigurationUpdateOutput, StartEdgeConfigurationUpdateErrorBody]:
        """An asynchronous API that updates a stream’s existing edge configuration. The Kinesis Video Stream will sync
        the stream’s edge configuration with the Edge Agent IoT Greengrass component that runs on an IoT Hub Device,
        setup at your premise. The time to sync can vary and depends on the connectivity of the Hub Device. The
        SyncStatus will be updated as the edge configuration is acknowledged, and synced with the Edge Agent. If this
        API is invoked for the first time, a new edge configuration will be created for the stream, and the sync status
        will be set to SYNCING. You will have to wait for the sync status to reach a terminal state such as: IN_SYNC, or
        SYNC_FAILED, before using this API again. If you invoke this API during the syncing process, a
        ResourceInUseException will be thrown. The connectivity of the stream’s edge configuration and the Edge Agent
        will be retried for 15 minutes. After 15 minutes, the status will transition into the SYNC_FAILED state. To move
        an edge configuration from one device to another, use DeleteEdgeConfiguration to delete the current edge
        configuration. You can then invoke StartEdgeConfigurationUpdate with an updated Hub Device ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/startEdgeConfigurationUpdate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartEdgeConfigurationUpdateRequest | StartEdgeConfigurationUpdateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartEdgeConfigurationUpdateOutput],
            error_mapper=start_edge_configuration_update_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self,
        *,
        body: TagResourceRequest | TagResourceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceErrorBody]:
        """Adds one or more tags to a signaling channel. A tag is a key-value pair (the value is optional) that you can
        define and assign to Amazon Web Services resources. If you specify a tag that already exists, the tag value is
        replaced with the value that you specify in the request. For more information, see Using Cost Allocation Tags in
        the Billing and Cost Management and Cost Management User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/TagResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagResourceRequest | TagResourceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def tag_stream(
        self,
        *,
        body: TagStreamRequest | TagStreamRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagStreamErrorBody]:
        """Adds one or more tags to a stream. A tag is a key-value pair (the value is optional) that you can define and
        assign to Amazon Web Services resources. If you specify a tag that already exists, the tag value is replaced
        with the value that you specify in the request. For more information, see Using Cost Allocation Tags in the
        Billing and Cost Management and Cost Management User Guide. You must provide either the StreamName or the
        StreamARN. This operation requires permission for the KinesisVideo:TagStream action. A Kinesis video stream can
        support up to 50 tags.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tagStream"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagStreamRequest | TagStreamRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tag_stream_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self,
        *,
        body: UntagResourceRequest | UntagResourceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UntagResourceErrorBody]:
        """Removes one or more tags from a signaling channel. In the request, specify only a tag key or keys; don't
        specify the value. If you specify a tag key that does not exist, it's ignored.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UntagResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UntagResourceRequest | UntagResourceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_stream(
        self,
        *,
        body: UntagStreamRequest | UntagStreamRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UntagStreamErrorBody]:
        """Removes one or more tags from a stream. In the request, specify only a tag key or keys; don't specify the
        value. If you specify a tag key that does not exist, it's ignored. In the request, you must provide the
        StreamName or StreamARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/untagStream"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UntagStreamRequest | UntagStreamRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=untag_stream_error_mapper,
            request_options=request_options,
        )

    def update_data_retention(
        self,
        *,
        body: UpdateDataRetentionRequest | UpdateDataRetentionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateDataRetentionErrorBody]:
        """Increases or decreases the stream's data retention period by the value that you specify. To indicate whether
        you want to increase or decrease the data retention period, specify the Operation parameter in the request body.
        In the request, you must specify either the StreamName or the StreamARN. This operation requires permission for
        the KinesisVideo:UpdateDataRetention action. Changing the data retention period affects the data in the stream
        as follows: If the data retention period is increased, existing data is retained for the new retention period.
        For example, if the data retention period is increased from one hour to seven hours, all existing data is
        retained for seven hours. If the data retention period is decreased, existing data is retained for the new
        retention period. For example, if the data retention period is decreased from seven hours to one hour, all
        existing data is retained for one hour, and any data older than one hour is deleted immediately.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/updateDataRetention"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateDataRetentionRequest | UpdateDataRetentionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_data_retention_error_mapper,
            request_options=request_options,
        )

    def update_image_generation_configuration(
        self,
        *,
        body: UpdateImageGenerationConfigurationRequest | UpdateImageGenerationConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateImageGenerationConfigurationErrorBody]:
        """Updates the StreamInfo and ImageProcessingConfiguration fields.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/updateImageGenerationConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                UpdateImageGenerationConfigurationRequest | UpdateImageGenerationConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_image_generation_configuration_error_mapper,
            request_options=request_options,
        )

    def update_media_storage_configuration(
        self,
        *,
        body: UpdateMediaStorageConfigurationRequest | UpdateMediaStorageConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateMediaStorageConfigurationErrorBody]:
        """Associates a SignalingChannel to a stream to store the media. There are two signaling modes that you can
        specify : If StorageStatus is enabled, the data will be stored in the StreamARN provided. In order for WebRTC
        Ingestion to work, the stream must have data retention enabled. If StorageStatus is disabled, no data will be
        stored, and the StreamARN parameter will not be needed. If StorageStatus is enabled, direct peer-to-peer
        (master-viewer) connections no longer occur. Peers connect directly to the storage session. You must call the
        JoinStorageSession API to trigger an SDP offer send and establish a connection between a peer and the storage
        session.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/updateMediaStorageConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateMediaStorageConfigurationRequest | UpdateMediaStorageConfigurationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_media_storage_configuration_error_mapper,
            request_options=request_options,
        )

    def update_notification_configuration(
        self,
        *,
        body: UpdateNotificationConfigurationRequest | UpdateNotificationConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateNotificationConfigurationErrorBody]:
        """Updates the notification information for a stream.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/updateNotificationConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateNotificationConfigurationRequest | UpdateNotificationConfigurationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_notification_configuration_error_mapper,
            request_options=request_options,
        )

    def update_signaling_channel(
        self,
        *,
        body: UpdateSignalingChannelRequest | UpdateSignalingChannelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateSignalingChannelErrorBody]:
        """Updates the existing signaling channel. This is an asynchronous operation and takes time to complete. If the
        MessageTtlSeconds value is updated (either increased or reduced), it only applies to new messages sent via this
        channel after it's been updated. Existing messages are still expired as per the previous MessageTtlSeconds
        value.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/updateSignalingChannel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateSignalingChannelRequest | UpdateSignalingChannelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_signaling_channel_error_mapper,
            request_options=request_options,
        )

    def update_stream_storage_configuration(
        self,
        *,
        body: UpdateStreamStorageConfigurationRequest | UpdateStreamStorageConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateStreamStorageConfigurationErrorBody]:
        """Updates the storage configuration for an existing Kinesis video stream. This operation allows you to modify
        the storage tier settings for a stream, enabling you to optimize storage costs and performance based on your
        access patterns. UpdateStreamStorageConfiguration is an asynchronous operation. You must have permissions for
        the KinesisVideo:UpdateStreamStorageConfiguration action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/updateStreamStorageConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                UpdateStreamStorageConfigurationRequest | UpdateStreamStorageConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_stream_storage_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_edge_configuration(
        self,
        *,
        body: DeleteEdgeConfigurationRequest | DeleteEdgeConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteEdgeConfigurationErrorBody]:
        """An asynchronous API that deletes a stream’s existing edge configuration, as well as the corresponding media
        from the Edge Agent. When you invoke this API, the sync status is set to DELETING. A deletion process starts, in
        which active edge jobs are stopped and all media is deleted from the edge device. The time to delete varies,
        depending on the total amount of stored media. If the deletion process fails, the sync status changes to
        DELETE_FAILED. You will need to re-try the deletion. When the deletion process has completed successfully, the
        edge configuration is no longer accessible.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/deleteEdgeConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteEdgeConfigurationRequest | DeleteEdgeConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_edge_configuration_error_mapper,
            request_options=request_options,
        )

    async def describe_edge_configuration(
        self,
        *,
        body: DescribeEdgeConfigurationRequest | DescribeEdgeConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeEdgeConfigurationOutput, DescribeEdgeConfigurationErrorBody]:
        """Describes a stream’s edge configuration that was set using the StartEdgeConfigurationUpdate API and the
        latest status of the edge agent's recorder and uploader jobs. Use this API to get the status of the
        configuration to determine if the configuration is in sync with the Edge Agent. Use this API to evaluate the
        health of the Edge Agent.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describeEdgeConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeEdgeConfigurationRequest | DescribeEdgeConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeEdgeConfigurationOutput],
            error_mapper=describe_edge_configuration_error_mapper,
            request_options=request_options,
        )

    async def describe_image_generation_configuration(
        self,
        *,
        body: (
            DescribeImageGenerationConfigurationRequest | DescribeImageGenerationConfigurationRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeImageGenerationConfigurationOutput, DescribeImageGenerationConfigurationErrorBody]:
        """Gets the ImageGenerationConfiguration for a given Kinesis video stream.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describeImageGenerationConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DescribeImageGenerationConfigurationRequest | DescribeImageGenerationConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeImageGenerationConfigurationOutput],
            error_mapper=describe_image_generation_configuration_error_mapper,
            request_options=request_options,
        )

    async def describe_mapped_resource_configuration(
        self,
        *,
        body: DescribeMappedResourceConfigurationRequest | DescribeMappedResourceConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeMappedResourceConfigurationOutput, DescribeMappedResourceConfigurationErrorBody]:
        """Returns the most current information about the stream. The streamName or streamARN should be provided in the
        input.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describeMappedResourceConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DescribeMappedResourceConfigurationRequest | DescribeMappedResourceConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeMappedResourceConfigurationOutput],
            error_mapper=describe_mapped_resource_configuration_error_mapper,
            request_options=request_options,
        )

    async def describe_media_storage_configuration(
        self,
        *,
        body: DescribeMediaStorageConfigurationRequest | DescribeMediaStorageConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeMediaStorageConfigurationOutput, DescribeMediaStorageConfigurationErrorBody]:
        """Returns the most current information about the channel. Specify the ChannelName or ChannelARN in the input.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describeMediaStorageConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DescribeMediaStorageConfigurationRequest | DescribeMediaStorageConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeMediaStorageConfigurationOutput],
            error_mapper=describe_media_storage_configuration_error_mapper,
            request_options=request_options,
        )

    async def describe_notification_configuration(
        self,
        *,
        body: DescribeNotificationConfigurationRequest | DescribeNotificationConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeNotificationConfigurationOutput, DescribeNotificationConfigurationErrorBody]:
        """Gets the NotificationConfiguration for a given Kinesis video stream.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describeNotificationConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DescribeNotificationConfigurationRequest | DescribeNotificationConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeNotificationConfigurationOutput],
            error_mapper=describe_notification_configuration_error_mapper,
            request_options=request_options,
        )

    async def describe_stream_storage_configuration(
        self,
        *,
        body: DescribeStreamStorageConfigurationRequest | DescribeStreamStorageConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeStreamStorageConfigurationOutput, DescribeStreamStorageConfigurationErrorBody]:
        """Retrieves the current storage configuration for the specified Kinesis video stream. In the request, you must
        specify either the StreamName or the StreamARN. You must have permissions for the
        KinesisVideo:DescribeStreamStorageConfiguration action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/describeStreamStorageConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DescribeStreamStorageConfigurationRequest | DescribeStreamStorageConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeStreamStorageConfigurationOutput],
            error_mapper=describe_stream_storage_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_clip(
        self,
        *,
        body: GetClipRequest | GetClipRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetClipOutput, GetClipErrorBody]:
        """Downloads an MP4 file (clip) containing the archived, on-demand media from the specified video stream over
        the specified time range. Both the StreamName and the StreamARN parameters are optional, but you must specify
        either the StreamName or the StreamARN when invoking this API operation. As a prerequisite to using GetCLip API,
        you must obtain an endpoint using GetDataEndpoint, specifying GET_CLIP for the APIName parameter. An Amazon
        Kinesis video stream has the following requirements for providing data through MP4: The media must contain h.264
        or h.265 encoded video and, optionally, AAC or G.711 encoded audio. Specifically, the codec ID of track 1 should
        be V_MPEG/ISO/AVC (for h.264) or V_MPEGH/ISO/HEVC (for H.265). Optionally, the codec ID of track 2 should be
        A_AAC (for AAC) or A_MS/ACM (for G.711). Data retention must be greater than 0. The video track of each fragment
        must contain codec private data in the Advanced Video Coding (AVC) for H.264 format and HEVC for H.265 format.
        For more information, see MPEG-4 specification ISO/IEC 14496-15. For information about adapting stream data to a
        given format, see NAL Adaptation Flags. The audio track (if present) of each fragment must

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/getClip"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetClipRequest | GetClipRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetClipOutput],
            error_mapper=get_clip_error_mapper,
            request_options=request_options,
        )

    async def get_dash_streaming_session_url(
        self,
        *,
        body: GetDashStreamingSessionUrlRequest | GetDashStreamingSessionUrlRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDashStreamingSessionUrlOutput, GetDashStreamingSessionUrlErrorBody]:
        """Retrieves an MPEG Dynamic Adaptive Streaming over HTTP (DASH) URL for the stream. You can then open the URL
        in a media player to view the stream contents. Both the StreamName and the StreamARN parameters are optional,
        but you must specify either the StreamName or the StreamARN when invoking this API operation. An Amazon Kinesis
        video stream has the following requirements for providing data through MPEG-DASH: The media must contain h.264
        or h.265 encoded video and, optionally, AAC or G.711 encoded audio. Specifically, the codec ID of track 1 should
        be V_MPEG/ISO/AVC (for h.264) or V_MPEGH/ISO/HEVC (for H.265). Optionally, the codec ID of track 2 should be
        A_AAC (for AAC) or A_MS/ACM (for G.711). Data retention must be greater than 0. The video track of each fragment
        must contain codec private data in the Advanced Video Coding (AVC) for H.264 format and HEVC for H.265 format.
        For more information, see MPEG-4 specification ISO/IEC 14496-15. For information about adapting stream data to a
        given format, see NAL Adaptation Flags. The audio track (if present) of each fragment must contain codec private
        data in the AAC format (AAC specification ISO/IEC 13818-7) or the MS Wave format. The f

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/getDASHStreamingSessionURL"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetDashStreamingSessionUrlRequest | GetDashStreamingSessionUrlRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDashStreamingSessionUrlOutput],
            error_mapper=get_dash_streaming_session_url_error_mapper,
            request_options=request_options,
        )

    async def get_data_endpoint(
        self,
        *,
        body: GetDataEndpointRequest | GetDataEndpointRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDataEndpointOutput, GetDataEndpointErrorBody]:
        """Gets an endpoint for a specified stream for either reading or writing. Use this endpoint in your application
        to read from the specified stream (using the GetMedia or GetMediaForFragmentList operations) or write to it
        (using the PutMedia operation). The returned endpoint does not have the API name appended. The client needs to
        add the API name to the returned endpoint. In the request, specify the stream either by StreamName or StreamARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/getDataEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetDataEndpointRequest | GetDataEndpointRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDataEndpointOutput],
            error_mapper=get_data_endpoint_error_mapper,
            request_options=request_options,
        )

    async def get_hls_streaming_session_url(
        self,
        *,
        body: GetHlsStreamingSessionUrlRequest | GetHlsStreamingSessionUrlRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetHlsStreamingSessionUrlOutput, GetHlsStreamingSessionUrlErrorBody]:
        """Retrieves an HTTP Live Streaming (HLS) URL for the stream. You can then open the URL in a browser or media
        player to view the stream contents. Both the StreamName and the StreamARN parameters are optional, but you must
        specify either the StreamName or the StreamARN when invoking this API operation. An Amazon Kinesis video stream
        has the following requirements for providing data through HLS: For streaming video, the media must contain H.264
        or H.265 encoded video and, optionally, AAC encoded audio. Specifically, the codec ID of track 1 should be
        V_MPEG/ISO/AVC (for H.264) or V_MPEG/ISO/HEVC (for H.265). Optionally, the codec ID of track 2 should be A_AAC.
        For audio only streaming, the codec ID of track 1 should be A_AAC. Data retention must be greater than 0. The
        video track of each fragment must contain codec private data in the Advanced Video Coding (AVC) for H.264 format
        or HEVC for H.265 format (MPEG-4 specification ISO/IEC 14496-15). For information about adapting stream data to
        a given format, see NAL Adaptation Flags. The audio track (if present) of each fragment must contain codec
        private data in the AAC format (AAC specification ISO/IEC 13818-7). Kinesis Video Streams HLS s

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/getHLSStreamingSessionURL"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetHlsStreamingSessionUrlRequest | GetHlsStreamingSessionUrlRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetHlsStreamingSessionUrlOutput],
            error_mapper=get_hls_streaming_session_url_error_mapper,
            request_options=request_options,
        )

    async def get_ice_server_config(
        self,
        *,
        body: V1GetIceServerConfigRequest | V1GetIceServerConfigRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetIceServerConfigResponse, GetIceServerConfigErrorBody]:
        """Gets the Interactive Connectivity Establishment (ICE) server configuration information, including URIs,
        username, and password which can be used to configure the WebRTC connection. The ICE component uses this
        configuration information to setup the WebRTC connection, including authenticating with the Traversal Using
        Relays around NAT (TURN) relay server. TURN is a protocol that is used to improve the connectivity of
        peer-to-peer applications. By providing a cloud-based relay service, TURN ensures that a connection can be
        established even when one or more peers are incapable of a direct peer-to-peer connection. For more information,
        see A REST API For Access To TURN Services. You can invoke this API to establish a fallback mechanism in case
        either of the peers is unable to establish a direct peer-to-peer connection over a signaling channel. You must
        specify either a signaling channel ARN or the client ID in order to invoke this API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/get-ice-server-config"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1GetIceServerConfigRequest | V1GetIceServerConfigRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetIceServerConfigResponse],
            error_mapper=get_ice_server_config_error_mapper,
            request_options=request_options,
        )

    async def get_images(
        self,
        *,
        body: GetImagesRequest | GetImagesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetImagesOutput, GetImagesErrorBody]:
        """Retrieves a list of images corresponding to each timestamp for a given time range, sampling interval, and
        image format configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/getImages"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetImagesRequest | GetImagesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetImagesOutput],
            error_mapper=get_images_error_mapper,
            request_options=request_options,
        )

    async def get_media(
        self,
        *,
        body: GetMediaRequest | GetMediaRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMediaOutput, GetMediaErrorBody]:
        """Use this API to retrieve media content from a Kinesis video stream. In the request, you identify the stream
        name or stream Amazon Resource Name (ARN), and the starting chunk. Kinesis Video Streams then returns a stream
        of chunks in order by fragment number. You must first call the GetDataEndpoint API to get an endpoint. Then send
        the GetMedia requests to this endpoint using the --endpoint-url parameter. When you put media data (fragments)
        on a stream, Kinesis Video Streams stores each incoming fragment and related metadata in what is called a
        "chunk." For more information, see PutMedia. The GetMedia API returns a stream of these chunks starting from the
        chunk that you specify in the request. The following limits apply when using the GetMedia API: A client can call
        GetMedia up to five times per second per stream. Kinesis Video Streams sends media data at a rate of up to 25
        megabytes per second (or 200 megabits per second) during a GetMedia session. If an error is thrown after
        invoking a Kinesis Video Streams media API, in addition to the HTTP status code and the response body, it
        includes the following pieces of information: x-amz-ErrorType HTTP header – contains a more specific err

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/getMedia"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetMediaRequest | GetMediaRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMediaOutput],
            error_mapper=get_media_error_mapper,
            request_options=request_options,
        )

    async def get_media_for_fragment_list(
        self,
        *,
        body: GetMediaForFragmentListRequest | GetMediaForFragmentListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMediaForFragmentListOutput, GetMediaForFragmentListErrorBody]:
        """Gets media for a list of fragments (specified by fragment number) from the archived data in an Amazon Kinesis
        video stream. You must first call the GetDataEndpoint API to get an endpoint. Then send the
        GetMediaForFragmentList requests to this endpoint using the --endpoint-url parameter. For limits, see Kinesis
        Video Streams Limits. If an error is thrown after invoking a Kinesis Video Streams archived media API, in
        addition to the HTTP status code and the response body, it includes the following pieces of information:
        x-amz-ErrorType HTTP header – contains a more specific error type in addition to what the HTTP status code
        provides. x-amz-RequestId HTTP header – if you want to report an issue to Amazon Web Services, the support team
        can better diagnose the problem if given the Request Id. Both the HTTP status code and the ErrorType header can
        be utilized to make programmatic decisions about whether errors are retry-able and under what conditions, as
        well as provide information on what actions the client programmer might need to take in order to successfully
        try again. For more information, see the Errors section at the bottom of this topic, as well as Common Errors.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/getMediaForFragmentList"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetMediaForFragmentListRequest | GetMediaForFragmentListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMediaForFragmentListOutput],
            error_mapper=get_media_for_fragment_list_error_mapper,
            request_options=request_options,
        )

    async def get_signaling_channel_endpoint(
        self,
        *,
        body: GetSignalingChannelEndpointRequest | GetSignalingChannelEndpointRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSignalingChannelEndpointOutput, GetSignalingChannelEndpointErrorBody]:
        """Provides an endpoint for the specified signaling channel to send and receive messages. This API uses the
        SingleMasterChannelEndpointConfiguration input parameter, which consists of the Protocols and Role properties.
        Protocols is used to determine the communication mechanism. For example, if you specify WSS as the protocol,
        this API produces a secure websocket endpoint. If you specify HTTPS as the protocol, this API generates an HTTPS
        endpoint. If you specify WEBRTC as the protocol, but the signaling channel isn't configured for ingestion, you
        will receive the error InvalidArgumentException. Role determines the messaging permissions. A MASTER role
        results in this API generating an endpoint that a client can use to communicate with any of the viewers on the
        channel. A VIEWER role results in this API generating an endpoint that a client can use to communicate only with
        a MASTER.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/getSignalingChannelEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetSignalingChannelEndpointRequest | GetSignalingChannelEndpointRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSignalingChannelEndpointOutput],
            error_mapper=get_signaling_channel_endpoint_error_mapper,
            request_options=request_options,
        )

    async def join_storage_session(
        self,
        *,
        body: JoinStorageSessionRequest | JoinStorageSessionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, JoinStorageSessionErrorBody]:
        """Before using this API, you must call the GetSignalingChannelEndpoint API to request the WEBRTC endpoint. You
        then specify the endpoint and region in your JoinStorageSession API request. Join the ongoing one way-video
        and/or multi-way audio WebRTC session as a video producing device for an input channel. If there’s no existing
        session for the channel, a new streaming session needs to be created, and the Amazon Resource Name (ARN) of the
        signaling channel must be provided. Currently for the SINGLE_MASTER type, a video producing device is able to
        ingest both audio and video media into a stream. Only video producing devices can join the session and record
        media. Both audio and video tracks are currently required for WebRTC ingestion. Current requirements: Video
        track: H.264 Audio track: Opus The resulting ingested video in the Kinesis video stream will have the following
        parameters: H.264 video and AAC audio. Once a master participant has negotiated a connection through WebRTC, the
        ingested media session will be stored in the Kinesis video stream. Multiple viewers are then able to play back
        real-time media through our Playback APIs. You can also use existing Kinesis Video Streams featu

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/joinStorageSession"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[JoinStorageSessionRequest | JoinStorageSessionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=join_storage_session_error_mapper,
            request_options=request_options,
        )

    async def join_storage_session_as_viewer(
        self,
        *,
        body: JoinStorageSessionAsViewerRequest | JoinStorageSessionAsViewerRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, JoinStorageSessionAsViewerErrorBody]:
        """Join the ongoing one way-video and/or multi-way audio WebRTC session as a viewer for an input channel. If
        there’s no existing session for the channel, create a new streaming session and provide the Amazon Resource Name
        (ARN) of the signaling channel (channelArn) and client id (clientId). Currently for SINGLE_MASTER type, a video
        producing device is able to ingest both audio and video media into a stream, while viewers can only ingest
        audio. Both a video producing device and viewers can join a session first and wait for other participants. While
        participants are having peer to peer conversations through WebRTC, the ingested media session will be stored
        into the Kinesis Video Stream. Multiple viewers are able to playback real-time media. Customers can also use
        existing Kinesis Video Streams features like HLS or DASH playback, Image generation, and more with ingested
        WebRTC media. If there’s an existing session with the same clientId that's found in the join session request,
        the new request takes precedence.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/joinStorageSessionAsViewer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[JoinStorageSessionAsViewerRequest | JoinStorageSessionAsViewerRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=join_storage_session_as_viewer_error_mapper,
            request_options=request_options,
        )

    async def list_edge_agent_configurations(
        self,
        *,
        body: ListEdgeAgentConfigurationsRequest | ListEdgeAgentConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEdgeAgentConfigurationsOutput, ListEdgeAgentConfigurationsErrorBody]:
        """Returns an array of edge configurations associated with the specified Edge Agent. In the request, you must
        specify the Edge Agent HubDeviceArn.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/listEdgeAgentConfigurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListEdgeAgentConfigurationsRequest | ListEdgeAgentConfigurationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListEdgeAgentConfigurationsOutput],
            error_mapper=list_edge_agent_configurations_error_mapper,
            request_options=request_options,
        )

    async def list_fragments(
        self,
        *,
        body: ListFragmentsRequest | ListFragmentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFragmentsOutput, ListFragmentsErrorBody]:
        """Returns a list of Fragment objects from the specified stream and timestamp range within the archived data.
        Listing fragments is eventually consistent. This means that even if the producer receives an acknowledgment that
        a fragment is persisted, the result might not be returned immediately from a request to ListFragments. However,
        results are typically available in less than one second. You must first call the GetDataEndpoint API to get an
        endpoint. Then send the ListFragments requests to this endpoint using the --endpoint-url parameter. If an error
        is thrown after invoking a Kinesis Video Streams archived media API, in addition to the HTTP status code and the
        response body, it includes the following pieces of information: x-amz-ErrorType HTTP header – contains a more
        specific error type in addition to what the HTTP status code provides. x-amz-RequestId HTTP header – if you want
        to report an issue to Amazon Web Services, the support team can better diagnose the problem if given the Request
        Id. Both the HTTP status code and the ErrorType header can be utilized to make programmatic decisions about
        whether errors are retry-able and under what conditions, as well as provide information

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/listFragments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListFragmentsRequest | ListFragmentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFragmentsOutput],
            error_mapper=list_fragments_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        *,
        body: ListTagsForResourceRequest | ListTagsForResourceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTagsForResourceOutput, ListTagsForResourceErrorBody]:
        """Returns a list of tags associated with the specified signaling channel.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListTagsForResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListTagsForResourceRequest | ListTagsForResourceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTagsForResourceOutput],
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_stream(
        self,
        *,
        body: ListTagsForStreamRequest | ListTagsForStreamRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTagsForStreamOutput, ListTagsForStreamErrorBody]:
        """Returns a list of tags associated with the specified stream. In the request, you must specify either the
        StreamName or the StreamARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/listTagsForStream"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListTagsForStreamRequest | ListTagsForStreamRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTagsForStreamOutput],
            error_mapper=list_tags_for_stream_error_mapper,
            request_options=request_options,
        )

    async def send_alexa_offer_to_master(
        self,
        *,
        body: V1SendAlexaOfferToMasterRequest | V1SendAlexaOfferToMasterRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SendAlexaOfferToMasterResponse, SendAlexaOfferToMasterErrorBody]:
        """This API allows you to connect WebRTC-enabled devices with Alexa display devices. When invoked, it sends the
        Alexa Session Description Protocol (SDP) offer to the master peer. The offer is delivered as soon as the master
        is connected to the specified signaling channel. This API returns the SDP answer from the connected master. If
        the master is not connected to the signaling channel, redelivery requests are made until the message expires.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/send-alexa-offer-to-master"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1SendAlexaOfferToMasterRequest | V1SendAlexaOfferToMasterRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SendAlexaOfferToMasterResponse],
            error_mapper=send_alexa_offer_to_master_error_mapper,
            request_options=request_options,
        )

    async def start_edge_configuration_update(
        self,
        *,
        body: StartEdgeConfigurationUpdateRequest | StartEdgeConfigurationUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartEdgeConfigurationUpdateOutput, StartEdgeConfigurationUpdateErrorBody]:
        """An asynchronous API that updates a stream’s existing edge configuration. The Kinesis Video Stream will sync
        the stream’s edge configuration with the Edge Agent IoT Greengrass component that runs on an IoT Hub Device,
        setup at your premise. The time to sync can vary and depends on the connectivity of the Hub Device. The
        SyncStatus will be updated as the edge configuration is acknowledged, and synced with the Edge Agent. If this
        API is invoked for the first time, a new edge configuration will be created for the stream, and the sync status
        will be set to SYNCING. You will have to wait for the sync status to reach a terminal state such as: IN_SYNC, or
        SYNC_FAILED, before using this API again. If you invoke this API during the syncing process, a
        ResourceInUseException will be thrown. The connectivity of the stream’s edge configuration and the Edge Agent
        will be retried for 15 minutes. After 15 minutes, the status will transition into the SYNC_FAILED state. To move
        an edge configuration from one device to another, use DeleteEdgeConfiguration to delete the current edge
        configuration. You can then invoke StartEdgeConfigurationUpdate with an updated Hub Device ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/startEdgeConfigurationUpdate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartEdgeConfigurationUpdateRequest | StartEdgeConfigurationUpdateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartEdgeConfigurationUpdateOutput],
            error_mapper=start_edge_configuration_update_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self,
        *,
        body: TagResourceRequest | TagResourceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceErrorBody]:
        """Adds one or more tags to a signaling channel. A tag is a key-value pair (the value is optional) that you can
        define and assign to Amazon Web Services resources. If you specify a tag that already exists, the tag value is
        replaced with the value that you specify in the request. For more information, see Using Cost Allocation Tags in
        the Billing and Cost Management and Cost Management User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/TagResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagResourceRequest | TagResourceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def tag_stream(
        self,
        *,
        body: TagStreamRequest | TagStreamRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagStreamErrorBody]:
        """Adds one or more tags to a stream. A tag is a key-value pair (the value is optional) that you can define and
        assign to Amazon Web Services resources. If you specify a tag that already exists, the tag value is replaced
        with the value that you specify in the request. For more information, see Using Cost Allocation Tags in the
        Billing and Cost Management and Cost Management User Guide. You must provide either the StreamName or the
        StreamARN. This operation requires permission for the KinesisVideo:TagStream action. A Kinesis video stream can
        support up to 50 tags.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tagStream"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagStreamRequest | TagStreamRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tag_stream_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self,
        *,
        body: UntagResourceRequest | UntagResourceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UntagResourceErrorBody]:
        """Removes one or more tags from a signaling channel. In the request, specify only a tag key or keys; don't
        specify the value. If you specify a tag key that does not exist, it's ignored.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UntagResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UntagResourceRequest | UntagResourceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_stream(
        self,
        *,
        body: UntagStreamRequest | UntagStreamRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UntagStreamErrorBody]:
        """Removes one or more tags from a stream. In the request, specify only a tag key or keys; don't specify the
        value. If you specify a tag key that does not exist, it's ignored. In the request, you must provide the
        StreamName or StreamARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/untagStream"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UntagStreamRequest | UntagStreamRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=untag_stream_error_mapper,
            request_options=request_options,
        )

    async def update_data_retention(
        self,
        *,
        body: UpdateDataRetentionRequest | UpdateDataRetentionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateDataRetentionErrorBody]:
        """Increases or decreases the stream's data retention period by the value that you specify. To indicate whether
        you want to increase or decrease the data retention period, specify the Operation parameter in the request body.
        In the request, you must specify either the StreamName or the StreamARN. This operation requires permission for
        the KinesisVideo:UpdateDataRetention action. Changing the data retention period affects the data in the stream
        as follows: If the data retention period is increased, existing data is retained for the new retention period.
        For example, if the data retention period is increased from one hour to seven hours, all existing data is
        retained for seven hours. If the data retention period is decreased, existing data is retained for the new
        retention period. For example, if the data retention period is decreased from seven hours to one hour, all
        existing data is retained for one hour, and any data older than one hour is deleted immediately.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/updateDataRetention"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateDataRetentionRequest | UpdateDataRetentionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_data_retention_error_mapper,
            request_options=request_options,
        )

    async def update_image_generation_configuration(
        self,
        *,
        body: UpdateImageGenerationConfigurationRequest | UpdateImageGenerationConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateImageGenerationConfigurationErrorBody]:
        """Updates the StreamInfo and ImageProcessingConfiguration fields.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/updateImageGenerationConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                UpdateImageGenerationConfigurationRequest | UpdateImageGenerationConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_image_generation_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_media_storage_configuration(
        self,
        *,
        body: UpdateMediaStorageConfigurationRequest | UpdateMediaStorageConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateMediaStorageConfigurationErrorBody]:
        """Associates a SignalingChannel to a stream to store the media. There are two signaling modes that you can
        specify : If StorageStatus is enabled, the data will be stored in the StreamARN provided. In order for WebRTC
        Ingestion to work, the stream must have data retention enabled. If StorageStatus is disabled, no data will be
        stored, and the StreamARN parameter will not be needed. If StorageStatus is enabled, direct peer-to-peer
        (master-viewer) connections no longer occur. Peers connect directly to the storage session. You must call the
        JoinStorageSession API to trigger an SDP offer send and establish a connection between a peer and the storage
        session.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/updateMediaStorageConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateMediaStorageConfigurationRequest | UpdateMediaStorageConfigurationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_media_storage_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_notification_configuration(
        self,
        *,
        body: UpdateNotificationConfigurationRequest | UpdateNotificationConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateNotificationConfigurationErrorBody]:
        """Updates the notification information for a stream.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/updateNotificationConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateNotificationConfigurationRequest | UpdateNotificationConfigurationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_notification_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_signaling_channel(
        self,
        *,
        body: UpdateSignalingChannelRequest | UpdateSignalingChannelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateSignalingChannelErrorBody]:
        """Updates the existing signaling channel. This is an asynchronous operation and takes time to complete. If the
        MessageTtlSeconds value is updated (either increased or reduced), it only applies to new messages sent via this
        channel after it's been updated. Existing messages are still expired as per the previous MessageTtlSeconds
        value.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/updateSignalingChannel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateSignalingChannelRequest | UpdateSignalingChannelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_signaling_channel_error_mapper,
            request_options=request_options,
        )

    async def update_stream_storage_configuration(
        self,
        *,
        body: UpdateStreamStorageConfigurationRequest | UpdateStreamStorageConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateStreamStorageConfigurationErrorBody]:
        """Updates the storage configuration for an existing Kinesis video stream. This operation allows you to modify
        the storage tier settings for a stream, enabling you to optimize storage costs and performance based on your
        access patterns. UpdateStreamStorageConfiguration is an asynchronous operation. You must have permissions for
        the KinesisVideo:UpdateStreamStorageConfiguration action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/updateStreamStorageConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                UpdateStreamStorageConfigurationRequest | UpdateStreamStorageConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_stream_storage_configuration_error_mapper,
            request_options=request_options,
        )
