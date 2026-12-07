from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateEndpoint(str, Enum):
    COMPREHEND_20171127_CREATE_ENDPOINT = "Comprehend_20171127.CreateEndpoint"

    __str__ = str.__str__


XAmzTargetCreateEndpointOrStr: TypeAlias = Annotated[
    XAmzTargetCreateEndpoint | str, open_enum_validator(XAmzTargetCreateEndpoint)
]
