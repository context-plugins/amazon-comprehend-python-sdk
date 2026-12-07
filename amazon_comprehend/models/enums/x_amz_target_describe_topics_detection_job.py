from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeTopicsDetectionJob(str, Enum):
    COMPREHEND_20171127_DESCRIBE_TOPICS_DETECTION_JOB = "Comprehend_20171127.DescribeTopicsDetectionJob"

    __str__ = str.__str__


XAmzTargetDescribeTopicsDetectionJobOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeTopicsDetectionJob | str, open_enum_validator(XAmzTargetDescribeTopicsDetectionJob)
]
