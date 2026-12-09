from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.client_limit_exceeded_exception import ClientLimitExceededException

ListStreamsErrorBody: TypeAlias = ClientLimitExceededException | RawError


@dataclass(frozen=True, slots=True)
class _ListStreamsError:
    def map(self, status_code: int, content: bytes) -> ListStreamsErrorBody:
        match status_code:
            case 400:
                return decode_json[ClientLimitExceededException](content)
            case _:
                return RawError(status_code, content)


list_streams_error_mapper: Final[ErrorMapper[ListStreamsErrorBody]] = _ListStreamsError()
