from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDetectTargetedSentiment(str, Enum):
    COMPREHEND_20171127_DETECT_TARGETED_SENTIMENT = "Comprehend_20171127.DetectTargetedSentiment"

    __str__ = str.__str__


XAmzTargetDetectTargetedSentimentOrStr: TypeAlias = Annotated[
    XAmzTargetDetectTargetedSentiment | str, open_enum_validator(XAmzTargetDetectTargetedSentiment)
]
