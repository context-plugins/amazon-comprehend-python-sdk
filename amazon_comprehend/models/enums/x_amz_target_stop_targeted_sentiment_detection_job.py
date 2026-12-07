from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopTargetedSentimentDetectionJob(str, Enum):
    COMPREHEND_20171127_STOP_TARGETED_SENTIMENT_DETECTION_JOB = "Comprehend_20171127.StopTargetedSentimentDetectionJob"

    __str__ = str.__str__


XAmzTargetStopTargetedSentimentDetectionJobOrStr: TypeAlias = Annotated[
    XAmzTargetStopTargetedSentimentDetectionJob | str, open_enum_validator(XAmzTargetStopTargetedSentimentDetectionJob)
]
