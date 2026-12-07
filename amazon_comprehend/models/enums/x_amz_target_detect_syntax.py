from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDetectSyntax(str, Enum):
    COMPREHEND_20171127_DETECT_SYNTAX = "Comprehend_20171127.DetectSyntax"

    __str__ = str.__str__


XAmzTargetDetectSyntaxOrStr: TypeAlias = Annotated[
    XAmzTargetDetectSyntax | str, open_enum_validator(XAmzTargetDetectSyntax)
]
