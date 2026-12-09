from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.client_limit_exceeded_exception import ClientLimitExceededException
from ..models.not_authorized_exception import NotAuthorizedException

ListEdgeAgentConfigurationsErrorBody: TypeAlias = ClientLimitExceededException | NotAuthorizedException | RawError


@dataclass(frozen=True, slots=True)
class _ListEdgeAgentConfigurationsError:
    def map(self, status_code: int, content: bytes) -> ListEdgeAgentConfigurationsErrorBody:
        match status_code:
            case 400:
                return decode_json[ClientLimitExceededException](content)
            case 401:
                return decode_json[NotAuthorizedException](content)
            case _:
                return RawError(status_code, content)


list_edge_agent_configurations_error_mapper: Final[
    ErrorMapper[ListEdgeAgentConfigurationsErrorBody]
] = _ListEdgeAgentConfigurationsError()
