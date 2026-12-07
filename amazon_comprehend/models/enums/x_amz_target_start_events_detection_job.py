from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartEventsDetectionJob(str, Enum):
    COMPREHEND_20171127_START_EVENTS_DETECTION_JOB = "Comprehend_20171127.StartEventsDetectionJob"

    __str__ = str.__str__


XAmzTargetStartEventsDetectionJobOrStr: TypeAlias = Annotated[
    XAmzTargetStartEventsDetectionJob | str, open_enum_validator(XAmzTargetStartEventsDetectionJob)
]
