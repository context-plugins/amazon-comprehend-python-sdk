from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartTargetedSentimentDetectionJob(str, Enum):
    COMPREHEND_20171127_START_TARGETED_SENTIMENT_DETECTION_JOB = "Comprehend_20171127.StartTargetedSentimentDetectionJob"

    __str__ = str.__str__


XAmzTargetStartTargetedSentimentDetectionJobOrStr: TypeAlias = Annotated[
    XAmzTargetStartTargetedSentimentDetectionJob | str,
    open_enum_validator(XAmzTargetStartTargetedSentimentDetectionJob),
]
