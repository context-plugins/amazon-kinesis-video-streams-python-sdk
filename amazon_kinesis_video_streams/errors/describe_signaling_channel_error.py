from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.client_limit_exceeded_exception import ClientLimitExceededException
from ..models.resource_not_found_exception import ResourceNotFoundException

DescribeSignalingChannelErrorBody: TypeAlias = (
    ClientLimitExceededException | AccessDeniedException | ResourceNotFoundException | RawError
)


@dataclass(frozen=True, slots=True)
class _DescribeSignalingChannelError:
    def map(self, status_code: int, content: bytes) -> DescribeSignalingChannelErrorBody:
        match status_code:
            case 400:
                return decode_json[ClientLimitExceededException](content)
            case 401:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case _:
                return RawError(status_code, content)


describe_signaling_channel_error_mapper: Final[
    ErrorMapper[DescribeSignalingChannelErrorBody]
] = _DescribeSignalingChannelError()
