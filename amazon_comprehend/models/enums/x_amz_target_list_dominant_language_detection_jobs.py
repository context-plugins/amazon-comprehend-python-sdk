from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDominantLanguageDetectionJobs(str, Enum):
    COMPREHEND_20171127_LIST_DOMINANT_LANGUAGE_DETECTION_JOBS = "Comprehend_20171127.ListDominantLanguageDetectionJobs"

    __str__ = str.__str__


XAmzTargetListDominantLanguageDetectionJobsOrStr: TypeAlias = Annotated[
    XAmzTargetListDominantLanguageDetectionJobs | str, open_enum_validator(XAmzTargetListDominantLanguageDetectionJobs)
]
