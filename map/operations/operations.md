<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_kinesis_video_streams/apis/operations.py` · 34 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.delete_edge_configuration

- **Route**: `POST /deleteEdgeConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def delete_edge_configuration(*, body: DeleteEdgeConfigurationRequest | DeleteEdgeConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteEdgeConfigurationErrorBody]`
- **Error**: `DeleteEdgeConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `AccessDeniedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteEdgeConfigurationRequest` | `amazon_kinesis_video_streams/models/delete_edge_configuration_request.py` |
| `DeleteEdgeConfigurationRequestDict` | `amazon_kinesis_video_streams/models/delete_edge_configuration_request.py` |
| `DeleteEdgeConfigurationErrorBody` | `amazon_kinesis_video_streams/errors/delete_edge_configuration_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_kinesis_video_streams/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.describe_edge_configuration

- **Route**: `POST /describeEdgeConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def describe_edge_configuration(*, body: DescribeEdgeConfigurationRequest | DescribeEdgeConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeEdgeConfigurationOutput`
- **Returns (raw)**: `ApiResult[DescribeEdgeConfigurationOutput, DescribeEdgeConfigurationErrorBody]`
- **Error**: `DescribeEdgeConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `AccessDeniedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeEdgeConfigurationRequest` | `amazon_kinesis_video_streams/models/describe_edge_configuration_request.py` |
| `DescribeEdgeConfigurationRequestDict` | `amazon_kinesis_video_streams/models/describe_edge_configuration_request.py` |
| `DescribeEdgeConfigurationOutput` | `amazon_kinesis_video_streams/models/describe_edge_configuration_output.py` |
| `DescribeEdgeConfigurationErrorBody` | `amazon_kinesis_video_streams/errors/describe_edge_configuration_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_kinesis_video_streams/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.describe_image_generation_configuration

- **Route**: `POST /describeImageGenerationConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def describe_image_generation_configuration(*, body: DescribeImageGenerationConfigurationRequest | DescribeImageGenerationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeImageGenerationConfigurationOutput`
- **Returns (raw)**: `ApiResult[DescribeImageGenerationConfigurationOutput, DescribeImageGenerationConfigurationErrorBody]`
- **Error**: `DescribeImageGenerationConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `AccessDeniedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeImageGenerationConfigurationRequest` | `amazon_kinesis_video_streams/models/describe_image_generation_configuration_request.py` |
| `DescribeImageGenerationConfigurationRequestDict` | `amazon_kinesis_video_streams/models/describe_image_generation_configuration_request.py` |
| `DescribeImageGenerationConfigurationOutput` | `amazon_kinesis_video_streams/models/describe_image_generation_configuration_output.py` |
| `DescribeImageGenerationConfigurationErrorBody` | `amazon_kinesis_video_streams/errors/describe_image_generation_configuration_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_kinesis_video_streams/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.describe_mapped_resource_configuration

- **Route**: `POST /describeMappedResourceConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def describe_mapped_resource_configuration(*, body: DescribeMappedResourceConfigurationRequest | DescribeMappedResourceConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeMappedResourceConfigurationOutput`
- **Returns (raw)**: `ApiResult[DescribeMappedResourceConfigurationOutput, DescribeMappedResourceConfigurationErrorBody]`
- **Error**: `DescribeMappedResourceConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `AccessDeniedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeMappedResourceConfigurationRequest` | `amazon_kinesis_video_streams/models/describe_mapped_resource_configuration_request.py` |
| `DescribeMappedResourceConfigurationRequestDict` | `amazon_kinesis_video_streams/models/describe_mapped_resource_configuration_request.py` |
| `DescribeMappedResourceConfigurationOutput` | `amazon_kinesis_video_streams/models/describe_mapped_resource_configuration_output.py` |
| `DescribeMappedResourceConfigurationErrorBody` | `amazon_kinesis_video_streams/errors/describe_mapped_resource_configuration_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_kinesis_video_streams/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.describe_media_storage_configuration

- **Route**: `POST /describeMediaStorageConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def describe_media_storage_configuration(*, body: DescribeMediaStorageConfigurationRequest | DescribeMediaStorageConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeMediaStorageConfigurationOutput`
- **Returns (raw)**: `ApiResult[DescribeMediaStorageConfigurationOutput, DescribeMediaStorageConfigurationErrorBody]`
- **Error**: `DescribeMediaStorageConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `AccessDeniedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeMediaStorageConfigurationRequest` | `amazon_kinesis_video_streams/models/describe_media_storage_configuration_request.py` |
| `DescribeMediaStorageConfigurationRequestDict` | `amazon_kinesis_video_streams/models/describe_media_storage_configuration_request.py` |
| `DescribeMediaStorageConfigurationOutput` | `amazon_kinesis_video_streams/models/describe_media_storage_configuration_output.py` |
| `DescribeMediaStorageConfigurationErrorBody` | `amazon_kinesis_video_streams/errors/describe_media_storage_configuration_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_kinesis_video_streams/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.describe_notification_configuration

- **Route**: `POST /describeNotificationConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def describe_notification_configuration(*, body: DescribeNotificationConfigurationRequest | DescribeNotificationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeNotificationConfigurationOutput`
- **Returns (raw)**: `ApiResult[DescribeNotificationConfigurationOutput, DescribeNotificationConfigurationErrorBody]`
- **Error**: `DescribeNotificationConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `AccessDeniedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeNotificationConfigurationRequest` | `amazon_kinesis_video_streams/models/describe_notification_configuration_request.py` |
| `DescribeNotificationConfigurationRequestDict` | `amazon_kinesis_video_streams/models/describe_notification_configuration_request.py` |
| `DescribeNotificationConfigurationOutput` | `amazon_kinesis_video_streams/models/describe_notification_configuration_output.py` |
| `DescribeNotificationConfigurationErrorBody` | `amazon_kinesis_video_streams/errors/describe_notification_configuration_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_kinesis_video_streams/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.describe_stream_storage_configuration

- **Route**: `POST /describeStreamStorageConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def describe_stream_storage_configuration(*, body: DescribeStreamStorageConfigurationRequest | DescribeStreamStorageConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeStreamStorageConfigurationOutput`
- **Returns (raw)**: `ApiResult[DescribeStreamStorageConfigurationOutput, DescribeStreamStorageConfigurationErrorBody]`
- **Error**: `DescribeStreamStorageConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `AccessDeniedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeStreamStorageConfigurationRequest` | `amazon_kinesis_video_streams/models/describe_stream_storage_configuration_request.py` |
| `DescribeStreamStorageConfigurationRequestDict` | `amazon_kinesis_video_streams/models/describe_stream_storage_configuration_request.py` |
| `DescribeStreamStorageConfigurationOutput` | `amazon_kinesis_video_streams/models/describe_stream_storage_configuration_output.py` |
| `DescribeStreamStorageConfigurationErrorBody` | `amazon_kinesis_video_streams/errors/describe_stream_storage_configuration_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_kinesis_video_streams/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.get_clip

- **Route**: `POST /getClip`
- **Auth**: `sigv4`
- **Signature**: `def get_clip(*, body: GetClipRequest | GetClipRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetClipOutput`
- **Returns (raw)**: `ApiResult[GetClipOutput, GetClipErrorBody]`
- **Error**: `GetClipErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `NotAuthorizedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetClipRequest` | `amazon_kinesis_video_streams/models/get_clip_request.py` |
| `GetClipRequestDict` | `amazon_kinesis_video_streams/models/get_clip_request.py` |
| `GetClipOutput` | `amazon_kinesis_video_streams/models/get_clip_output.py` |
| `GetClipErrorBody` | `amazon_kinesis_video_streams/errors/get_clip_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `NotAuthorizedException` | `amazon_kinesis_video_streams/models/not_authorized_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.get_dash_streaming_session_url

- **Route**: `POST /getDASHStreamingSessionURL`
- **Auth**: `sigv4`
- **Signature**: `def get_dash_streaming_session_url(*, body: GetDashStreamingSessionUrlRequest | GetDashStreamingSessionUrlRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetDashStreamingSessionUrlOutput`
- **Returns (raw)**: `ApiResult[GetDashStreamingSessionUrlOutput, GetDashStreamingSessionUrlErrorBody]`
- **Error**: `GetDashStreamingSessionUrlErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `NotAuthorizedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDashStreamingSessionUrlRequest` | `amazon_kinesis_video_streams/models/get_dash_streaming_session_url_request.py` |
| `GetDashStreamingSessionUrlRequestDict` | `amazon_kinesis_video_streams/models/get_dash_streaming_session_url_request.py` |
| `GetDashStreamingSessionUrlOutput` | `amazon_kinesis_video_streams/models/get_dash_streaming_session_url_output.py` |
| `GetDashStreamingSessionUrlErrorBody` | `amazon_kinesis_video_streams/errors/get_dash_streaming_session_url_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `NotAuthorizedException` | `amazon_kinesis_video_streams/models/not_authorized_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.get_data_endpoint

- **Route**: `POST /getDataEndpoint`
- **Auth**: `sigv4`
- **Signature**: `def get_data_endpoint(*, body: GetDataEndpointRequest | GetDataEndpointRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetDataEndpointOutput`
- **Returns (raw)**: `ApiResult[GetDataEndpointOutput, GetDataEndpointErrorBody]`
- **Error**: `GetDataEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `NotAuthorizedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDataEndpointRequest` | `amazon_kinesis_video_streams/models/get_data_endpoint_request.py` |
| `GetDataEndpointRequestDict` | `amazon_kinesis_video_streams/models/get_data_endpoint_request.py` |
| `GetDataEndpointOutput` | `amazon_kinesis_video_streams/models/get_data_endpoint_output.py` |
| `GetDataEndpointErrorBody` | `amazon_kinesis_video_streams/errors/get_data_endpoint_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `NotAuthorizedException` | `amazon_kinesis_video_streams/models/not_authorized_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.get_hls_streaming_session_url

- **Route**: `POST /getHLSStreamingSessionURL`
- **Auth**: `sigv4`
- **Signature**: `def get_hls_streaming_session_url(*, body: GetHlsStreamingSessionUrlRequest | GetHlsStreamingSessionUrlRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetHlsStreamingSessionUrlOutput`
- **Returns (raw)**: `ApiResult[GetHlsStreamingSessionUrlOutput, GetHlsStreamingSessionUrlErrorBody]`
- **Error**: `GetHlsStreamingSessionUrlErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `NotAuthorizedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetHlsStreamingSessionUrlRequest` | `amazon_kinesis_video_streams/models/get_hls_streaming_session_url_request.py` |
| `GetHlsStreamingSessionUrlRequestDict` | `amazon_kinesis_video_streams/models/get_hls_streaming_session_url_request.py` |
| `GetHlsStreamingSessionUrlOutput` | `amazon_kinesis_video_streams/models/get_hls_streaming_session_url_output.py` |
| `GetHlsStreamingSessionUrlErrorBody` | `amazon_kinesis_video_streams/errors/get_hls_streaming_session_url_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `NotAuthorizedException` | `amazon_kinesis_video_streams/models/not_authorized_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.get_ice_server_config

- **Route**: `POST /v1/get-ice-server-config`
- **Auth**: `sigv4`
- **Signature**: `def get_ice_server_config(*, body: V1GetIceServerConfigRequest | V1GetIceServerConfigRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetIceServerConfigResponse`
- **Returns (raw)**: `ApiResult[GetIceServerConfigResponse, GetIceServerConfigErrorBody]`
- **Error**: `GetIceServerConfigErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `NotAuthorizedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1GetIceServerConfigRequest` | `amazon_kinesis_video_streams/models/v1_get_ice_server_config_request.py` |
| `V1GetIceServerConfigRequestDict` | `amazon_kinesis_video_streams/models/v1_get_ice_server_config_request.py` |
| `GetIceServerConfigResponse` | `amazon_kinesis_video_streams/models/get_ice_server_config_response.py` |
| `GetIceServerConfigErrorBody` | `amazon_kinesis_video_streams/errors/get_ice_server_config_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `NotAuthorizedException` | `amazon_kinesis_video_streams/models/not_authorized_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.get_images

- **Route**: `POST /getImages`
- **Auth**: `sigv4`
- **Signature**: `def get_images(*, body: GetImagesRequest | GetImagesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetImagesOutput`
- **Returns (raw)**: `ApiResult[GetImagesOutput, GetImagesErrorBody]`
- **Error**: `GetImagesErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `NotAuthorizedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetImagesRequest` | `amazon_kinesis_video_streams/models/get_images_request.py` |
| `GetImagesRequestDict` | `amazon_kinesis_video_streams/models/get_images_request.py` |
| `GetImagesOutput` | `amazon_kinesis_video_streams/models/get_images_output.py` |
| `GetImagesErrorBody` | `amazon_kinesis_video_streams/errors/get_images_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `NotAuthorizedException` | `amazon_kinesis_video_streams/models/not_authorized_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.get_media

- **Route**: `POST /getMedia`
- **Auth**: `sigv4`
- **Signature**: `def get_media(*, body: GetMediaRequest | GetMediaRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetMediaOutput`
- **Returns (raw)**: `ApiResult[GetMediaOutput, GetMediaErrorBody]`
- **Error**: `GetMediaErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `NotAuthorizedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMediaRequest` | `amazon_kinesis_video_streams/models/get_media_request.py` |
| `GetMediaRequestDict` | `amazon_kinesis_video_streams/models/get_media_request.py` |
| `GetMediaOutput` | `amazon_kinesis_video_streams/models/get_media_output.py` |
| `GetMediaErrorBody` | `amazon_kinesis_video_streams/errors/get_media_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `NotAuthorizedException` | `amazon_kinesis_video_streams/models/not_authorized_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.get_media_for_fragment_list

- **Route**: `POST /getMediaForFragmentList`
- **Auth**: `sigv4`
- **Signature**: `def get_media_for_fragment_list(*, body: GetMediaForFragmentListRequest | GetMediaForFragmentListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetMediaForFragmentListOutput`
- **Returns (raw)**: `ApiResult[GetMediaForFragmentListOutput, GetMediaForFragmentListErrorBody]`
- **Error**: `GetMediaForFragmentListErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `NotAuthorizedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMediaForFragmentListRequest` | `amazon_kinesis_video_streams/models/get_media_for_fragment_list_request.py` |
| `GetMediaForFragmentListRequestDict` | `amazon_kinesis_video_streams/models/get_media_for_fragment_list_request.py` |
| `GetMediaForFragmentListOutput` | `amazon_kinesis_video_streams/models/get_media_for_fragment_list_output.py` |
| `GetMediaForFragmentListErrorBody` | `amazon_kinesis_video_streams/errors/get_media_for_fragment_list_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `NotAuthorizedException` | `amazon_kinesis_video_streams/models/not_authorized_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.get_signaling_channel_endpoint

- **Route**: `POST /getSignalingChannelEndpoint`
- **Auth**: `sigv4`
- **Signature**: `def get_signaling_channel_endpoint(*, body: GetSignalingChannelEndpointRequest | GetSignalingChannelEndpointRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetSignalingChannelEndpointOutput`
- **Returns (raw)**: `ApiResult[GetSignalingChannelEndpointOutput, GetSignalingChannelEndpointErrorBody]`
- **Error**: `GetSignalingChannelEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `AccessDeniedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSignalingChannelEndpointRequest` | `amazon_kinesis_video_streams/models/get_signaling_channel_endpoint_request.py` |
| `GetSignalingChannelEndpointRequestDict` | `amazon_kinesis_video_streams/models/get_signaling_channel_endpoint_request.py` |
| `GetSignalingChannelEndpointOutput` | `amazon_kinesis_video_streams/models/get_signaling_channel_endpoint_output.py` |
| `GetSignalingChannelEndpointErrorBody` | `amazon_kinesis_video_streams/errors/get_signaling_channel_endpoint_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_kinesis_video_streams/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.join_storage_session

- **Route**: `POST /joinStorageSession`
- **Auth**: `sigv4`
- **Signature**: `def join_storage_session(*, body: JoinStorageSessionRequest | JoinStorageSessionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, JoinStorageSessionErrorBody]`
- **Error**: `JoinStorageSessionErrorBody` — **Case A (typed)**
- **Error arms**: `KinesisvideoClientLimitExceededException` [400] · `KinesisvideoAccessDeniedException` [403] · `KinesisvideoResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `JoinStorageSessionRequest` | `amazon_kinesis_video_streams/models/join_storage_session_request.py` |
| `JoinStorageSessionRequestDict` | `amazon_kinesis_video_streams/models/join_storage_session_request.py` |
| `JoinStorageSessionErrorBody` | `amazon_kinesis_video_streams/errors/join_storage_session_error.py` |
| `KinesisvideoClientLimitExceededException` | `amazon_kinesis_video_streams/models/kinesisvideo_client_limit_exceeded_exception.py` |
| `KinesisvideoAccessDeniedException` | `amazon_kinesis_video_streams/models/kinesisvideo_access_denied_exception.py` |
| `KinesisvideoResourceNotFoundException` | `amazon_kinesis_video_streams/models/kinesisvideo_resource_not_found_exception.py` |

### client.operations.join_storage_session_as_viewer

- **Route**: `POST /joinStorageSessionAsViewer`
- **Auth**: `sigv4`
- **Signature**: `def join_storage_session_as_viewer(*, body: JoinStorageSessionAsViewerRequest | JoinStorageSessionAsViewerRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, JoinStorageSessionAsViewerErrorBody]`
- **Error**: `JoinStorageSessionAsViewerErrorBody` — **Case A (typed)**
- **Error arms**: `KinesisvideoClientLimitExceededException` [400] · `KinesisvideoAccessDeniedException` [403] · `KinesisvideoResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `JoinStorageSessionAsViewerRequest` | `amazon_kinesis_video_streams/models/join_storage_session_as_viewer_request.py` |
| `JoinStorageSessionAsViewerRequestDict` | `amazon_kinesis_video_streams/models/join_storage_session_as_viewer_request.py` |
| `JoinStorageSessionAsViewerErrorBody` | `amazon_kinesis_video_streams/errors/join_storage_session_as_viewer_error.py` |
| `KinesisvideoClientLimitExceededException` | `amazon_kinesis_video_streams/models/kinesisvideo_client_limit_exceeded_exception.py` |
| `KinesisvideoAccessDeniedException` | `amazon_kinesis_video_streams/models/kinesisvideo_access_denied_exception.py` |
| `KinesisvideoResourceNotFoundException` | `amazon_kinesis_video_streams/models/kinesisvideo_resource_not_found_exception.py` |

### client.operations.list_edge_agent_configurations

- **Route**: `POST /listEdgeAgentConfigurations`
- **Auth**: `sigv4`
- **Signature**: `def list_edge_agent_configurations(*, body: ListEdgeAgentConfigurationsRequest | ListEdgeAgentConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListEdgeAgentConfigurationsOutput`
- **Returns (raw)**: `ApiResult[ListEdgeAgentConfigurationsOutput, ListEdgeAgentConfigurationsErrorBody]`
- **Error**: `ListEdgeAgentConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `NotAuthorizedException` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListEdgeAgentConfigurationsRequest` | `amazon_kinesis_video_streams/models/list_edge_agent_configurations_request.py` |
| `ListEdgeAgentConfigurationsRequestDict` | `amazon_kinesis_video_streams/models/list_edge_agent_configurations_request.py` |
| `ListEdgeAgentConfigurationsOutput` | `amazon_kinesis_video_streams/models/list_edge_agent_configurations_output.py` |
| `ListEdgeAgentConfigurationsErrorBody` | `amazon_kinesis_video_streams/errors/list_edge_agent_configurations_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `NotAuthorizedException` | `amazon_kinesis_video_streams/models/not_authorized_exception.py` |

### client.operations.list_fragments

- **Route**: `POST /listFragments`
- **Auth**: `sigv4`
- **Signature**: `def list_fragments(*, body: ListFragmentsRequest | ListFragmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListFragmentsOutput`
- **Returns (raw)**: `ApiResult[ListFragmentsOutput, ListFragmentsErrorBody]`
- **Error**: `ListFragmentsErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `NotAuthorizedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListFragmentsRequest` | `amazon_kinesis_video_streams/models/list_fragments_request.py` |
| `ListFragmentsRequestDict` | `amazon_kinesis_video_streams/models/list_fragments_request.py` |
| `ListFragmentsOutput` | `amazon_kinesis_video_streams/models/list_fragments_output.py` |
| `ListFragmentsErrorBody` | `amazon_kinesis_video_streams/errors/list_fragments_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `NotAuthorizedException` | `amazon_kinesis_video_streams/models/not_authorized_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.list_tags_for_resource

- **Route**: `POST /ListTagsForResource`
- **Auth**: `sigv4`
- **Signature**: `def list_tags_for_resource(*, body: ListTagsForResourceRequest | ListTagsForResourceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListTagsForResourceOutput`
- **Returns (raw)**: `ApiResult[ListTagsForResourceOutput, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `AccessDeniedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTagsForResourceRequest` | `amazon_kinesis_video_streams/models/list_tags_for_resource_request.py` |
| `ListTagsForResourceRequestDict` | `amazon_kinesis_video_streams/models/list_tags_for_resource_request.py` |
| `ListTagsForResourceOutput` | `amazon_kinesis_video_streams/models/list_tags_for_resource_output.py` |
| `ListTagsForResourceErrorBody` | `amazon_kinesis_video_streams/errors/list_tags_for_resource_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_kinesis_video_streams/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.list_tags_for_stream

- **Route**: `POST /listTagsForStream`
- **Auth**: `sigv4`
- **Signature**: `def list_tags_for_stream(*, body: ListTagsForStreamRequest | ListTagsForStreamRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListTagsForStreamOutput`
- **Returns (raw)**: `ApiResult[ListTagsForStreamOutput, ListTagsForStreamErrorBody]`
- **Error**: `ListTagsForStreamErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `NotAuthorizedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTagsForStreamRequest` | `amazon_kinesis_video_streams/models/list_tags_for_stream_request.py` |
| `ListTagsForStreamRequestDict` | `amazon_kinesis_video_streams/models/list_tags_for_stream_request.py` |
| `ListTagsForStreamOutput` | `amazon_kinesis_video_streams/models/list_tags_for_stream_output.py` |
| `ListTagsForStreamErrorBody` | `amazon_kinesis_video_streams/errors/list_tags_for_stream_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `NotAuthorizedException` | `amazon_kinesis_video_streams/models/not_authorized_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.send_alexa_offer_to_master

- **Route**: `POST /v1/send-alexa-offer-to-master`
- **Auth**: `sigv4`
- **Signature**: `def send_alexa_offer_to_master(*, body: V1SendAlexaOfferToMasterRequest | V1SendAlexaOfferToMasterRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SendAlexaOfferToMasterResponse`
- **Returns (raw)**: `ApiResult[SendAlexaOfferToMasterResponse, SendAlexaOfferToMasterErrorBody]`
- **Error**: `SendAlexaOfferToMasterErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `NotAuthorizedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1SendAlexaOfferToMasterRequest` | `amazon_kinesis_video_streams/models/v1_send_alexa_offer_to_master_request.py` |
| `V1SendAlexaOfferToMasterRequestDict` | `amazon_kinesis_video_streams/models/v1_send_alexa_offer_to_master_request.py` |
| `SendAlexaOfferToMasterResponse` | `amazon_kinesis_video_streams/models/send_alexa_offer_to_master_response.py` |
| `SendAlexaOfferToMasterErrorBody` | `amazon_kinesis_video_streams/errors/send_alexa_offer_to_master_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `NotAuthorizedException` | `amazon_kinesis_video_streams/models/not_authorized_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.start_edge_configuration_update

- **Route**: `POST /startEdgeConfigurationUpdate`
- **Auth**: `sigv4`
- **Signature**: `def start_edge_configuration_update(*, body: StartEdgeConfigurationUpdateRequest | StartEdgeConfigurationUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartEdgeConfigurationUpdateOutput`
- **Returns (raw)**: `ApiResult[StartEdgeConfigurationUpdateOutput, StartEdgeConfigurationUpdateErrorBody]`
- **Error**: `StartEdgeConfigurationUpdateErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `AccessDeniedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StartEdgeConfigurationUpdateRequest` | `amazon_kinesis_video_streams/models/start_edge_configuration_update_request.py` |
| `StartEdgeConfigurationUpdateRequestDict` | `amazon_kinesis_video_streams/models/start_edge_configuration_update_request.py` |
| `StartEdgeConfigurationUpdateOutput` | `amazon_kinesis_video_streams/models/start_edge_configuration_update_output.py` |
| `StartEdgeConfigurationUpdateErrorBody` | `amazon_kinesis_video_streams/errors/start_edge_configuration_update_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_kinesis_video_streams/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.tag_resource

- **Route**: `POST /TagResource`
- **Auth**: `sigv4`
- **Signature**: `def tag_resource(*, body: TagResourceRequest | TagResourceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `AccessDeniedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagResourceRequest` | `amazon_kinesis_video_streams/models/tag_resource_request.py` |
| `TagResourceRequestDict` | `amazon_kinesis_video_streams/models/tag_resource_request.py` |
| `TagResourceErrorBody` | `amazon_kinesis_video_streams/errors/tag_resource_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_kinesis_video_streams/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.tag_stream

- **Route**: `POST /tagStream`
- **Auth**: `sigv4`
- **Signature**: `def tag_stream(*, body: TagStreamRequest | TagStreamRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TagStreamErrorBody]`
- **Error**: `TagStreamErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `NotAuthorizedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagStreamRequest` | `amazon_kinesis_video_streams/models/tag_stream_request.py` |
| `TagStreamRequestDict` | `amazon_kinesis_video_streams/models/tag_stream_request.py` |
| `TagStreamErrorBody` | `amazon_kinesis_video_streams/errors/tag_stream_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `NotAuthorizedException` | `amazon_kinesis_video_streams/models/not_authorized_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.untag_resource

- **Route**: `POST /UntagResource`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource(*, body: UntagResourceRequest | UntagResourceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `AccessDeniedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagResourceRequest` | `amazon_kinesis_video_streams/models/untag_resource_request.py` |
| `UntagResourceRequestDict` | `amazon_kinesis_video_streams/models/untag_resource_request.py` |
| `UntagResourceErrorBody` | `amazon_kinesis_video_streams/errors/untag_resource_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_kinesis_video_streams/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.untag_stream

- **Route**: `POST /untagStream`
- **Auth**: `sigv4`
- **Signature**: `def untag_stream(*, body: UntagStreamRequest | UntagStreamRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UntagStreamErrorBody]`
- **Error**: `UntagStreamErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `NotAuthorizedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagStreamRequest` | `amazon_kinesis_video_streams/models/untag_stream_request.py` |
| `UntagStreamRequestDict` | `amazon_kinesis_video_streams/models/untag_stream_request.py` |
| `UntagStreamErrorBody` | `amazon_kinesis_video_streams/errors/untag_stream_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `NotAuthorizedException` | `amazon_kinesis_video_streams/models/not_authorized_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.update_data_retention

- **Route**: `POST /updateDataRetention`
- **Auth**: `sigv4`
- **Signature**: `def update_data_retention(*, body: UpdateDataRetentionRequest | UpdateDataRetentionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateDataRetentionErrorBody]`
- **Error**: `UpdateDataRetentionErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `NotAuthorizedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateDataRetentionRequest` | `amazon_kinesis_video_streams/models/update_data_retention_request.py` |
| `UpdateDataRetentionRequestDict` | `amazon_kinesis_video_streams/models/update_data_retention_request.py` |
| `UpdateDataRetentionErrorBody` | `amazon_kinesis_video_streams/errors/update_data_retention_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `NotAuthorizedException` | `amazon_kinesis_video_streams/models/not_authorized_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.update_image_generation_configuration

- **Route**: `POST /updateImageGenerationConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def update_image_generation_configuration(*, body: UpdateImageGenerationConfigurationRequest | UpdateImageGenerationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateImageGenerationConfigurationErrorBody]`
- **Error**: `UpdateImageGenerationConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `AccessDeniedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateImageGenerationConfigurationRequest` | `amazon_kinesis_video_streams/models/update_image_generation_configuration_request.py` |
| `UpdateImageGenerationConfigurationRequestDict` | `amazon_kinesis_video_streams/models/update_image_generation_configuration_request.py` |
| `UpdateImageGenerationConfigurationErrorBody` | `amazon_kinesis_video_streams/errors/update_image_generation_configuration_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_kinesis_video_streams/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.update_media_storage_configuration

- **Route**: `POST /updateMediaStorageConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def update_media_storage_configuration(*, body: UpdateMediaStorageConfigurationRequest | UpdateMediaStorageConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateMediaStorageConfigurationErrorBody]`
- **Error**: `UpdateMediaStorageConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `AccessDeniedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateMediaStorageConfigurationRequest` | `amazon_kinesis_video_streams/models/update_media_storage_configuration_request.py` |
| `UpdateMediaStorageConfigurationRequestDict` | `amazon_kinesis_video_streams/models/update_media_storage_configuration_request.py` |
| `UpdateMediaStorageConfigurationErrorBody` | `amazon_kinesis_video_streams/errors/update_media_storage_configuration_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_kinesis_video_streams/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.update_notification_configuration

- **Route**: `POST /updateNotificationConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def update_notification_configuration(*, body: UpdateNotificationConfigurationRequest | UpdateNotificationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateNotificationConfigurationErrorBody]`
- **Error**: `UpdateNotificationConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `AccessDeniedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateNotificationConfigurationRequest` | `amazon_kinesis_video_streams/models/update_notification_configuration_request.py` |
| `UpdateNotificationConfigurationRequestDict` | `amazon_kinesis_video_streams/models/update_notification_configuration_request.py` |
| `UpdateNotificationConfigurationErrorBody` | `amazon_kinesis_video_streams/errors/update_notification_configuration_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_kinesis_video_streams/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.update_signaling_channel

- **Route**: `POST /updateSignalingChannel`
- **Auth**: `sigv4`
- **Signature**: `def update_signaling_channel(*, body: UpdateSignalingChannelRequest | UpdateSignalingChannelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateSignalingChannelErrorBody]`
- **Error**: `UpdateSignalingChannelErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `AccessDeniedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateSignalingChannelRequest` | `amazon_kinesis_video_streams/models/update_signaling_channel_request.py` |
| `UpdateSignalingChannelRequestDict` | `amazon_kinesis_video_streams/models/update_signaling_channel_request.py` |
| `UpdateSignalingChannelErrorBody` | `amazon_kinesis_video_streams/errors/update_signaling_channel_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_kinesis_video_streams/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.operations.update_stream_storage_configuration

- **Route**: `POST /updateStreamStorageConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def update_stream_storage_configuration(*, body: UpdateStreamStorageConfigurationRequest | UpdateStreamStorageConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateStreamStorageConfigurationErrorBody]`
- **Error**: `UpdateStreamStorageConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `AccessDeniedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateStreamStorageConfigurationRequest` | `amazon_kinesis_video_streams/models/update_stream_storage_configuration_request.py` |
| `UpdateStreamStorageConfigurationRequestDict` | `amazon_kinesis_video_streams/models/update_stream_storage_configuration_request.py` |
| `UpdateStreamStorageConfigurationErrorBody` | `amazon_kinesis_video_streams/errors/update_stream_storage_configuration_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_kinesis_video_streams/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

