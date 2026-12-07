from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartSentimentDetectionJob(str, Enum):
    COMPREHEND_20171127_START_SENTIMENT_DETECTION_JOB = "Comprehend_20171127.StartSentimentDetectionJob"

    __str__ = str.__str__


XAmzTargetStartSentimentDetectionJobOrStr: TypeAlias = Annotated[
    XAmzTargetStartSentimentDetectionJob | str, open_enum_validator(XAmzTargetStartSentimentDetectionJob)
]
