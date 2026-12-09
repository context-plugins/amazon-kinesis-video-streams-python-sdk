<!-- Generated file — do not edit; regenerated with the SDK. -->

# Streams — operations

Accessor: `client.streams` · Source: `amazon_kinesis_video_streams/apis/streams.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.streams.create_stream

- **Route**: `POST /createStream`
- **Auth**: `sigv4`
- **Signature**: `def create_stream(*, body: CreateStreamRequest | CreateStreamRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateStreamOutput`
- **Returns (raw)**: `ApiResult[CreateStreamOutput, CreateStreamErrorBody]`
- **Error**: `CreateStreamErrorBody` — **Case A (typed)**
- **Error arms**: `AccountStreamLimitExceededException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateStreamRequest` | `amazon_kinesis_video_streams/models/create_stream_request.py` |
| `CreateStreamRequestDict` | `amazon_kinesis_video_streams/models/create_stream_request.py` |
| `CreateStreamOutput` | `amazon_kinesis_video_streams/models/create_stream_output.py` |
| `CreateStreamErrorBody` | `amazon_kinesis_video_streams/errors/create_stream_error.py` |
| `AccountStreamLimitExceededException` | `amazon_kinesis_video_streams/models/account_stream_limit_exceeded_exception.py` |

### client.streams.delete_stream

- **Route**: `POST /deleteStream`
- **Auth**: `sigv4`
- **Signature**: `def delete_stream(*, body: DeleteStreamRequest | DeleteStreamRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteStreamErrorBody]`
- **Error**: `DeleteStreamErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `NotAuthorizedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteStreamRequest` | `amazon_kinesis_video_streams/models/delete_stream_request.py` |
| `DeleteStreamRequestDict` | `amazon_kinesis_video_streams/models/delete_stream_request.py` |
| `DeleteStreamErrorBody` | `amazon_kinesis_video_streams/errors/delete_stream_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `NotAuthorizedException` | `amazon_kinesis_video_streams/models/not_authorized_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.streams.describe_stream

- **Route**: `POST /describeStream`
- **Auth**: `sigv4`
- **Signature**: `def describe_stream(*, body: DescribeStreamRequest | DescribeStreamRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeStreamOutput`
- **Returns (raw)**: `ApiResult[DescribeStreamOutput, DescribeStreamErrorBody]`
- **Error**: `DescribeStreamErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `NotAuthorizedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeStreamRequest` | `amazon_kinesis_video_streams/models/describe_stream_request.py` |
| `DescribeStreamRequestDict` | `amazon_kinesis_video_streams/models/describe_stream_request.py` |
| `DescribeStreamOutput` | `amazon_kinesis_video_streams/models/describe_stream_output.py` |
| `DescribeStreamErrorBody` | `amazon_kinesis_video_streams/errors/describe_stream_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `NotAuthorizedException` | `amazon_kinesis_video_streams/models/not_authorized_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

### client.streams.list_streams

- **Route**: `POST /listStreams`
- **Auth**: `sigv4`
- **Signature**: `def list_streams(*, body: ListStreamsRequest | ListStreamsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListStreamsOutput`
- **Returns (raw)**: `ApiResult[ListStreamsOutput, ListStreamsErrorBody]`
- **Error**: `ListStreamsErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListStreamsRequest` | `amazon_kinesis_video_streams/models/list_streams_request.py` |
| `ListStreamsRequestDict` | `amazon_kinesis_video_streams/models/list_streams_request.py` |
| `ListStreamsOutput` | `amazon_kinesis_video_streams/models/list_streams_output.py` |
| `ListStreamsErrorBody` | `amazon_kinesis_video_streams/errors/list_streams_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |

### client.streams.update_stream

- **Route**: `POST /updateStream`
- **Auth**: `sigv4`
- **Signature**: `def update_stream(*, body: UpdateStreamRequest | UpdateStreamRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateStreamErrorBody]`
- **Error**: `UpdateStreamErrorBody` — **Case A (typed)**
- **Error arms**: `ClientLimitExceededException` [400] · `NotAuthorizedException` [401] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateStreamRequest` | `amazon_kinesis_video_streams/models/update_stream_request.py` |
| `UpdateStreamRequestDict` | `amazon_kinesis_video_streams/models/update_stream_request.py` |
| `UpdateStreamErrorBody` | `amazon_kinesis_video_streams/errors/update_stream_error.py` |
| `ClientLimitExceededException` | `amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py` |
| `NotAuthorizedException` | `amazon_kinesis_video_streams/models/not_authorized_exception.py` |
| `ResourceNotFoundException` | `amazon_kinesis_video_streams/models/resource_not_found_exception.py` |

