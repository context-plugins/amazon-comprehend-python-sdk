from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchDetectTargetedSentiment(str, Enum):
    COMPREHEND_20171127_BATCH_DETECT_TARGETED_SENTIMENT = "Comprehend_20171127.BatchDetectTargetedSentiment"

    __str__ = str.__str__


XAmzTargetBatchDetectTargetedSentimentOrStr: TypeAlias = Annotated[
    XAmzTargetBatchDetectTargetedSentiment | str, open_enum_validator(XAmzTargetBatchDetectTargetedSentiment)
]
