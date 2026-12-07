from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDatasets(str, Enum):
    COMPREHEND_20171127_LIST_DATASETS = "Comprehend_20171127.ListDatasets"

    __str__ = str.__str__


XAmzTargetListDatasetsOrStr: TypeAlias = Annotated[
    XAmzTargetListDatasets | str, open_enum_validator(XAmzTargetListDatasets)
]
