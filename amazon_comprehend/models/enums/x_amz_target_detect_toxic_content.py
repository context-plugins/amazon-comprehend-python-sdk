from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDetectToxicContent(str, Enum):
    COMPREHEND_20171127_DETECT_TOXIC_CONTENT = "Comprehend_20171127.DetectToxicContent"

    __str__ = str.__str__


XAmzTargetDetectToxicContentOrStr: TypeAlias = Annotated[
    XAmzTargetDetectToxicContent | str, open_enum_validator(XAmzTargetDetectToxicContent)
]
