from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartDominantLanguageDetectionJob(str, Enum):
    COMPREHEND_20171127_START_DOMINANT_LANGUAGE_DETECTION_JOB = "Comprehend_20171127.StartDominantLanguageDetectionJob"

    __str__ = str.__str__


XAmzTargetStartDominantLanguageDetectionJobOrStr: TypeAlias = Annotated[
    XAmzTargetStartDominantLanguageDetectionJob | str, open_enum_validator(XAmzTargetStartDominantLanguageDetectionJob)
]
