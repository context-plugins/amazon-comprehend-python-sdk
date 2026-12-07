from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartTopicsDetectionJob(str, Enum):
    COMPREHEND_20171127_START_TOPICS_DETECTION_JOB = "Comprehend_20171127.StartTopicsDetectionJob"

    __str__ = str.__str__


XAmzTargetStartTopicsDetectionJobOrStr: TypeAlias = Annotated[
    XAmzTargetStartTopicsDetectionJob | str, open_enum_validator(XAmzTargetStartTopicsDetectionJob)
]
