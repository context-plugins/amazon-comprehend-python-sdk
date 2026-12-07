from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DocumentTypeDocumentClassifierInputDataConfig(str, Enum):
    """The type of input documents for training the model. Provide plain-text documents to create a plain-text model,
    and provide semi-structured documents to create a native document model."""

    PLAIN_TEXT_DOCUMENT = "PLAIN_TEXT_DOCUMENT"
    SEMI_STRUCTURED_DOCUMENT = "SEMI_STRUCTURED_DOCUMENT"

    __str__ = str.__str__


DocumentTypeDocumentClassifierInputDataConfigOrStr: TypeAlias = Annotated[
    DocumentTypeDocumentClassifierInputDataConfig | str,
    open_enum_validator(DocumentTypeDocumentClassifierInputDataConfig),
]
