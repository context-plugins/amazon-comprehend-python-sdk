from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTopicsDetectionJobs(str, Enum):
    COMPREHEND_20171127_LIST_TOPICS_DETECTION_JOBS = "Comprehend_20171127.ListTopicsDetectionJobs"

    __str__ = str.__str__


XAmzTargetListTopicsDetectionJobsOrStr: TypeAlias = Annotated[
    XAmzTargetListTopicsDetectionJobs | str, open_enum_validator(XAmzTargetListTopicsDetectionJobs)
]
