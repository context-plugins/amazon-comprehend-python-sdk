from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDocumentClassifier(str, Enum):
    COMPREHEND_20171127_DELETE_DOCUMENT_CLASSIFIER = "Comprehend_20171127.DeleteDocumentClassifier"

    __str__ = str.__str__


XAmzTargetDeleteDocumentClassifierOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDocumentClassifier | str, open_enum_validator(XAmzTargetDeleteDocumentClassifier)
]
