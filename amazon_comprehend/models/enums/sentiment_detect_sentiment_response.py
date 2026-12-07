from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SentimentDetectSentimentResponse(str, Enum):
    """The inferred sentiment that Amazon Comprehend has the highest level of confidence in."""

    POSITIVE = "POSITIVE"
    NEGATIVE = "NEGATIVE"
    NEUTRAL = "NEUTRAL"
    MIXED = "MIXED"

    __str__ = str.__str__


SentimentDetectSentimentResponseOrStr: TypeAlias = Annotated[
    SentimentDetectSentimentResponse | str, open_enum_validator(SentimentDetectSentimentResponse)
]
