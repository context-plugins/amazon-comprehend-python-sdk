from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopTrainingEntityRecognizer(str, Enum):
    COMPREHEND_20171127_STOP_TRAINING_ENTITY_RECOGNIZER = "Comprehend_20171127.StopTrainingEntityRecognizer"

    __str__ = str.__str__


XAmzTargetStopTrainingEntityRecognizerOrStr: TypeAlias = Annotated[
    XAmzTargetStopTrainingEntityRecognizer | str, open_enum_validator(XAmzTargetStopTrainingEntityRecognizer)
]
