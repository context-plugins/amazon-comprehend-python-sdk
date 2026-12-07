from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopKeyPhrasesDetectionJob(str, Enum):
    COMPREHEND_20171127_STOP_KEY_PHRASES_DETECTION_JOB = "Comprehend_20171127.StopKeyPhrasesDetectionJob"

    __str__ = str.__str__


XAmzTargetStopKeyPhrasesDetectionJobOrStr: TypeAlias = Annotated[
    XAmzTargetStopKeyPhrasesDetectionJob | str, open_enum_validator(XAmzTargetStopKeyPhrasesDetectionJob)
]
