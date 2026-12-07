from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeEventsDetectionJob(str, Enum):
    COMPREHEND_20171127_DESCRIBE_EVENTS_DETECTION_JOB = "Comprehend_20171127.DescribeEventsDetectionJob"

    __str__ = str.__str__


XAmzTargetDescribeEventsDetectionJobOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeEventsDetectionJob | str, open_enum_validator(XAmzTargetDescribeEventsDetectionJob)
]
