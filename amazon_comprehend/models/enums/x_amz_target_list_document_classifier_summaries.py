from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDocumentClassifierSummaries(str, Enum):
    COMPREHEND_20171127_LIST_DOCUMENT_CLASSIFIER_SUMMARIES = "Comprehend_20171127.ListDocumentClassifierSummaries"

    __str__ = str.__str__


XAmzTargetListDocumentClassifierSummariesOrStr: TypeAlias = Annotated[
    XAmzTargetListDocumentClassifierSummaries | str, open_enum_validator(XAmzTargetListDocumentClassifierSummaries)
]
