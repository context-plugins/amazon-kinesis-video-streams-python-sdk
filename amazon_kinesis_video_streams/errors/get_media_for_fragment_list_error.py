from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.client_limit_exceeded_exception import ClientLimitExceededException
from ..models.not_authorized_exception import NotAuthorizedException
from ..models.resource_not_found_exception import ResourceNotFoundException

GetMediaForFragmentListErrorBody: TypeAlias = (
    ClientLimitExceededException | NotAuthorizedException | ResourceNotFoundException | RawError
)


@dataclass(frozen=True, slots=True)
class _GetMediaForFragmentListError:
    def map(self, status_code: int, content: bytes) -> GetMediaForFragmentListErrorBody:
        match status_code:
            case 400:
                return decode_json[ClientLimitExceededException](content)
            case 401:
                return decode_json[NotAuthorizedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case _:
                return RawError(status_code, content)


get_media_for_fragment_list_error_mapper: Final[
    ErrorMapper[GetMediaForFragmentListErrorBody]
] = _GetMediaForFragmentListError()
