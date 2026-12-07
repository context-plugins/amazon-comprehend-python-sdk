from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobStatusStopPiiEntitiesDetectionJobResponse(str, Enum):
    """The status of the PII entities detection job."""

    SUBMITTED = "SUBMITTED"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    STOP_REQUESTED = "STOP_REQUESTED"
    STOPPED = "STOPPED"

    __str__ = str.__str__


JobStatusStopPiiEntitiesDetectionJobResponseOrStr: TypeAlias = Annotated[
    JobStatusStopPiiEntitiesDetectionJobResponse | str,
    open_enum_validator(JobStatusStopPiiEntitiesDetectionJobResponse),
]
