from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.language_code_variant_ouongj import LanguageCodeVariantOuongjOrStr


class DetectKeyPhrasesRequestAmazonComprehendOperationsApi(SdkBaseModel):
    text: str = Field(alias="Text")
    """A UTF-8 text string. The string must contain less than 100 KB of UTF-8 encoded characters."""

    language_code: LanguageCodeVariantOuongjOrStr = Field(alias="LanguageCode")
    """The language of the input documents. You can specify any of the primary languages supported by Amazon Comprehend.
    All documents must be in the same language."""


class DetectKeyPhrasesRequestAmazonComprehendOperationsApiDict(TypedDict):
    text: str
    language_code: LanguageCodeVariantOuongjOrStr
