from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeFlywheelIteration(str, Enum):
    COMPREHEND_20171127_DESCRIBE_FLYWHEEL_ITERATION = "Comprehend_20171127.DescribeFlywheelIteration"

    __str__ = str.__str__


XAmzTargetDescribeFlywheelIterationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeFlywheelIteration | str, open_enum_validator(XAmzTargetDescribeFlywheelIteration)
]
