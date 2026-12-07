from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeKeyPhrasesDetectionJob(str, Enum):
    COMPREHEND_20171127_DESCRIBE_KEY_PHRASES_DETECTION_JOB = "Comprehend_20171127.DescribeKeyPhrasesDetectionJob"

    __str__ = str.__str__


XAmzTargetDescribeKeyPhrasesDetectionJobOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeKeyPhrasesDetectionJob | str, open_enum_validator(XAmzTargetDescribeKeyPhrasesDetectionJob)
]
