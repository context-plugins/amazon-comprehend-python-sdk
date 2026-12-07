from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LanguageCodeBatchDetectSyntaxRequest(str, Enum):
    """The language of the input documents. You can specify any of the following languages supported by Amazon
    Comprehend: German ("de"), English ("en"), Spanish ("es"), French ("fr"), Italian ("it"), or Portuguese ("pt"). All
    documents must be in the same language."""

    EN = "en"
    ES = "es"
    FR = "fr"
    DE = "de"
    IT = "it"
    PT = "pt"

    __str__ = str.__str__


LanguageCodeBatchDetectSyntaxRequestOrStr: TypeAlias = Annotated[
    LanguageCodeBatchDetectSyntaxRequest | str, open_enum_validator(LanguageCodeBatchDetectSyntaxRequest)
]
