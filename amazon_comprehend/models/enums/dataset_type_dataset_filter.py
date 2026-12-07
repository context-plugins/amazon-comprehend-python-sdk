from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DatasetTypeDatasetFilter(str, Enum):
    """Filter the datasets based on the dataset type."""

    TRAIN = "TRAIN"
    TEST = "TEST"

    __str__ = str.__str__


DatasetTypeDatasetFilterOrStr: TypeAlias = Annotated[
    DatasetTypeDatasetFilter | str, open_enum_validator(DatasetTypeDatasetFilter)
]
