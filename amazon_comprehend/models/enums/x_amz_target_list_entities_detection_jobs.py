from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListEntitiesDetectionJobs(str, Enum):
    COMPREHEND_20171127_LIST_ENTITIES_DETECTION_JOBS = "Comprehend_20171127.ListEntitiesDetectionJobs"

    __str__ = str.__str__


XAmzTargetListEntitiesDetectionJobsOrStr: TypeAlias = Annotated[
    XAmzTargetListEntitiesDetectionJobs | str, open_enum_validator(XAmzTargetListEntitiesDetectionJobs)
]
