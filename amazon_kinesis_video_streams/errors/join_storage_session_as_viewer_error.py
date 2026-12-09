from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.kinesisvideo_access_denied_exception import KinesisvideoAccessDeniedException
from ..models.kinesisvideo_client_limit_exceeded_exception import KinesisvideoClientLimitExceededException
from ..models.kinesisvideo_resource_not_found_exception import KinesisvideoResourceNotFoundException

JoinStorageSessionAsViewerErrorBody: TypeAlias = (
    KinesisvideoClientLimitExceededException
    | KinesisvideoAccessDeniedException
    | KinesisvideoResourceNotFoundException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _JoinStorageSessionAsViewerError:
    def map(self, status_code: int, content: bytes) -> JoinStorageSessionAsViewerErrorBody:
        match status_code:
            case 400:
                return decode_json[KinesisvideoClientLimitExceededException](content)
            case 403:
                return decode_json[KinesisvideoAccessDeniedException](content)
            case 404:
                return decode_json[KinesisvideoResourceNotFoundException](content)
            case _:
                return RawError(status_code, content)


join_storage_session_as_viewer_error_mapper: Final[
    ErrorMapper[JoinStorageSessionAsViewerErrorBody]
] = _JoinStorageSessionAsViewerError()
