from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .mapped_resource_configuration_list_item import (
    MappedResourceConfigurationListItem,
    MappedResourceConfigurationListItemDict,
)


class DescribeMappedResourceConfigurationOutput(SdkBaseModel):
    mapped_resource_configuration_list: Optional[list[MappedResourceConfigurationListItem]] = Field(
        default=UNSET, alias="MappedResourceConfigurationList"
    )
    """A structure that encapsulates, or contains, the media storage configuration properties."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token that was used in the NextTokenrequest to fetch the next set of results."""


class DescribeMappedResourceConfigurationOutputDict(TypedDict):
    mapped_resource_configuration_list: NotRequired[list[MappedResourceConfigurationListItemDict]]
    next_token: NotRequired[str]
