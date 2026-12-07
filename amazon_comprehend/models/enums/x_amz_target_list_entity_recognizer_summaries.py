from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListEntityRecognizerSummaries(str, Enum):
    COMPREHEND_20171127_LIST_ENTITY_RECOGNIZER_SUMMARIES = "Comprehend_20171127.ListEntityRecognizerSummaries"

    __str__ = str.__str__


XAmzTargetListEntityRecognizerSummariesOrStr: TypeAlias = Annotated[
    XAmzTargetListEntityRecognizerSummaries | str, open_enum_validator(XAmzTargetListEntityRecognizerSummaries)
]
