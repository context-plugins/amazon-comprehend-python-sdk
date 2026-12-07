from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDocumentClassifiers(str, Enum):
    COMPREHEND_20171127_LIST_DOCUMENT_CLASSIFIERS = "Comprehend_20171127.ListDocumentClassifiers"

    __str__ = str.__str__


XAmzTargetListDocumentClassifiersOrStr: TypeAlias = Annotated[
    XAmzTargetListDocumentClassifiers | str, open_enum_validator(XAmzTargetListDocumentClassifiers)
]
