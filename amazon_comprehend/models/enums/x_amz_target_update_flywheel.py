from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateFlywheel(str, Enum):
    COMPREHEND_20171127_UPDATE_FLYWHEEL = "Comprehend_20171127.UpdateFlywheel"

    __str__ = str.__str__


XAmzTargetUpdateFlywheelOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateFlywheel | str, open_enum_validator(XAmzTargetUpdateFlywheel)
]
