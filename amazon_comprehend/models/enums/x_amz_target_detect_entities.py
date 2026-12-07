from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDetectEntities(str, Enum):
    COMPREHEND_20171127_DETECT_ENTITIES = "Comprehend_20171127.DetectEntities"

    __str__ = str.__str__


XAmzTargetDetectEntitiesOrStr: TypeAlias = Annotated[
    XAmzTargetDetectEntities | str, open_enum_validator(XAmzTargetDetectEntities)
]
