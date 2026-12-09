from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.client_limit_exceeded_exception import ClientLimitExceededException
from ..models.resource_not_found_exception import ResourceNotFoundException

DescribeNotificationConfigurationErrorBody: TypeAlias = (
    ClientLimitExceededException | AccessDeniedException | ResourceNotFoundException | RawError
)


@dataclass(frozen=True, slots=True)
class _DescribeNotificationConfigurationError:
    def map(self, status_code: int, content: bytes) -> DescribeNotificationConfigurationErrorBody:
        match status_code:
            case 400:
                return decode_json[ClientLimitExceededException](content)
            case 401:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case _:
                return RawError(status_code, content)


describe_notification_configuration_error_mapper: Final[
    ErrorMapper[DescribeNotificationConfigurationErrorBody]
] = _DescribeNotificationConfigurationError()
