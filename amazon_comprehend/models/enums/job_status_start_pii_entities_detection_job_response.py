from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobStatusStartPiiEntitiesDetectionJobResponse(str, Enum):
    """The status of the job."""

    SUBMITTED = "SUBMITTED"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    STOP_REQUESTED = "STOP_REQUESTED"
    STOPPED = "STOPPED"

    __str__ = str.__str__


JobStatusStartPiiEntitiesDetectionJobResponseOrStr: TypeAlias = Annotated[
    JobStatusStartPiiEntitiesDetectionJobResponse | str,
    open_enum_validator(JobStatusStartPiiEntitiesDetectionJobResponse),
]
