from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.sentiment_mention_sentiment import SentimentMentionSentimentOrStr
from .sentiment_score import SentimentScore, SentimentScoreDict


class MentionSentiment(SdkBaseModel):
    sentiment: Optional[SentimentMentionSentimentOrStr] = Field(default=UNSET, alias="Sentiment")
    """The sentiment of the mention."""

    sentiment_score: Optional[SentimentScore] = Field(default=UNSET, alias="SentimentScore")


class MentionSentimentDict(TypedDict):
    sentiment: NotRequired[SentimentMentionSentimentOrStr]
    sentiment_score: NotRequired[SentimentScoreDict]
