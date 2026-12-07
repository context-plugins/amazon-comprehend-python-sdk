from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartFlywheelIteration(str, Enum):
    COMPREHEND_20171127_START_FLYWHEEL_ITERATION = "Comprehend_20171127.StartFlywheelIteration"

    __str__ = str.__str__


XAmzTargetStartFlywheelIterationOrStr: TypeAlias = Annotated[
    XAmzTargetStartFlywheelIteration | str, open_enum_validator(XAmzTargetStartFlywheelIteration)
]
