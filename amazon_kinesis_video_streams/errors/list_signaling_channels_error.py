from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.client_limit_exceeded_exception import ClientLimitExceededException

ListSignalingChannelsErrorBody: TypeAlias = ClientLimitExceededException | AccessDeniedException | RawError


@dataclass(frozen=True, slots=True)
class _ListSignalingChannelsError:
    def map(self, status_code: int, content: bytes) -> ListSignalingChannelsErrorBody:
        match status_code:
            case 400:
                return decode_json[ClientLimitExceededException](content)
            case 401:
                return decode_json[AccessDeniedException](content)
            case _:
                return RawError(status_code, content)


list_signaling_channels_error_mapper: Final[ErrorMapper[ListSignalingChannelsErrorBody]] = _ListSignalingChannelsError()
