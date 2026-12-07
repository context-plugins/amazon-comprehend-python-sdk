from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartEntitiesDetectionJob(str, Enum):
    COMPREHEND_20171127_START_ENTITIES_DETECTION_JOB = "Comprehend_20171127.StartEntitiesDetectionJob"

    __str__ = str.__str__


XAmzTargetStartEntitiesDetectionJobOrStr: TypeAlias = Annotated[
    XAmzTargetStartEntitiesDetectionJob | str, open_enum_validator(XAmzTargetStartEntitiesDetectionJob)
]
