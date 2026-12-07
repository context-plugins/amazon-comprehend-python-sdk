from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeDocumentClassifier(str, Enum):
    COMPREHEND_20171127_DESCRIBE_DOCUMENT_CLASSIFIER = "Comprehend_20171127.DescribeDocumentClassifier"

    __str__ = str.__str__


XAmzTargetDescribeDocumentClassifierOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeDocumentClassifier | str, open_enum_validator(XAmzTargetDescribeDocumentClassifier)
]
