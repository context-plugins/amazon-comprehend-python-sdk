from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopDominantLanguageDetectionJob(str, Enum):
    COMPREHEND_20171127_STOP_DOMINANT_LANGUAGE_DETECTION_JOB = "Comprehend_20171127.StopDominantLanguageDetectionJob"

    __str__ = str.__str__


XAmzTargetStopDominantLanguageDetectionJobOrStr: TypeAlias = Annotated[
    XAmzTargetStopDominantLanguageDetectionJob | str, open_enum_validator(XAmzTargetStopDominantLanguageDetectionJob)
]
