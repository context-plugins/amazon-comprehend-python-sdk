from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEndpointProperties(str, Enum):
    """Specifies the status of the endpoint. Because the endpoint updates and creation are asynchronous, so customers
    will need to wait for the endpoint to be Ready status before making inference requests."""

    CREATING = "CREATING"
    DELETING = "DELETING"
    FAILED = "FAILED"
    IN_SERVICE = "IN_SERVICE"
    UPDATING = "UPDATING"

    __str__ = str.__str__


StatusEndpointPropertiesOrStr: TypeAlias = Annotated[
    StatusEndpointProperties | str, open_enum_validator(StatusEndpointProperties)
]
