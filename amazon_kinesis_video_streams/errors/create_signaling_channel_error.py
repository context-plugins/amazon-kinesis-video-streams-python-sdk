from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.account_channel_limit_exceeded_exception import AccountChannelLimitExceededException

CreateSignalingChannelErrorBody: TypeAlias = AccountChannelLimitExceededException | AccessDeniedException | RawError


@dataclass(frozen=True, slots=True)
class _CreateSignalingChannelError:
    def map(self, status_code: int, content: bytes) -> CreateSignalingChannelErrorBody:
        match status_code:
            case 400:
                return decode_json[AccountChannelLimitExceededException](content)
            case 401:
                return decode_json[AccessDeniedException](content)
            case _:
                return RawError(status_code, content)


create_signaling_channel_error_mapper: Final[
    ErrorMapper[CreateSignalingChannelErrorBody]
] = _CreateSignalingChannelError()
