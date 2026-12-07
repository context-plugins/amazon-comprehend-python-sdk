from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartDocumentClassificationJob(str, Enum):
    COMPREHEND_20171127_START_DOCUMENT_CLASSIFICATION_JOB = "Comprehend_20171127.StartDocumentClassificationJob"

    __str__ = str.__str__


XAmzTargetStartDocumentClassificationJobOrStr: TypeAlias = Annotated[
    XAmzTargetStartDocumentClassificationJob | str, open_enum_validator(XAmzTargetStartDocumentClassificationJob)
]
