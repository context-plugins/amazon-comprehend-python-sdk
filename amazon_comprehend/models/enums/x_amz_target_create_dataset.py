from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateDataset(str, Enum):
    COMPREHEND_20171127_CREATE_DATASET = "Comprehend_20171127.CreateDataset"

    __str__ = str.__str__


XAmzTargetCreateDatasetOrStr: TypeAlias = Annotated[
    XAmzTargetCreateDataset | str, open_enum_validator(XAmzTargetCreateDataset)
]
