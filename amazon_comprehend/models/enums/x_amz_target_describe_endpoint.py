from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeEndpoint(str, Enum):
    COMPREHEND_20171127_DESCRIBE_ENDPOINT = "Comprehend_20171127.DescribeEndpoint"

    __str__ = str.__str__


XAmzTargetDescribeEndpointOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeEndpoint | str, open_enum_validator(XAmzTargetDescribeEndpoint)
]
