from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetContainsPiiEntities(str, Enum):
    COMPREHEND_20171127_CONTAINS_PII_ENTITIES = "Comprehend_20171127.ContainsPiiEntities"

    __str__ = str.__str__


XAmzTargetContainsPiiEntitiesOrStr: TypeAlias = Annotated[
    XAmzTargetContainsPiiEntities | str, open_enum_validator(XAmzTargetContainsPiiEntities)
]
