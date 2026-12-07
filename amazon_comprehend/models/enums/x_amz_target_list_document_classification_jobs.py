from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDocumentClassificationJobs(str, Enum):
    COMPREHEND_20171127_LIST_DOCUMENT_CLASSIFICATION_JOBS = "Comprehend_20171127.ListDocumentClassificationJobs"

    __str__ = str.__str__


XAmzTargetListDocumentClassificationJobsOrStr: TypeAlias = Annotated[
    XAmzTargetListDocumentClassificationJobs | str, open_enum_validator(XAmzTargetListDocumentClassificationJobs)
]
