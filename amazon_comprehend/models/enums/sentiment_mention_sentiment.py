from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SentimentMentionSentiment(str, Enum):
    """The sentiment of the mention."""

    POSITIVE = "POSITIVE"
    NEGATIVE = "NEGATIVE"
    NEUTRAL = "NEUTRAL"
    MIXED = "MIXED"

    __str__ = str.__str__


SentimentMentionSentimentOrStr: TypeAlias = Annotated[
    SentimentMentionSentiment | str, open_enum_validator(SentimentMentionSentiment)
]
