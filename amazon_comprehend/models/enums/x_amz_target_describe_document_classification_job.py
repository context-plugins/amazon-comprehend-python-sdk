from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeDocumentClassificationJob(str, Enum):
    COMPREHEND_20171127_DESCRIBE_DOCUMENT_CLASSIFICATION_JOB = "Comprehend_20171127.DescribeDocumentClassificationJob"

    __str__ = str.__str__


XAmzTargetDescribeDocumentClassificationJobOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeDocumentClassificationJob | str, open_enum_validator(XAmzTargetDescribeDocumentClassificationJob)
]
