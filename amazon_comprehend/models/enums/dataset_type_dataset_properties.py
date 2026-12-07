from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DatasetTypeDatasetProperties(str, Enum):
    """The dataset type (training data or test data)."""

    TRAIN = "TRAIN"
    TEST = "TEST"

    __str__ = str.__str__


DatasetTypeDatasetPropertiesOrStr: TypeAlias = Annotated[
    DatasetTypeDatasetProperties | str, open_enum_validator(DatasetTypeDatasetProperties)
]
