from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeTargetedSentimentDetectionJob(str, Enum):
    COMPREHEND_20171127_DESCRIBE_TARGETED_SENTIMENT_DETECTION_JOB = "Comprehend_20171127.DescribeTargetedSentimentDetectionJob"

    __str__ = str.__str__


XAmzTargetDescribeTargetedSentimentDetectionJobOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeTargetedSentimentDetectionJob | str,
    open_enum_validator(XAmzTargetDescribeTargetedSentimentDetectionJob),
]
