from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListSentimentDetectionJobs(str, Enum):
    COMPREHEND_20171127_LIST_SENTIMENT_DETECTION_JOBS = "Comprehend_20171127.ListSentimentDetectionJobs"

    __str__ = str.__str__


XAmzTargetListSentimentDetectionJobsOrStr: TypeAlias = Annotated[
    XAmzTargetListSentimentDetectionJobs | str, open_enum_validator(XAmzTargetListSentimentDetectionJobs)
]
