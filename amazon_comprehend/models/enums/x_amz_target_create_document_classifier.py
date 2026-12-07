from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateDocumentClassifier(str, Enum):
    COMPREHEND_20171127_CREATE_DOCUMENT_CLASSIFIER = "Comprehend_20171127.CreateDocumentClassifier"

    __str__ = str.__str__


XAmzTargetCreateDocumentClassifierOrStr: TypeAlias = Annotated[
    XAmzTargetCreateDocumentClassifier | str, open_enum_validator(XAmzTargetCreateDocumentClassifier)
]
