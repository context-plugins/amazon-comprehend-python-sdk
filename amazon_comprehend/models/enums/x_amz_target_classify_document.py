from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetClassifyDocument(str, Enum):
    COMPREHEND_20171127_CLASSIFY_DOCUMENT = "Comprehend_20171127.ClassifyDocument"

    __str__ = str.__str__


XAmzTargetClassifyDocumentOrStr: TypeAlias = Annotated[
    XAmzTargetClassifyDocument | str, open_enum_validator(XAmzTargetClassifyDocument)
]
