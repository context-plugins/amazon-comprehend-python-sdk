from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDetectKeyPhrases(str, Enum):
    COMPREHEND_20171127_DETECT_KEY_PHRASES = "Comprehend_20171127.DetectKeyPhrases"

    __str__ = str.__str__


XAmzTargetDetectKeyPhrasesOrStr: TypeAlias = Annotated[
    XAmzTargetDetectKeyPhrases | str, open_enum_validator(XAmzTargetDetectKeyPhrases)
]
