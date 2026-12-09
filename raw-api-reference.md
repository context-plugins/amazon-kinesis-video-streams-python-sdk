# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonKinesisVideoStreamsClient](amazon_kinesis_video_streams/client.py)

## Operations

> Source: [Operations](amazon_kinesis_video_streams/apis/operations.py)

<details>
<summary><code>def delete_edge_configuration(*, body: DeleteEdgeConfigurationRequest | DeleteEdgeConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteEdgeConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

An asynchronous API that deletes a stream’s existing edge configuration, as well as the corresponding media from the Edge Agent. When you invoke this API, the sync status is set to DELETING. A deletion process starts, in which active edge jobs are stopped and all media is deleted from the edge device. The time to delete varies, depending on the total amount of stored media. If the deletion process fails, the sync status changes to DELETE_FAILED. You will need to re-try the deletion. When the deletion process has completed successfully, the edge configuration is no longer accessible.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_edge_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEdgeConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_edge_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEdgeConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteEdgeConfigurationRequest](amazon_kinesis_video_streams/models/delete_edge_configuration_request.py) \| [DeleteEdgeConfigurationRequestDict](amazon_kinesis_video_streams/models/delete_edge_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteEdgeConfigurationErrorBody](amazon_kinesis_video_streams/errors/delete_edge_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteEdgeConfigurationErrorBody](amazon_kinesis_video_streams/errors/delete_edge_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[AccessDeniedException](amazon_kinesis_video_streams/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_edge_configuration(*, body: DescribeEdgeConfigurationRequest | DescribeEdgeConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeEdgeConfigurationOutput, DescribeEdgeConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes a stream’s edge configuration that was set using the StartEdgeConfigurationUpdate API and the latest status of the edge agent's recorder and uploader jobs. Use this API to get the status of the configuration to determine if the configuration is in sync with the Edge Agent. Use this API to evaluate the health of the Edge Agent.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_edge_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeEdgeConfigurationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEdgeConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_edge_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeEdgeConfigurationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEdgeConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeEdgeConfigurationRequest](amazon_kinesis_video_streams/models/describe_edge_configuration_request.py) \| [DescribeEdgeConfigurationRequestDict](amazon_kinesis_video_streams/models/describe_edge_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;[DescribeEdgeConfigurationOutput](amazon_kinesis_video_streams/models/describe_edge_configuration_output.py), [DescribeEdgeConfigurationErrorBody](amazon_kinesis_video_streams/errors/describe_edge_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeEdgeConfigurationOutput](amazon_kinesis_video_streams/models/describe_edge_configuration_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeEdgeConfigurationErrorBody](amazon_kinesis_video_streams/errors/describe_edge_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[AccessDeniedException](amazon_kinesis_video_streams/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_image_generation_configuration(*, body: DescribeImageGenerationConfigurationRequest | DescribeImageGenerationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeImageGenerationConfigurationOutput, DescribeImageGenerationConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the ImageGenerationConfiguration for a given Kinesis video stream.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_image_generation_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeImageGenerationConfigurationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeImageGenerationConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_image_generation_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeImageGenerationConfigurationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeImageGenerationConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeImageGenerationConfigurationRequest](amazon_kinesis_video_streams/models/describe_image_generation_configuration_request.py) \| [DescribeImageGenerationConfigurationRequestDict](amazon_kinesis_video_streams/models/describe_image_generation_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;[DescribeImageGenerationConfigurationOutput](amazon_kinesis_video_streams/models/describe_image_generation_configuration_output.py), [DescribeImageGenerationConfigurationErrorBody](amazon_kinesis_video_streams/errors/describe_image_generation_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeImageGenerationConfigurationOutput](amazon_kinesis_video_streams/models/describe_image_generation_configuration_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeImageGenerationConfigurationErrorBody](amazon_kinesis_video_streams/errors/describe_image_generation_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[AccessDeniedException](amazon_kinesis_video_streams/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_mapped_resource_configuration(*, body: DescribeMappedResourceConfigurationRequest | DescribeMappedResourceConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeMappedResourceConfigurationOutput, DescribeMappedResourceConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the most current information about the stream. The streamName or streamARN should be provided in the input.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_mapped_resource_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeMappedResourceConfigurationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMappedResourceConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_mapped_resource_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeMappedResourceConfigurationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMappedResourceConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeMappedResourceConfigurationRequest](amazon_kinesis_video_streams/models/describe_mapped_resource_configuration_request.py) \| [DescribeMappedResourceConfigurationRequestDict](amazon_kinesis_video_streams/models/describe_mapped_resource_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;[DescribeMappedResourceConfigurationOutput](amazon_kinesis_video_streams/models/describe_mapped_resource_configuration_output.py), [DescribeMappedResourceConfigurationErrorBody](amazon_kinesis_video_streams/errors/describe_mapped_resource_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeMappedResourceConfigurationOutput](amazon_kinesis_video_streams/models/describe_mapped_resource_configuration_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeMappedResourceConfigurationErrorBody](amazon_kinesis_video_streams/errors/describe_mapped_resource_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[AccessDeniedException](amazon_kinesis_video_streams/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_media_storage_configuration(*, body: DescribeMediaStorageConfigurationRequest | DescribeMediaStorageConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeMediaStorageConfigurationOutput, DescribeMediaStorageConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the most current information about the channel. Specify the ChannelName or ChannelARN in the input.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_media_storage_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeMediaStorageConfigurationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMediaStorageConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_media_storage_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeMediaStorageConfigurationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMediaStorageConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeMediaStorageConfigurationRequest](amazon_kinesis_video_streams/models/describe_media_storage_configuration_request.py) \| [DescribeMediaStorageConfigurationRequestDict](amazon_kinesis_video_streams/models/describe_media_storage_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;[DescribeMediaStorageConfigurationOutput](amazon_kinesis_video_streams/models/describe_media_storage_configuration_output.py), [DescribeMediaStorageConfigurationErrorBody](amazon_kinesis_video_streams/errors/describe_media_storage_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeMediaStorageConfigurationOutput](amazon_kinesis_video_streams/models/describe_media_storage_configuration_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeMediaStorageConfigurationErrorBody](amazon_kinesis_video_streams/errors/describe_media_storage_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[AccessDeniedException](amazon_kinesis_video_streams/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_notification_configuration(*, body: DescribeNotificationConfigurationRequest | DescribeNotificationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeNotificationConfigurationOutput, DescribeNotificationConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the NotificationConfiguration for a given Kinesis video stream.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_notification_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeNotificationConfigurationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeNotificationConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_notification_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeNotificationConfigurationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeNotificationConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeNotificationConfigurationRequest](amazon_kinesis_video_streams/models/describe_notification_configuration_request.py) \| [DescribeNotificationConfigurationRequestDict](amazon_kinesis_video_streams/models/describe_notification_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;[DescribeNotificationConfigurationOutput](amazon_kinesis_video_streams/models/describe_notification_configuration_output.py), [DescribeNotificationConfigurationErrorBody](amazon_kinesis_video_streams/errors/describe_notification_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeNotificationConfigurationOutput](amazon_kinesis_video_streams/models/describe_notification_configuration_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeNotificationConfigurationErrorBody](amazon_kinesis_video_streams/errors/describe_notification_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[AccessDeniedException](amazon_kinesis_video_streams/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_stream_storage_configuration(*, body: DescribeStreamStorageConfigurationRequest | DescribeStreamStorageConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeStreamStorageConfigurationOutput, DescribeStreamStorageConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the current storage configuration for the specified Kinesis video stream. In the request, you must specify either the StreamName or the StreamARN. You must have permissions for the KinesisVideo:DescribeStreamStorageConfiguration action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_stream_storage_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeStreamStorageConfigurationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeStreamStorageConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_stream_storage_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeStreamStorageConfigurationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeStreamStorageConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeStreamStorageConfigurationRequest](amazon_kinesis_video_streams/models/describe_stream_storage_configuration_request.py) \| [DescribeStreamStorageConfigurationRequestDict](amazon_kinesis_video_streams/models/describe_stream_storage_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;[DescribeStreamStorageConfigurationOutput](amazon_kinesis_video_streams/models/describe_stream_storage_configuration_output.py), [DescribeStreamStorageConfigurationErrorBody](amazon_kinesis_video_streams/errors/describe_stream_storage_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeStreamStorageConfigurationOutput](amazon_kinesis_video_streams/models/describe_stream_storage_configuration_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeStreamStorageConfigurationErrorBody](amazon_kinesis_video_streams/errors/describe_stream_storage_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[AccessDeniedException](amazon_kinesis_video_streams/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_clip(*, body: GetClipRequest | GetClipRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetClipOutput, GetClipErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Downloads an MP4 file (clip) containing the archived, on-demand media from the specified video stream over the specified time range. Both the StreamName and the StreamARN parameters are optional, but you must specify either the StreamName or the StreamARN when invoking this API operation. As a prerequisite to using GetCLip API, you must obtain an endpoint using GetDataEndpoint, specifying GET_CLIP for the APIName parameter. An Amazon Kinesis video stream has the following requirements for providing data through MP4: The media must contain h.264 or h.265 encoded video and, optionally, AAC or G.711 encoded audio. Specifically, the codec ID of track 1 should be V_MPEG/ISO/AVC (for h.264) or V_MPEGH/ISO/HEVC (for H.265). Optionally, the codec ID of track 2 should be A_AAC (for AAC) or A_MS/ACM (for G.711). Data retention must be greater than 0. The video track of each fragment must contain codec private data in the Advanced Video Coding (AVC) for H.264 format and HEVC for H.265 format. For more information, see MPEG-4 specification ISO/IEC 14496-15. For information about adapting stream data to a given format, see NAL Adaptation Flags. The audio track (if present) of each fragment must

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_clip()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetClipOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetClipErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_clip()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetClipOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetClipErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetClipRequest](amazon_kinesis_video_streams/models/get_clip_request.py) \| [GetClipRequestDict](amazon_kinesis_video_streams/models/get_clip_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;[GetClipOutput](amazon_kinesis_video_streams/models/get_clip_output.py), [GetClipErrorBody](amazon_kinesis_video_streams/errors/get_clip_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetClipOutput](amazon_kinesis_video_streams/models/get_clip_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetClipErrorBody](amazon_kinesis_video_streams/errors/get_clip_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[NotAuthorizedException](amazon_kinesis_video_streams/models/not_authorized_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_dash_streaming_session_url(*, body: GetDashStreamingSessionUrlRequest | GetDashStreamingSessionUrlRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDashStreamingSessionUrlOutput, GetDashStreamingSessionUrlErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves an MPEG Dynamic Adaptive Streaming over HTTP (DASH) URL for the stream. You can then open the URL in a media player to view the stream contents. Both the StreamName and the StreamARN parameters are optional, but you must specify either the StreamName or the StreamARN when invoking this API operation. An Amazon Kinesis video stream has the following requirements for providing data through MPEG-DASH: The media must contain h.264 or h.265 encoded video and, optionally, AAC or G.711 encoded audio. Specifically, the codec ID of track 1 should be V_MPEG/ISO/AVC (for h.264) or V_MPEGH/ISO/HEVC (for H.265). Optionally, the codec ID of track 2 should be A_AAC (for AAC) or A_MS/ACM (for G.711). Data retention must be greater than 0. The video track of each fragment must contain codec private data in the Advanced Video Coding (AVC) for H.264 format and HEVC for H.265 format. For more information, see MPEG-4 specification ISO/IEC 14496-15. For information about adapting stream data to a given format, see NAL Adaptation Flags. The audio track (if present) of each fragment must contain codec private data in the AAC format (AAC specification ISO/IEC 13818-7) or the MS Wave format. The f

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_dash_streaming_session_url()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDashStreamingSessionUrlOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDashStreamingSessionUrlErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_dash_streaming_session_url()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDashStreamingSessionUrlOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDashStreamingSessionUrlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetDashStreamingSessionUrlRequest](amazon_kinesis_video_streams/models/get_dash_streaming_session_url_request.py) \| [GetDashStreamingSessionUrlRequestDict](amazon_kinesis_video_streams/models/get_dash_streaming_session_url_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;[GetDashStreamingSessionUrlOutput](amazon_kinesis_video_streams/models/get_dash_streaming_session_url_output.py), [GetDashStreamingSessionUrlErrorBody](amazon_kinesis_video_streams/errors/get_dash_streaming_session_url_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDashStreamingSessionUrlOutput](amazon_kinesis_video_streams/models/get_dash_streaming_session_url_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDashStreamingSessionUrlErrorBody](amazon_kinesis_video_streams/errors/get_dash_streaming_session_url_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[NotAuthorizedException](amazon_kinesis_video_streams/models/not_authorized_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_data_endpoint(*, body: GetDataEndpointRequest | GetDataEndpointRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDataEndpointOutput, GetDataEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets an endpoint for a specified stream for either reading or writing. Use this endpoint in your application to read from the specified stream (using the GetMedia or GetMediaForFragmentList operations) or write to it (using the PutMedia operation). The returned endpoint does not have the API name appended. The client needs to add the API name to the returned endpoint. In the request, specify the stream either by StreamName or StreamARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_data_endpoint()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDataEndpointOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDataEndpointErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_data_endpoint()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDataEndpointOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDataEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetDataEndpointRequest](amazon_kinesis_video_streams/models/get_data_endpoint_request.py) \| [GetDataEndpointRequestDict](amazon_kinesis_video_streams/models/get_data_endpoint_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;[GetDataEndpointOutput](amazon_kinesis_video_streams/models/get_data_endpoint_output.py), [GetDataEndpointErrorBody](amazon_kinesis_video_streams/errors/get_data_endpoint_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDataEndpointOutput](amazon_kinesis_video_streams/models/get_data_endpoint_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDataEndpointErrorBody](amazon_kinesis_video_streams/errors/get_data_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[NotAuthorizedException](amazon_kinesis_video_streams/models/not_authorized_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hls_streaming_session_url(*, body: GetHlsStreamingSessionUrlRequest | GetHlsStreamingSessionUrlRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetHlsStreamingSessionUrlOutput, GetHlsStreamingSessionUrlErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves an HTTP Live Streaming (HLS) URL for the stream. You can then open the URL in a browser or media player to view the stream contents. Both the StreamName and the StreamARN parameters are optional, but you must specify either the StreamName or the StreamARN when invoking this API operation. An Amazon Kinesis video stream has the following requirements for providing data through HLS: For streaming video, the media must contain H.264 or H.265 encoded video and, optionally, AAC encoded audio. Specifically, the codec ID of track 1 should be V_MPEG/ISO/AVC (for H.264) or V_MPEG/ISO/HEVC (for H.265). Optionally, the codec ID of track 2 should be A_AAC. For audio only streaming, the codec ID of track 1 should be A_AAC. Data retention must be greater than 0. The video track of each fragment must contain codec private data in the Advanced Video Coding (AVC) for H.264 format or HEVC for H.265 format (MPEG-4 specification ISO/IEC 14496-15). For information about adapting stream data to a given format, see NAL Adaptation Flags. The audio track (if present) of each fragment must contain codec private data in the AAC format (AAC specification ISO/IEC 13818-7). Kinesis Video Streams HLS s

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_hls_streaming_session_url()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetHlsStreamingSessionUrlOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetHlsStreamingSessionUrlErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_hls_streaming_session_url()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetHlsStreamingSessionUrlOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetHlsStreamingSessionUrlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetHlsStreamingSessionUrlRequest](amazon_kinesis_video_streams/models/get_hls_streaming_session_url_request.py) \| [GetHlsStreamingSessionUrlRequestDict](amazon_kinesis_video_streams/models/get_hls_streaming_session_url_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;[GetHlsStreamingSessionUrlOutput](amazon_kinesis_video_streams/models/get_hls_streaming_session_url_output.py), [GetHlsStreamingSessionUrlErrorBody](amazon_kinesis_video_streams/errors/get_hls_streaming_session_url_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetHlsStreamingSessionUrlOutput](amazon_kinesis_video_streams/models/get_hls_streaming_session_url_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetHlsStreamingSessionUrlErrorBody](amazon_kinesis_video_streams/errors/get_hls_streaming_session_url_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[NotAuthorizedException](amazon_kinesis_video_streams/models/not_authorized_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_ice_server_config(*, body: V1GetIceServerConfigRequest | V1GetIceServerConfigRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetIceServerConfigResponse, GetIceServerConfigErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the Interactive Connectivity Establishment (ICE) server configuration information, including URIs, username, and password which can be used to configure the WebRTC connection. The ICE component uses this configuration information to setup the WebRTC connection, including authenticating with the Traversal Using Relays around NAT (TURN) relay server. TURN is a protocol that is used to improve the connectivity of peer-to-peer applications. By providing a cloud-based relay service, TURN ensures that a connection can be established even when one or more peers are incapable of a direct peer-to-peer connection. For more information, see A REST API For Access To TURN Services. You can invoke this API to establish a fallback mechanism in case either of the peers is unable to establish a direct peer-to-peer connection over a signaling channel. You must specify either a signaling channel ARN or the client ID in order to invoke this API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_ice_server_config()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIceServerConfigResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIceServerConfigErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_ice_server_config()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIceServerConfigResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIceServerConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V1GetIceServerConfigRequest](amazon_kinesis_video_streams/models/v1_get_ice_server_config_request.py) \| [V1GetIceServerConfigRequestDict](amazon_kinesis_video_streams/models/v1_get_ice_server_config_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;[GetIceServerConfigResponse](amazon_kinesis_video_streams/models/get_ice_server_config_response.py), [GetIceServerConfigErrorBody](amazon_kinesis_video_streams/errors/get_ice_server_config_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetIceServerConfigResponse](amazon_kinesis_video_streams/models/get_ice_server_config_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetIceServerConfigErrorBody](amazon_kinesis_video_streams/errors/get_ice_server_config_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[NotAuthorizedException](amazon_kinesis_video_streams/models/not_authorized_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_images(*, body: GetImagesRequest | GetImagesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetImagesOutput, GetImagesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of images corresponding to each timestamp for a given time range, sampling interval, and image format configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_images()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetImagesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetImagesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_images()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetImagesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetImagesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetImagesRequest](amazon_kinesis_video_streams/models/get_images_request.py) \| [GetImagesRequestDict](amazon_kinesis_video_streams/models/get_images_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;[GetImagesOutput](amazon_kinesis_video_streams/models/get_images_output.py), [GetImagesErrorBody](amazon_kinesis_video_streams/errors/get_images_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetImagesOutput](amazon_kinesis_video_streams/models/get_images_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetImagesErrorBody](amazon_kinesis_video_streams/errors/get_images_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[NotAuthorizedException](amazon_kinesis_video_streams/models/not_authorized_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_media(*, body: GetMediaRequest | GetMediaRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetMediaOutput, GetMediaErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use this API to retrieve media content from a Kinesis video stream. In the request, you identify the stream name or stream Amazon Resource Name (ARN), and the starting chunk. Kinesis Video Streams then returns a stream of chunks in order by fragment number. You must first call the GetDataEndpoint API to get an endpoint. Then send the GetMedia requests to this endpoint using the --endpoint-url parameter. When you put media data (fragments) on a stream, Kinesis Video Streams stores each incoming fragment and related metadata in what is called a "chunk." For more information, see PutMedia. The GetMedia API returns a stream of these chunks starting from the chunk that you specify in the request. The following limits apply when using the GetMedia API: A client can call GetMedia up to five times per second per stream. Kinesis Video Streams sends media data at a rate of up to 25 megabytes per second (or 200 megabits per second) during a GetMedia session. If an error is thrown after invoking a Kinesis Video Streams media API, in addition to the HTTP status code and the response body, it includes the following pieces of information: x-amz-ErrorType HTTP header – contains a more specific err

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_media()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMediaOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMediaErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_media()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMediaOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMediaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetMediaRequest](amazon_kinesis_video_streams/models/get_media_request.py) \| [GetMediaRequestDict](amazon_kinesis_video_streams/models/get_media_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;[GetMediaOutput](amazon_kinesis_video_streams/models/get_media_output.py), [GetMediaErrorBody](amazon_kinesis_video_streams/errors/get_media_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetMediaOutput](amazon_kinesis_video_streams/models/get_media_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMediaErrorBody](amazon_kinesis_video_streams/errors/get_media_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[NotAuthorizedException](amazon_kinesis_video_streams/models/not_authorized_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_media_for_fragment_list(*, body: GetMediaForFragmentListRequest | GetMediaForFragmentListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetMediaForFragmentListOutput, GetMediaForFragmentListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets media for a list of fragments (specified by fragment number) from the archived data in an Amazon Kinesis video stream. You must first call the GetDataEndpoint API to get an endpoint. Then send the GetMediaForFragmentList requests to this endpoint using the --endpoint-url parameter. For limits, see Kinesis Video Streams Limits. If an error is thrown after invoking a Kinesis Video Streams archived media API, in addition to the HTTP status code and the response body, it includes the following pieces of information: x-amz-ErrorType HTTP header – contains a more specific error type in addition to what the HTTP status code provides. x-amz-RequestId HTTP header – if you want to report an issue to Amazon Web Services, the support team can better diagnose the problem if given the Request Id. Both the HTTP status code and the ErrorType header can be utilized to make programmatic decisions about whether errors are retry-able and under what conditions, as well as provide information on what actions the client programmer might need to take in order to successfully try again. For more information, see the Errors section at the bottom of this topic, as well as Common Errors.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_media_for_fragment_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMediaForFragmentListOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMediaForFragmentListErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_media_for_fragment_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMediaForFragmentListOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMediaForFragmentListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetMediaForFragmentListRequest](amazon_kinesis_video_streams/models/get_media_for_fragment_list_request.py) \| [GetMediaForFragmentListRequestDict](amazon_kinesis_video_streams/models/get_media_for_fragment_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;[GetMediaForFragmentListOutput](amazon_kinesis_video_streams/models/get_media_for_fragment_list_output.py), [GetMediaForFragmentListErrorBody](amazon_kinesis_video_streams/errors/get_media_for_fragment_list_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetMediaForFragmentListOutput](amazon_kinesis_video_streams/models/get_media_for_fragment_list_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMediaForFragmentListErrorBody](amazon_kinesis_video_streams/errors/get_media_for_fragment_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[NotAuthorizedException](amazon_kinesis_video_streams/models/not_authorized_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_signaling_channel_endpoint(*, body: GetSignalingChannelEndpointRequest | GetSignalingChannelEndpointRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetSignalingChannelEndpointOutput, GetSignalingChannelEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides an endpoint for the specified signaling channel to send and receive messages. This API uses the SingleMasterChannelEndpointConfiguration input parameter, which consists of the Protocols and Role properties. Protocols is used to determine the communication mechanism. For example, if you specify WSS as the protocol, this API produces a secure websocket endpoint. If you specify HTTPS as the protocol, this API generates an HTTPS endpoint. If you specify WEBRTC as the protocol, but the signaling channel isn't configured for ingestion, you will receive the error InvalidArgumentException. Role determines the messaging permissions. A MASTER role results in this API generating an endpoint that a client can use to communicate with any of the viewers on the channel. A VIEWER role results in this API generating an endpoint that a client can use to communicate only with a MASTER.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_signaling_channel_endpoint()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSignalingChannelEndpointOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSignalingChannelEndpointErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_signaling_channel_endpoint()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSignalingChannelEndpointOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSignalingChannelEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetSignalingChannelEndpointRequest](amazon_kinesis_video_streams/models/get_signaling_channel_endpoint_request.py) \| [GetSignalingChannelEndpointRequestDict](amazon_kinesis_video_streams/models/get_signaling_channel_endpoint_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;[GetSignalingChannelEndpointOutput](amazon_kinesis_video_streams/models/get_signaling_channel_endpoint_output.py), [GetSignalingChannelEndpointErrorBody](amazon_kinesis_video_streams/errors/get_signaling_channel_endpoint_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetSignalingChannelEndpointOutput](amazon_kinesis_video_streams/models/get_signaling_channel_endpoint_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSignalingChannelEndpointErrorBody](amazon_kinesis_video_streams/errors/get_signaling_channel_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[AccessDeniedException](amazon_kinesis_video_streams/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def join_storage_session(*, body: JoinStorageSessionRequest | JoinStorageSessionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, JoinStorageSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Before using this API, you must call the GetSignalingChannelEndpoint API to request the WEBRTC endpoint. You then specify the endpoint and region in your JoinStorageSession API request. Join the ongoing one way-video and/or multi-way audio WebRTC session as a video producing device for an input channel. If there’s no existing session for the channel, a new streaming session needs to be created, and the Amazon Resource Name (ARN) of the signaling channel must be provided. Currently for the SINGLE_MASTER type, a video producing device is able to ingest both audio and video media into a stream. Only video producing devices can join the session and record media. Both audio and video tracks are currently required for WebRTC ingestion. Current requirements: Video track: H.264 Audio track: Opus The resulting ingested video in the Kinesis video stream will have the following parameters: H.264 video and AAC audio. Once a master participant has negotiated a connection through WebRTC, the ingested media session will be stored in the Kinesis video stream. Multiple viewers are then able to play back real-time media through our Playback APIs. You can also use existing Kinesis Video Streams featu

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.join_storage_session()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type JoinStorageSessionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.join_storage_session()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type JoinStorageSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[JoinStorageSessionRequest](amazon_kinesis_video_streams/models/join_storage_session_request.py) \| [JoinStorageSessionRequestDict](amazon_kinesis_video_streams/models/join_storage_session_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;str, [JoinStorageSessionErrorBody](amazon_kinesis_video_streams/errors/join_storage_session_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[JoinStorageSessionErrorBody](amazon_kinesis_video_streams/errors/join_storage_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[KinesisvideoClientLimitExceededException](amazon_kinesis_video_streams/models/kinesisvideo_client_limit_exceeded_exception.py)</code> |
| 403 | <code>[KinesisvideoAccessDeniedException](amazon_kinesis_video_streams/models/kinesisvideo_access_denied_exception.py)</code> |
| 404 | <code>[KinesisvideoResourceNotFoundException](amazon_kinesis_video_streams/models/kinesisvideo_resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def join_storage_session_as_viewer(*, body: JoinStorageSessionAsViewerRequest | JoinStorageSessionAsViewerRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, JoinStorageSessionAsViewerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Join the ongoing one way-video and/or multi-way audio WebRTC session as a viewer for an input channel. If there’s no existing session for the channel, create a new streaming session and provide the Amazon Resource Name (ARN) of the signaling channel (channelArn) and client id (clientId). Currently for SINGLE_MASTER type, a video producing device is able to ingest both audio and video media into a stream, while viewers can only ingest audio. Both a video producing device and viewers can join a session first and wait for other participants. While participants are having peer to peer conversations through WebRTC, the ingested media session will be stored into the Kinesis Video Stream. Multiple viewers are able to playback real-time media. Customers can also use existing Kinesis Video Streams features like HLS or DASH playback, Image generation, and more with ingested WebRTC media. If there’s an existing session with the same clientId that's found in the join session request, the new request takes precedence.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.join_storage_session_as_viewer()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type JoinStorageSessionAsViewerErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.join_storage_session_as_viewer()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type JoinStorageSessionAsViewerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[JoinStorageSessionAsViewerRequest](amazon_kinesis_video_streams/models/join_storage_session_as_viewer_request.py) \| [JoinStorageSessionAsViewerRequestDict](amazon_kinesis_video_streams/models/join_storage_session_as_viewer_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;str, [JoinStorageSessionAsViewerErrorBody](amazon_kinesis_video_streams/errors/join_storage_session_as_viewer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[JoinStorageSessionAsViewerErrorBody](amazon_kinesis_video_streams/errors/join_storage_session_as_viewer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[KinesisvideoClientLimitExceededException](amazon_kinesis_video_streams/models/kinesisvideo_client_limit_exceeded_exception.py)</code> |
| 403 | <code>[KinesisvideoAccessDeniedException](amazon_kinesis_video_streams/models/kinesisvideo_access_denied_exception.py)</code> |
| 404 | <code>[KinesisvideoResourceNotFoundException](amazon_kinesis_video_streams/models/kinesisvideo_resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_edge_agent_configurations(*, body: ListEdgeAgentConfigurationsRequest | ListEdgeAgentConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListEdgeAgentConfigurationsOutput, ListEdgeAgentConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns an array of edge configurations associated with the specified Edge Agent. In the request, you must specify the Edge Agent HubDeviceArn.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_edge_agent_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEdgeAgentConfigurationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEdgeAgentConfigurationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_edge_agent_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEdgeAgentConfigurationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEdgeAgentConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListEdgeAgentConfigurationsRequest](amazon_kinesis_video_streams/models/list_edge_agent_configurations_request.py) \| [ListEdgeAgentConfigurationsRequestDict](amazon_kinesis_video_streams/models/list_edge_agent_configurations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;[ListEdgeAgentConfigurationsOutput](amazon_kinesis_video_streams/models/list_edge_agent_configurations_output.py), [ListEdgeAgentConfigurationsErrorBody](amazon_kinesis_video_streams/errors/list_edge_agent_configurations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListEdgeAgentConfigurationsOutput](amazon_kinesis_video_streams/models/list_edge_agent_configurations_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListEdgeAgentConfigurationsErrorBody](amazon_kinesis_video_streams/errors/list_edge_agent_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[NotAuthorizedException](amazon_kinesis_video_streams/models/not_authorized_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_fragments(*, body: ListFragmentsRequest | ListFragmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListFragmentsOutput, ListFragmentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of Fragment objects from the specified stream and timestamp range within the archived data. Listing fragments is eventually consistent. This means that even if the producer receives an acknowledgment that a fragment is persisted, the result might not be returned immediately from a request to ListFragments. However, results are typically available in less than one second. You must first call the GetDataEndpoint API to get an endpoint. Then send the ListFragments requests to this endpoint using the --endpoint-url parameter. If an error is thrown after invoking a Kinesis Video Streams archived media API, in addition to the HTTP status code and the response body, it includes the following pieces of information: x-amz-ErrorType HTTP header – contains a more specific error type in addition to what the HTTP status code provides. x-amz-RequestId HTTP header – if you want to report an issue to Amazon Web Services, the support team can better diagnose the problem if given the Request Id. Both the HTTP status code and the ErrorType header can be utilized to make programmatic decisions about whether errors are retry-able and under what conditions, as well as provide information

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_fragments()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFragmentsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFragmentsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_fragments()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFragmentsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFragmentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListFragmentsRequest](amazon_kinesis_video_streams/models/list_fragments_request.py) \| [ListFragmentsRequestDict](amazon_kinesis_video_streams/models/list_fragments_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;[ListFragmentsOutput](amazon_kinesis_video_streams/models/list_fragments_output.py), [ListFragmentsErrorBody](amazon_kinesis_video_streams/errors/list_fragments_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListFragmentsOutput](amazon_kinesis_video_streams/models/list_fragments_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListFragmentsErrorBody](amazon_kinesis_video_streams/errors/list_fragments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[NotAuthorizedException](amazon_kinesis_video_streams/models/not_authorized_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(*, body: ListTagsForResourceRequest | ListTagsForResourceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceOutput, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of tags associated with the specified signaling channel.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_tags_for_resource()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_tags_for_resource()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListTagsForResourceRequest](amazon_kinesis_video_streams/models/list_tags_for_resource_request.py) \| [ListTagsForResourceRequestDict](amazon_kinesis_video_streams/models/list_tags_for_resource_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;[ListTagsForResourceOutput](amazon_kinesis_video_streams/models/list_tags_for_resource_output.py), [ListTagsForResourceErrorBody](amazon_kinesis_video_streams/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceOutput](amazon_kinesis_video_streams/models/list_tags_for_resource_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_kinesis_video_streams/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[AccessDeniedException](amazon_kinesis_video_streams/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_stream(*, body: ListTagsForStreamRequest | ListTagsForStreamRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForStreamOutput, ListTagsForStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of tags associated with the specified stream. In the request, you must specify either the StreamName or the StreamARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_tags_for_stream()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForStreamOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForStreamErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_tags_for_stream()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForStreamOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListTagsForStreamRequest](amazon_kinesis_video_streams/models/list_tags_for_stream_request.py) \| [ListTagsForStreamRequestDict](amazon_kinesis_video_streams/models/list_tags_for_stream_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;[ListTagsForStreamOutput](amazon_kinesis_video_streams/models/list_tags_for_stream_output.py), [ListTagsForStreamErrorBody](amazon_kinesis_video_streams/errors/list_tags_for_stream_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForStreamOutput](amazon_kinesis_video_streams/models/list_tags_for_stream_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForStreamErrorBody](amazon_kinesis_video_streams/errors/list_tags_for_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[NotAuthorizedException](amazon_kinesis_video_streams/models/not_authorized_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def send_alexa_offer_to_master(*, body: V1SendAlexaOfferToMasterRequest | V1SendAlexaOfferToMasterRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SendAlexaOfferToMasterResponse, SendAlexaOfferToMasterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API allows you to connect WebRTC-enabled devices with Alexa display devices. When invoked, it sends the Alexa Session Description Protocol (SDP) offer to the master peer. The offer is delivered as soon as the master is connected to the specified signaling channel. This API returns the SDP answer from the connected master. If the master is not connected to the signaling channel, redelivery requests are made until the message expires.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.send_alexa_offer_to_master()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SendAlexaOfferToMasterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendAlexaOfferToMasterErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.send_alexa_offer_to_master()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SendAlexaOfferToMasterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendAlexaOfferToMasterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V1SendAlexaOfferToMasterRequest](amazon_kinesis_video_streams/models/v1_send_alexa_offer_to_master_request.py) \| [V1SendAlexaOfferToMasterRequestDict](amazon_kinesis_video_streams/models/v1_send_alexa_offer_to_master_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;[SendAlexaOfferToMasterResponse](amazon_kinesis_video_streams/models/send_alexa_offer_to_master_response.py), [SendAlexaOfferToMasterErrorBody](amazon_kinesis_video_streams/errors/send_alexa_offer_to_master_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SendAlexaOfferToMasterResponse](amazon_kinesis_video_streams/models/send_alexa_offer_to_master_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[SendAlexaOfferToMasterErrorBody](amazon_kinesis_video_streams/errors/send_alexa_offer_to_master_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[NotAuthorizedException](amazon_kinesis_video_streams/models/not_authorized_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_edge_configuration_update(*, body: StartEdgeConfigurationUpdateRequest | StartEdgeConfigurationUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartEdgeConfigurationUpdateOutput, StartEdgeConfigurationUpdateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

An asynchronous API that updates a stream’s existing edge configuration. The Kinesis Video Stream will sync the stream’s edge configuration with the Edge Agent IoT Greengrass component that runs on an IoT Hub Device, setup at your premise. The time to sync can vary and depends on the connectivity of the Hub Device. The SyncStatus will be updated as the edge configuration is acknowledged, and synced with the Edge Agent. If this API is invoked for the first time, a new edge configuration will be created for the stream, and the sync status will be set to SYNCING. You will have to wait for the sync status to reach a terminal state such as: IN_SYNC, or SYNC_FAILED, before using this API again. If you invoke this API during the syncing process, a ResourceInUseException will be thrown. The connectivity of the stream’s edge configuration and the Edge Agent will be retried for 15 minutes. After 15 minutes, the status will transition into the SYNC_FAILED state. To move an edge configuration from one device to another, use DeleteEdgeConfiguration to delete the current edge configuration. You can then invoke StartEdgeConfigurationUpdate with an updated Hub Device ARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_edge_configuration_update()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartEdgeConfigurationUpdateOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartEdgeConfigurationUpdateErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_edge_configuration_update()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartEdgeConfigurationUpdateOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartEdgeConfigurationUpdateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[StartEdgeConfigurationUpdateRequest](amazon_kinesis_video_streams/models/start_edge_configuration_update_request.py) \| [StartEdgeConfigurationUpdateRequestDict](amazon_kinesis_video_streams/models/start_edge_configuration_update_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;[StartEdgeConfigurationUpdateOutput](amazon_kinesis_video_streams/models/start_edge_configuration_update_output.py), [StartEdgeConfigurationUpdateErrorBody](amazon_kinesis_video_streams/errors/start_edge_configuration_update_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartEdgeConfigurationUpdateOutput](amazon_kinesis_video_streams/models/start_edge_configuration_update_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartEdgeConfigurationUpdateErrorBody](amazon_kinesis_video_streams/errors/start_edge_configuration_update_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[AccessDeniedException](amazon_kinesis_video_streams/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(*, body: TagResourceRequest | TagResourceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds one or more tags to a signaling channel. A tag is a key-value pair (the value is optional) that you can define and assign to Amazon Web Services resources. If you specify a tag that already exists, the tag value is replaced with the value that you specify in the request. For more information, see Using Cost Allocation Tags in the Billing and Cost Management and Cost Management User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.tag_resource()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.tag_resource()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TagResourceRequest](amazon_kinesis_video_streams/models/tag_resource_request.py) \| [TagResourceRequestDict](amazon_kinesis_video_streams/models/tag_resource_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceErrorBody](amazon_kinesis_video_streams/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_kinesis_video_streams/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[AccessDeniedException](amazon_kinesis_video_streams/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_stream(*, body: TagStreamRequest | TagStreamRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds one or more tags to a stream. A tag is a key-value pair (the value is optional) that you can define and assign to Amazon Web Services resources. If you specify a tag that already exists, the tag value is replaced with the value that you specify in the request. For more information, see Using Cost Allocation Tags in the Billing and Cost Management and Cost Management User Guide. You must provide either the StreamName or the StreamARN. This operation requires permission for the KinesisVideo:TagStream action. A Kinesis video stream can support up to 50 tags.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.tag_stream()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagStreamErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.tag_stream()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TagStreamRequest](amazon_kinesis_video_streams/models/tag_stream_request.py) \| [TagStreamRequestDict](amazon_kinesis_video_streams/models/tag_stream_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;dict&#91;str, Any&#93;, [TagStreamErrorBody](amazon_kinesis_video_streams/errors/tag_stream_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagStreamErrorBody](amazon_kinesis_video_streams/errors/tag_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[NotAuthorizedException](amazon_kinesis_video_streams/models/not_authorized_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(*, body: UntagResourceRequest | UntagResourceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one or more tags from a signaling channel. In the request, specify only a tag key or keys; don't specify the value. If you specify a tag key that does not exist, it's ignored.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.untag_resource()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.untag_resource()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UntagResourceRequest](amazon_kinesis_video_streams/models/untag_resource_request.py) \| [UntagResourceRequestDict](amazon_kinesis_video_streams/models/untag_resource_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceErrorBody](amazon_kinesis_video_streams/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_kinesis_video_streams/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[AccessDeniedException](amazon_kinesis_video_streams/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_stream(*, body: UntagStreamRequest | UntagStreamRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one or more tags from a stream. In the request, specify only a tag key or keys; don't specify the value. If you specify a tag key that does not exist, it's ignored. In the request, you must provide the StreamName or StreamARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.untag_stream()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagStreamErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.untag_stream()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UntagStreamRequest](amazon_kinesis_video_streams/models/untag_stream_request.py) \| [UntagStreamRequestDict](amazon_kinesis_video_streams/models/untag_stream_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagStreamErrorBody](amazon_kinesis_video_streams/errors/untag_stream_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagStreamErrorBody](amazon_kinesis_video_streams/errors/untag_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[NotAuthorizedException](amazon_kinesis_video_streams/models/not_authorized_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_data_retention(*, body: UpdateDataRetentionRequest | UpdateDataRetentionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateDataRetentionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Increases or decreases the stream's data retention period by the value that you specify. To indicate whether you want to increase or decrease the data retention period, specify the Operation parameter in the request body. In the request, you must specify either the StreamName or the StreamARN. This operation requires permission for the KinesisVideo:UpdateDataRetention action. Changing the data retention period affects the data in the stream as follows: If the data retention period is increased, existing data is retained for the new retention period. For example, if the data retention period is increased from one hour to seven hours, all existing data is retained for seven hours. If the data retention period is decreased, existing data is retained for the new retention period. For example, if the data retention period is decreased from seven hours to one hour, all existing data is retained for one hour, and any data older than one hour is deleted immediately.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_data_retention()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDataRetentionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_data_retention()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDataRetentionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateDataRetentionRequest](amazon_kinesis_video_streams/models/update_data_retention_request.py) \| [UpdateDataRetentionRequestDict](amazon_kinesis_video_streams/models/update_data_retention_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateDataRetentionErrorBody](amazon_kinesis_video_streams/errors/update_data_retention_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDataRetentionErrorBody](amazon_kinesis_video_streams/errors/update_data_retention_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[NotAuthorizedException](amazon_kinesis_video_streams/models/not_authorized_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_image_generation_configuration(*, body: UpdateImageGenerationConfigurationRequest | UpdateImageGenerationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateImageGenerationConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the StreamInfo and ImageProcessingConfiguration fields.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_image_generation_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateImageGenerationConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_image_generation_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateImageGenerationConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateImageGenerationConfigurationRequest](amazon_kinesis_video_streams/models/update_image_generation_configuration_request.py) \| [UpdateImageGenerationConfigurationRequestDict](amazon_kinesis_video_streams/models/update_image_generation_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateImageGenerationConfigurationErrorBody](amazon_kinesis_video_streams/errors/update_image_generation_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateImageGenerationConfigurationErrorBody](amazon_kinesis_video_streams/errors/update_image_generation_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[AccessDeniedException](amazon_kinesis_video_streams/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_media_storage_configuration(*, body: UpdateMediaStorageConfigurationRequest | UpdateMediaStorageConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateMediaStorageConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates a SignalingChannel to a stream to store the media. There are two signaling modes that you can specify : If StorageStatus is enabled, the data will be stored in the StreamARN provided. In order for WebRTC Ingestion to work, the stream must have data retention enabled. If StorageStatus is disabled, no data will be stored, and the StreamARN parameter will not be needed. If StorageStatus is enabled, direct peer-to-peer (master-viewer) connections no longer occur. Peers connect directly to the storage session. You must call the JoinStorageSession API to trigger an SDP offer send and establish a connection between a peer and the storage session.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_media_storage_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMediaStorageConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_media_storage_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMediaStorageConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateMediaStorageConfigurationRequest](amazon_kinesis_video_streams/models/update_media_storage_configuration_request.py) \| [UpdateMediaStorageConfigurationRequestDict](amazon_kinesis_video_streams/models/update_media_storage_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateMediaStorageConfigurationErrorBody](amazon_kinesis_video_streams/errors/update_media_storage_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateMediaStorageConfigurationErrorBody](amazon_kinesis_video_streams/errors/update_media_storage_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[AccessDeniedException](amazon_kinesis_video_streams/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_notification_configuration(*, body: UpdateNotificationConfigurationRequest | UpdateNotificationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateNotificationConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the notification information for a stream.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_notification_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateNotificationConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_notification_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateNotificationConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateNotificationConfigurationRequest](amazon_kinesis_video_streams/models/update_notification_configuration_request.py) \| [UpdateNotificationConfigurationRequestDict](amazon_kinesis_video_streams/models/update_notification_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateNotificationConfigurationErrorBody](amazon_kinesis_video_streams/errors/update_notification_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateNotificationConfigurationErrorBody](amazon_kinesis_video_streams/errors/update_notification_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[AccessDeniedException](amazon_kinesis_video_streams/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_signaling_channel(*, body: UpdateSignalingChannelRequest | UpdateSignalingChannelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateSignalingChannelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the existing signaling channel. This is an asynchronous operation and takes time to complete. If the MessageTtlSeconds value is updated (either increased or reduced), it only applies to new messages sent via this channel after it's been updated. Existing messages are still expired as per the previous MessageTtlSeconds value.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_signaling_channel()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSignalingChannelErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_signaling_channel()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSignalingChannelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateSignalingChannelRequest](amazon_kinesis_video_streams/models/update_signaling_channel_request.py) \| [UpdateSignalingChannelRequestDict](amazon_kinesis_video_streams/models/update_signaling_channel_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateSignalingChannelErrorBody](amazon_kinesis_video_streams/errors/update_signaling_channel_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateSignalingChannelErrorBody](amazon_kinesis_video_streams/errors/update_signaling_channel_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[AccessDeniedException](amazon_kinesis_video_streams/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_stream_storage_configuration(*, body: UpdateStreamStorageConfigurationRequest | UpdateStreamStorageConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateStreamStorageConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the storage configuration for an existing Kinesis video stream. This operation allows you to modify the storage tier settings for a stream, enabling you to optimize storage costs and performance based on your access patterns. UpdateStreamStorageConfiguration is an asynchronous operation. You must have permissions for the KinesisVideo:UpdateStreamStorageConfiguration action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_stream_storage_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateStreamStorageConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_stream_storage_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateStreamStorageConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateStreamStorageConfigurationRequest](amazon_kinesis_video_streams/models/update_stream_storage_configuration_request.py) \| [UpdateStreamStorageConfigurationRequestDict](amazon_kinesis_video_streams/models/update_stream_storage_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateStreamStorageConfigurationErrorBody](amazon_kinesis_video_streams/errors/update_stream_storage_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateStreamStorageConfigurationErrorBody](amazon_kinesis_video_streams/errors/update_stream_storage_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[AccessDeniedException](amazon_kinesis_video_streams/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SignalingChannels

> Source: [SignalingChannels](amazon_kinesis_video_streams/apis/signaling_channels.py)

<details>
<summary><code>def create_signaling_channel(*, body: CreateSignalingChannelRequest | CreateSignalingChannelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateSignalingChannelOutput, CreateSignalingChannelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a signaling channel. CreateSignalingChannel is an asynchronous operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.signaling_channels.with_raw_response.create_signaling_channel()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSignalingChannelOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSignalingChannelErrorBody
```

**Async**

```python
result = await async_client.signaling_channels.with_raw_response.create_signaling_channel()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSignalingChannelOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSignalingChannelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateSignalingChannelRequest](amazon_kinesis_video_streams/models/create_signaling_channel_request.py) \| [CreateSignalingChannelRequestDict](amazon_kinesis_video_streams/models/create_signaling_channel_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;[CreateSignalingChannelOutput](amazon_kinesis_video_streams/models/create_signaling_channel_output.py), [CreateSignalingChannelErrorBody](amazon_kinesis_video_streams/errors/create_signaling_channel_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateSignalingChannelOutput](amazon_kinesis_video_streams/models/create_signaling_channel_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateSignalingChannelErrorBody](amazon_kinesis_video_streams/errors/create_signaling_channel_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[AccountChannelLimitExceededException](amazon_kinesis_video_streams/models/account_channel_limit_exceeded_exception.py)</code> |
| 401 | <code>[AccessDeniedException](amazon_kinesis_video_streams/models/access_denied_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_signaling_channel(*, body: DeleteSignalingChannelRequest | DeleteSignalingChannelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteSignalingChannelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specified signaling channel. DeleteSignalingChannel is an asynchronous operation. If you don't specify the channel's current version, the most recent version is deleted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.signaling_channels.with_raw_response.delete_signaling_channel()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSignalingChannelErrorBody
```

**Async**

```python
result = await async_client.signaling_channels.with_raw_response.delete_signaling_channel()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSignalingChannelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteSignalingChannelRequest](amazon_kinesis_video_streams/models/delete_signaling_channel_request.py) \| [DeleteSignalingChannelRequestDict](amazon_kinesis_video_streams/models/delete_signaling_channel_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteSignalingChannelErrorBody](amazon_kinesis_video_streams/errors/delete_signaling_channel_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteSignalingChannelErrorBody](amazon_kinesis_video_streams/errors/delete_signaling_channel_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[AccessDeniedException](amazon_kinesis_video_streams/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_signaling_channel(*, body: DescribeSignalingChannelRequest | DescribeSignalingChannelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeSignalingChannelOutput, DescribeSignalingChannelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the most current information about the signaling channel. You must specify either the name or the Amazon Resource Name (ARN) of the channel that you want to describe.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.signaling_channels.with_raw_response.describe_signaling_channel()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeSignalingChannelOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSignalingChannelErrorBody
```

**Async**

```python
result = await async_client.signaling_channels.with_raw_response.describe_signaling_channel()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeSignalingChannelOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSignalingChannelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeSignalingChannelRequest](amazon_kinesis_video_streams/models/describe_signaling_channel_request.py) \| [DescribeSignalingChannelRequestDict](amazon_kinesis_video_streams/models/describe_signaling_channel_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;[DescribeSignalingChannelOutput](amazon_kinesis_video_streams/models/describe_signaling_channel_output.py), [DescribeSignalingChannelErrorBody](amazon_kinesis_video_streams/errors/describe_signaling_channel_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeSignalingChannelOutput](amazon_kinesis_video_streams/models/describe_signaling_channel_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeSignalingChannelErrorBody](amazon_kinesis_video_streams/errors/describe_signaling_channel_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[AccessDeniedException](amazon_kinesis_video_streams/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_signaling_channels(*, body: ListSignalingChannelsRequest | ListSignalingChannelsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListSignalingChannelsOutput, ListSignalingChannelsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns an array of ChannelInfo objects. Each object describes a signaling channel. To retrieve only those channels that satisfy a specific condition, you can specify a ChannelNameCondition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.signaling_channels.with_raw_response.list_signaling_channels()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSignalingChannelsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSignalingChannelsErrorBody
```

**Async**

```python
result = await async_client.signaling_channels.with_raw_response.list_signaling_channels()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSignalingChannelsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSignalingChannelsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListSignalingChannelsRequest](amazon_kinesis_video_streams/models/list_signaling_channels_request.py) \| [ListSignalingChannelsRequestDict](amazon_kinesis_video_streams/models/list_signaling_channels_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;[ListSignalingChannelsOutput](amazon_kinesis_video_streams/models/list_signaling_channels_output.py), [ListSignalingChannelsErrorBody](amazon_kinesis_video_streams/errors/list_signaling_channels_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListSignalingChannelsOutput](amazon_kinesis_video_streams/models/list_signaling_channels_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListSignalingChannelsErrorBody](amazon_kinesis_video_streams/errors/list_signaling_channels_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[AccessDeniedException](amazon_kinesis_video_streams/models/access_denied_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Streams

> Source: [Streams](amazon_kinesis_video_streams/apis/streams.py)

<details>
<summary><code>def create_stream(*, body: CreateStreamRequest | CreateStreamRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateStreamOutput, CreateStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new Kinesis video stream. When you create a new stream, Kinesis Video Streams assigns it a version number. When you change the stream's metadata, Kinesis Video Streams updates the version. CreateStream is an asynchronous operation. For information about how the service works, see How it Works. You must have permissions for the KinesisVideo:CreateStream action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streams.with_raw_response.create_stream()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateStreamOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStreamErrorBody
```

**Async**

```python
result = await async_client.streams.with_raw_response.create_stream()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateStreamOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateStreamRequest](amazon_kinesis_video_streams/models/create_stream_request.py) \| [CreateStreamRequestDict](amazon_kinesis_video_streams/models/create_stream_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;[CreateStreamOutput](amazon_kinesis_video_streams/models/create_stream_output.py), [CreateStreamErrorBody](amazon_kinesis_video_streams/errors/create_stream_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateStreamOutput](amazon_kinesis_video_streams/models/create_stream_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateStreamErrorBody](amazon_kinesis_video_streams/errors/create_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[AccountStreamLimitExceededException](amazon_kinesis_video_streams/models/account_stream_limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_stream(*, body: DeleteStreamRequest | DeleteStreamRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a Kinesis video stream and the data contained in the stream. This method marks the stream for deletion, and makes the data in the stream inaccessible immediately. To ensure that you have the latest version of the stream before deleting it, you can specify the stream version. Kinesis Video Streams assigns a version to each stream. When you update a stream, Kinesis Video Streams assigns a new version number. To get the latest stream version, use the DescribeStream API. This operation requires permission for the KinesisVideo:DeleteStream action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streams.with_raw_response.delete_stream()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteStreamErrorBody
```

**Async**

```python
result = await async_client.streams.with_raw_response.delete_stream()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteStreamRequest](amazon_kinesis_video_streams/models/delete_stream_request.py) \| [DeleteStreamRequestDict](amazon_kinesis_video_streams/models/delete_stream_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteStreamErrorBody](amazon_kinesis_video_streams/errors/delete_stream_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteStreamErrorBody](amazon_kinesis_video_streams/errors/delete_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[NotAuthorizedException](amazon_kinesis_video_streams/models/not_authorized_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_stream(*, body: DescribeStreamRequest | DescribeStreamRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeStreamOutput, DescribeStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the most current information about the specified stream. You must specify either the StreamName or the StreamARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streams.with_raw_response.describe_stream()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeStreamOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeStreamErrorBody
```

**Async**

```python
result = await async_client.streams.with_raw_response.describe_stream()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeStreamOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeStreamRequest](amazon_kinesis_video_streams/models/describe_stream_request.py) \| [DescribeStreamRequestDict](amazon_kinesis_video_streams/models/describe_stream_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;[DescribeStreamOutput](amazon_kinesis_video_streams/models/describe_stream_output.py), [DescribeStreamErrorBody](amazon_kinesis_video_streams/errors/describe_stream_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeStreamOutput](amazon_kinesis_video_streams/models/describe_stream_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeStreamErrorBody](amazon_kinesis_video_streams/errors/describe_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[NotAuthorizedException](amazon_kinesis_video_streams/models/not_authorized_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_streams(*, body: ListStreamsRequest | ListStreamsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListStreamsOutput, ListStreamsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns an array of StreamInfo objects. Each object describes a stream. To retrieve only streams that satisfy a specific condition, you can specify a StreamNameCondition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streams.with_raw_response.list_streams()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListStreamsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStreamsErrorBody
```

**Async**

```python
result = await async_client.streams.with_raw_response.list_streams()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListStreamsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStreamsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListStreamsRequest](amazon_kinesis_video_streams/models/list_streams_request.py) \| [ListStreamsRequestDict](amazon_kinesis_video_streams/models/list_streams_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;[ListStreamsOutput](amazon_kinesis_video_streams/models/list_streams_output.py), [ListStreamsErrorBody](amazon_kinesis_video_streams/errors/list_streams_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListStreamsOutput](amazon_kinesis_video_streams/models/list_streams_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListStreamsErrorBody](amazon_kinesis_video_streams/errors/list_streams_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_stream(*, body: UpdateStreamRequest | UpdateStreamRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates stream metadata, such as the device name and media type. You must provide the stream name or the Amazon Resource Name (ARN) of the stream. To make sure that you have the latest version of the stream before updating it, you can specify the stream version. Kinesis Video Streams assigns a version to each stream. When you update a stream, Kinesis Video Streams assigns a new version number. To get the latest stream version, use the DescribeStream API. UpdateStream is an asynchronous operation, and takes time to complete.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streams.with_raw_response.update_stream()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateStreamErrorBody
```

**Async**

```python
result = await async_client.streams.with_raw_response.update_stream()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateStreamRequest](amazon_kinesis_video_streams/models/update_stream_request.py) \| [UpdateStreamRequestDict](amazon_kinesis_video_streams/models/update_stream_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_video_streams/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_video_streams/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateStreamErrorBody](amazon_kinesis_video_streams/errors/update_stream_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateStreamErrorBody](amazon_kinesis_video_streams/errors/update_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientLimitExceededException](amazon_kinesis_video_streams/models/client_limit_exceeded_exception.py)</code> |
| 401 | <code>[NotAuthorizedException](amazon_kinesis_video_streams/models/not_authorized_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_kinesis_video_streams/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_video_streams/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

