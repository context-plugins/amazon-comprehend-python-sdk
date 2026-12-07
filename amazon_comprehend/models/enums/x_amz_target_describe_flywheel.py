from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeFlywheel(str, Enum):
    COMPREHEND_20171127_DESCRIBE_FLYWHEEL = "Comprehend_20171127.DescribeFlywheel"

    __str__ = str.__str__


XAmzTargetDescribeFlywheelOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeFlywheel | str, open_enum_validator(XAmzTargetDescribeFlywheel)
]
