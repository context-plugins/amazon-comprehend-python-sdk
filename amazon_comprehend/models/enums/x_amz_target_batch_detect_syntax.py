from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchDetectSyntax(str, Enum):
    COMPREHEND_20171127_BATCH_DETECT_SYNTAX = "Comprehend_20171127.BatchDetectSyntax"

    __str__ = str.__str__


XAmzTargetBatchDetectSyntaxOrStr: TypeAlias = Annotated[
    XAmzTargetBatchDetectSyntax | str, open_enum_validator(XAmzTargetBatchDetectSyntax)
]
