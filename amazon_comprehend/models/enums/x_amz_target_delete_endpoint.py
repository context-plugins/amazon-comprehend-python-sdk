from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteEndpoint(str, Enum):
    COMPREHEND_20171127_DELETE_ENDPOINT = "Comprehend_20171127.DeleteEndpoint"

    __str__ = str.__str__


XAmzTargetDeleteEndpointOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteEndpoint | str, open_enum_validator(XAmzTargetDeleteEndpoint)
]
