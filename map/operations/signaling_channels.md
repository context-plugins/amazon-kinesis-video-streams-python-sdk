<!-- Generated file — do not edit; regenerated with the SDK. -->

# SignalingChannels — operations

Accessor: `client.signaling_channels` · Source: `amazon_kinesis_video_streams/apis/signaling_channels.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.signaling_channels.create_signaling_channel

- **Route**: `POST /createSignalingChannel`
- **Auth**: `sigv4`
- **Signature**: `def create_signaling_channel(*, body: CreateSignalingChannelRequest | CreateSignalingChannelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateSignalingChannelOutput`
- **Returns (raw)**: `ApiResult[CreateSignalingChannelOutput, CreateSignalingChannelErrorBody]`
- **Error**: `CreateSignalingChannelErrorBody` — **Case A (typed)**
- **Error arms**: `AccountChannelLimitExceededException` [400] · `AccessDeniedException` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateSignalingChannelRequest` | `amazon_kinesis_video_streams/models/create_signaling_channel_request.py` |
| `CreateSignalingChannelRequestDict` | `amazon_kinesis_video_streams/models/create_signaling_channel_request.py` |
| `CreateSignalingChannelOutput` | `amazon_kinesis_video_streams/models/create_signaling_channel_output.py` |
| `CreateSignalingChannelErrorBody` | `amazon_kinesis_video_streams/errors/create_signaling_channel_error.py` |
| `AccountChannelLimitExceededException` | `amazon_kinesis_video_streams/models/account_channel_limit_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_kinesis_video_streams/models/access_denied_exception.py` |

### client.signaling_channels.delete_signaling_channel

- **Route**: `POST /deleteSignalingChannel`
- **Auth**: `sigv4`
- **Signature**: `def delete_signaling_channel(*, body: DeleteSignalingChannelRequest | DeleteSignalingChannelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteSignalingChannelErrorBody]`
- **Error**: `DeleteSignalingChannelErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `AccessDeniedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteSignalingChannelRequest` | `amazon_kinesis_video_streams/models/delete_signaling_channel_request.py` |
| `DeleteSignalingChannelRequestDict` | `amazon_kinesis_video_streams/models/delete_signaling_channel_request.py` |
| `DeleteSignalingChannelErrorBody` | `amazon_kinesis_video_streams/errors/delete_signaling_channel_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_kinesis_video_streams/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.signaling_channels.describe_signaling_channel

- **Route**: `POST /describeSignalingChannel`
- **Auth**: `sigv4`
- **Signature**: `def describe_signaling_channel(*, body: DescribeSignalingChannelRequest | DescribeSignalingChannelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeSignalingChannelOutput`
- **Returns (raw)**: `ApiResult[DescribeSignalingChannelOutput, DescribeSignalingChannelErrorBody]`
- **Error**: `DescribeSignalingChannelErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `AccessDeniedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeSignalingChannelRequest` | `amazon_kinesis_video_streams/models/describe_signaling_channel_request.py` |
| `DescribeSignalingChannelRequestDict` | `amazon_kinesis_video_streams/models/describe_signaling_channel_request.py` |
| `DescribeSignalingChannelOutput` | `amazon_kinesis_video_streams/models/describe_signaling_channel_output.py` |
| `DescribeSignalingChannelErrorBody` | `amazon_kinesis_video_streams/errors/describe_signaling_channel_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_kinesis_video_streams/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.signaling_channels.list_signaling_channels

- **Route**: `POST /listSignalingChannels`
- **Auth**: `sigv4`
- **Signature**: `def list_signaling_channels(*, body: ListSignalingChannelsRequest | ListSignalingChannelsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListSignalingChannelsOutput`
- **Returns (raw)**: `ApiResult[ListSignalingChannelsOutput, ListSignalingChannelsErrorBody]`
- **Error**: `ListSignalingChannelsErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `AccessDeniedException` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSignalingChannelsRequest` | `amazon_kinesis_video_streams/models/list_signaling_channels_request.py` |
| `ListSignalingChannelsRequestDict` | `amazon_kinesis_video_streams/models/list_signaling_channels_request.py` |
| `ListSignalingChannelsOutput` | `amazon_kinesis_video_streams/models/list_signaling_channels_output.py` |
| `ListSignalingChannelsErrorBody` | `amazon_kinesis_video_streams/errors/list_signaling_channels_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_kinesis_video_streams/models/access_denied_exception.py` |

