from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDatasetProperties(str, Enum):
    """The dataset status. While the system creates the dataset, the status is CREATING. When the dataset is ready to
    use, the status changes to COMPLETED."""

    CREATING = "CREATING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusDatasetPropertiesOrStr: TypeAlias = Annotated[
    StatusDatasetProperties | str, open_enum_validator(StatusDatasetProperties)
]
