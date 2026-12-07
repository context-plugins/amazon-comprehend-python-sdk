from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListFlywheels(str, Enum):
    COMPREHEND_20171127_LIST_FLYWHEELS = "Comprehend_20171127.ListFlywheels"

    __str__ = str.__str__


XAmzTargetListFlywheelsOrStr: TypeAlias = Annotated[
    XAmzTargetListFlywheels | str, open_enum_validator(XAmzTargetListFlywheels)
]
