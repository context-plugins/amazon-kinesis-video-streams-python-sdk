from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.account_stream_limit_exceeded_exception import AccountStreamLimitExceededException

CreateStreamErrorBody: TypeAlias = AccountStreamLimitExceededException | RawError


@dataclass(frozen=True, slots=True)
class _CreateStreamError:
    def map(self, status_code: int, content: bytes) -> CreateStreamErrorBody:
        match status_code:
            case 400:
                return decode_json[AccountStreamLimitExceededException](content)
            case _:
                return RawError(status_code, content)


create_stream_error_mapper: Final[ErrorMapper[CreateStreamErrorBody]] = _CreateStreamError()
