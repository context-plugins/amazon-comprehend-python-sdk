from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LanguageCodeEntityRecognizerProperties(str, Enum):
    """The language of the input documents. All documents must be in the same language. Only English ("en") is currently
    supported."""

    EN = "en"
    ES = "es"
    FR = "fr"
    DE = "de"
    IT = "it"
    PT = "pt"
    AR = "ar"
    HI = "hi"
    JA = "ja"
    KO = "ko"
    ZH = "zh"
    ZH_TW = "zh-TW"

    __str__ = str.__str__


LanguageCodeEntityRecognizerPropertiesOrStr: TypeAlias = Annotated[
    LanguageCodeEntityRecognizerProperties | str, open_enum_validator(LanguageCodeEntityRecognizerProperties)
]
