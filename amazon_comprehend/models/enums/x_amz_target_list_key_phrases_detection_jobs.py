from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListKeyPhrasesDetectionJobs(str, Enum):
    COMPREHEND_20171127_LIST_KEY_PHRASES_DETECTION_JOBS = "Comprehend_20171127.ListKeyPhrasesDetectionJobs"

    __str__ = str.__str__


XAmzTargetListKeyPhrasesDetectionJobsOrStr: TypeAlias = Annotated[
    XAmzTargetListKeyPhrasesDetectionJobs | str, open_enum_validator(XAmzTargetListKeyPhrasesDetectionJobs)
]
