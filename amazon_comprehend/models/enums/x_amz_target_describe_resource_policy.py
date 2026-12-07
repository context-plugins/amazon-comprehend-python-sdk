from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeResourcePolicy(str, Enum):
    COMPREHEND_20171127_DESCRIBE_RESOURCE_POLICY = "Comprehend_20171127.DescribeResourcePolicy"

    __str__ = str.__str__


XAmzTargetDescribeResourcePolicyOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeResourcePolicy | str, open_enum_validator(XAmzTargetDescribeResourcePolicy)
]
