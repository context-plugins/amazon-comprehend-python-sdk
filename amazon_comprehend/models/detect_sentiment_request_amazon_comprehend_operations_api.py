from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.language_code_variant_ouongj import LanguageCodeVariantOuongjOrStr


class DetectSentimentRequestAmazonComprehendOperationsApi(SdkBaseModel):
    text: str = Field(alias="Text")
    """A UTF-8 text string. The maximum string size is 5 KB."""

    language_code: LanguageCodeVariantOuongjOrStr = Field(alias="LanguageCode")
    """The language of the input documents. You can specify any of the primary languages supported by Amazon Comprehend.
    All documents must be in the same language."""


class DetectSentimentRequestAmazonComprehendOperationsApiDict(TypedDict):
    text: str
    language_code: LanguageCodeVariantOuongjOrStr
