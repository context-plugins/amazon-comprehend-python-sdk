from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListEntityRecognizers(str, Enum):
    COMPREHEND_20171127_LIST_ENTITY_RECOGNIZERS = "Comprehend_20171127.ListEntityRecognizers"

    __str__ = str.__str__


XAmzTargetListEntityRecognizersOrStr: TypeAlias = Annotated[
    XAmzTargetListEntityRecognizers | str, open_enum_validator(XAmzTargetListEntityRecognizers)
]
