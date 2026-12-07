from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListFlywheelIterationHistory(str, Enum):
    COMPREHEND_20171127_LIST_FLYWHEEL_ITERATION_HISTORY = "Comprehend_20171127.ListFlywheelIterationHistory"

    __str__ = str.__str__


XAmzTargetListFlywheelIterationHistoryOrStr: TypeAlias = Annotated[
    XAmzTargetListFlywheelIterationHistory | str, open_enum_validator(XAmzTargetListFlywheelIterationHistory)
]
