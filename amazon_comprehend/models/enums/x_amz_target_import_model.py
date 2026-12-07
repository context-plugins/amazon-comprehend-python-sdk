from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetImportModel(str, Enum):
    COMPREHEND_20171127_IMPORT_MODEL = "Comprehend_20171127.ImportModel"

    __str__ = str.__str__


XAmzTargetImportModelOrStr: TypeAlias = Annotated[
    XAmzTargetImportModel | str, open_enum_validator(XAmzTargetImportModel)
]
