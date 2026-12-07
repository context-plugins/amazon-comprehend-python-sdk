from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchDetectSentiment(str, Enum):
    COMPREHEND_20171127_BATCH_DETECT_SENTIMENT = "Comprehend_20171127.BatchDetectSentiment"

    __str__ = str.__str__


XAmzTargetBatchDetectSentimentOrStr: TypeAlias = Annotated[
    XAmzTargetBatchDetectSentiment | str, open_enum_validator(XAmzTargetBatchDetectSentiment)
]
