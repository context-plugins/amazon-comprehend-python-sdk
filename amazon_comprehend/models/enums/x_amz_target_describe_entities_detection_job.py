from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeEntitiesDetectionJob(str, Enum):
    COMPREHEND_20171127_DESCRIBE_ENTITIES_DETECTION_JOB = "Comprehend_20171127.DescribeEntitiesDetectionJob"

    __str__ = str.__str__


XAmzTargetDescribeEntitiesDetectionJobOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeEntitiesDetectionJob | str, open_enum_validator(XAmzTargetDescribeEntitiesDetectionJob)
]
