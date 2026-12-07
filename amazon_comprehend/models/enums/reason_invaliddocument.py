from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonInvaliddocument(str, Enum):
    INVALID_DOCUMENT = "INVALID_DOCUMENT"

    __str__ = str.__str__


ReasonInvaliddocumentOrStr: TypeAlias = Annotated[
    ReasonInvaliddocument | str, open_enum_validator(ReasonInvaliddocument)
]
