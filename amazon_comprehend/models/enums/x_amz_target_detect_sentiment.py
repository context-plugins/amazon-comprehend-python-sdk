from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDetectSentiment(str, Enum):
    COMPREHEND_20171127_DETECT_SENTIMENT = "Comprehend_20171127.DetectSentiment"

    __str__ = str.__str__


XAmzTargetDetectSentimentOrStr: TypeAlias = Annotated[
    XAmzTargetDetectSentiment | str, open_enum_validator(XAmzTargetDetectSentiment)
]
