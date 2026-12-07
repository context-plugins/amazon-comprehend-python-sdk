from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobStatusTopicsDetectionJobProperties(str, Enum):
    """The current status of the topic detection job. If the status is Failed, the reason for the failure is shown in
    the Message field."""

    SUBMITTED = "SUBMITTED"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    STOP_REQUESTED = "STOP_REQUESTED"
    STOPPED = "STOPPED"

    __str__ = str.__str__


JobStatusTopicsDetectionJobPropertiesOrStr: TypeAlias = Annotated[
    JobStatusTopicsDetectionJobProperties | str, open_enum_validator(JobStatusTopicsDetectionJobProperties)
]
