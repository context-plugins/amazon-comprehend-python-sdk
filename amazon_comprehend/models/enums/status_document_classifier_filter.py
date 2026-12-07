from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDocumentClassifierFilter(str, Enum):
    """Filters the list of classifiers based on status."""

    SUBMITTED = "SUBMITTED"
    TRAINING = "TRAINING"
    DELETING = "DELETING"
    STOP_REQUESTED = "STOP_REQUESTED"
    STOPPED = "STOPPED"
    IN_ERROR = "IN_ERROR"
    TRAINED = "TRAINED"
    TRAINED_WITH_WARNING = "TRAINED_WITH_WARNING"

    __str__ = str.__str__


StatusDocumentClassifierFilterOrStr: TypeAlias = Annotated[
    StatusDocumentClassifierFilter | str, open_enum_validator(StatusDocumentClassifierFilter)
]
