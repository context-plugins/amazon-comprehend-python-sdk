from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchDetectEntities(str, Enum):
    COMPREHEND_20171127_BATCH_DETECT_ENTITIES = "Comprehend_20171127.BatchDetectEntities"

    __str__ = str.__str__


XAmzTargetBatchDetectEntitiesOrStr: TypeAlias = Annotated[
    XAmzTargetBatchDetectEntities | str, open_enum_validator(XAmzTargetBatchDetectEntities)
]
