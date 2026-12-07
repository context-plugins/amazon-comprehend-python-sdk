from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobStatusEventsDetectionJobProperties(str, Enum):
    """The current status of the events detection job."""

    SUBMITTED = "SUBMITTED"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    STOP_REQUESTED = "STOP_REQUESTED"
    STOPPED = "STOPPED"

    __str__ = str.__str__


JobStatusEventsDetectionJobPropertiesOrStr: TypeAlias = Annotated[
    JobStatusEventsDetectionJobProperties | str, open_enum_validator(JobStatusEventsDetectionJobProperties)
]
