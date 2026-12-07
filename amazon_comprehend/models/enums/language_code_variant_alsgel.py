from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LanguageCodeVariantAlsgel(str, Enum):
    """The language code of the input documents."""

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


LanguageCodeVariantAlsgelOrStr: TypeAlias = Annotated[
    LanguageCodeVariantAlsgel | str, open_enum_validator(LanguageCodeVariantAlsgel)
]
