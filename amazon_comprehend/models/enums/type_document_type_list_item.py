from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeDocumentTypeListItem(str, Enum):
    """Document type."""

    NATIVE_PDF = "NATIVE_PDF"
    SCANNED_PDF = "SCANNED_PDF"
    MS_WORD = "MS_WORD"
    IMAGE = "IMAGE"
    PLAIN_TEXT = "PLAIN_TEXT"
    TEXTRACT_DETECT_DOCUMENT_TEXT_JSON = "TEXTRACT_DETECT_DOCUMENT_TEXT_JSON"
    TEXTRACT_ANALYZE_DOCUMENT_JSON = "TEXTRACT_ANALYZE_DOCUMENT_JSON"

    __str__ = str.__str__


TypeDocumentTypeListItemOrStr: TypeAlias = Annotated[
    TypeDocumentTypeListItem | str, open_enum_validator(TypeDocumentTypeListItem)
]
