from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateFlywheel(str, Enum):
    COMPREHEND_20171127_CREATE_FLYWHEEL = "Comprehend_20171127.CreateFlywheel"

    __str__ = str.__str__


XAmzTargetCreateFlywheelOrStr: TypeAlias = Annotated[
    XAmzTargetCreateFlywheel | str, open_enum_validator(XAmzTargetCreateFlywheel)
]
