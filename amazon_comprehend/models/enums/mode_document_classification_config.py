from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModeDocumentClassificationConfig(str, Enum):
    """Classification mode indicates whether the documents are MULTI_CLASS or MULTI_LABEL."""

    MULTI_CLASS = "MULTI_CLASS"
    MULTI_LABEL = "MULTI_LABEL"

    __str__ = str.__str__


ModeDocumentClassificationConfigOrStr: TypeAlias = Annotated[
    ModeDocumentClassificationConfig | str, open_enum_validator(ModeDocumentClassificationConfig)
]
