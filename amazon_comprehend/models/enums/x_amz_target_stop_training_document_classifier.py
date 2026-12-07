from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopTrainingDocumentClassifier(str, Enum):
    COMPREHEND_20171127_STOP_TRAINING_DOCUMENT_CLASSIFIER = "Comprehend_20171127.StopTrainingDocumentClassifier"

    __str__ = str.__str__


XAmzTargetStopTrainingDocumentClassifierOrStr: TypeAlias = Annotated[
    XAmzTargetStopTrainingDocumentClassifier | str, open_enum_validator(XAmzTargetStopTrainingDocumentClassifier)
]
