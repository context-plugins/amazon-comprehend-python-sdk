from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusFlywheelIterationProperties(str, Enum):
    """The status of the flywheel iteration."""

    TRAINING = "TRAINING"
    EVALUATING = "EVALUATING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    STOP_REQUESTED = "STOP_REQUESTED"
    STOPPED = "STOPPED"

    __str__ = str.__str__


StatusFlywheelIterationPropertiesOrStr: TypeAlias = Annotated[
    StatusFlywheelIterationProperties | str, open_enum_validator(StatusFlywheelIterationProperties)
]
