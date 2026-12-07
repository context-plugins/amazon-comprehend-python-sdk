from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModelTypeVariantUrcciv(str, Enum):
    """Model type of the flywheel's model."""

    DOCUMENT_CLASSIFIER = "DOCUMENT_CLASSIFIER"
    ENTITY_RECOGNIZER = "ENTITY_RECOGNIZER"

    __str__ = str.__str__


ModelTypeVariantUrccivOrStr: TypeAlias = Annotated[
    ModelTypeVariantUrcciv | str, open_enum_validator(ModelTypeVariantUrcciv)
]
